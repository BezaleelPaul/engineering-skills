#!/usr/bin/env python3
"""Static scan for weak cryptography and misuse patterns in Python code.

Usage:
  crypto_lint.py scan <path> [--json]

Flags MD5/SHA-1, ECB mode, non-cryptographic randomness near secrets, disabled
TLS verification, weak PBKDF2 iteration counts and hard-coded secrets. This is a
review aid, not a proof of security.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RULES = [
    ("weak-hash", "warning", re.compile(r"hashlib\.(md5|sha1)\s*\("),
     "MD5/SHA-1 are unsuitable for security; use SHA-256+ or a password KDF"),
    ("ecb-mode", "error", re.compile(r"(MODE_ECB|\bECB\b)", re.IGNORECASE),
     "ECB leaks plaintext structure; use an AEAD mode (GCM/ChaCha20-Poly1305)"),
    ("insecure-random", "error",
     re.compile(r"\brandom\.(random|randint|choice|choices|randrange|sample)\s*\("),
     "use `secrets` for tokens, keys and passwords"),
    ("tls-verify-off", "error", re.compile(r"verify\s*=\s*False"),
     "certificate verification disabled"),
    ("weak-pbkdf2", "warning",
     re.compile(r"pbkdf2_hmac\([^)]*?(\d[\d_]*)\s*\)", re.DOTALL),
     "PBKDF2 iterations should be >= 210_000 (OWASP 2023)"),
    ("hardcoded-secret", "error",
     re.compile(r"(?i)\b(password|passwd|secret|api_key|apikey|token)\b\s*=\s*['\"][^'\"]{8,}['\"]"),
     "hard-coded secret; load from the environment or a secret store"),
]
SAFE_SECRET_VALUES = {"changeme", "example", "test", "dummy", "placeholder", "redacted"}


def scan_text(text: str, name: str = "<text>") -> list[dict]:
    findings: list[dict] = []
    has_secret_word = bool(re.search(r"(?i)\b(token|password|secret|key)\b", text))
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        for rule, level, pattern, message in RULES:
            match = pattern.search(line)
            if not match:
                continue
            if rule == "insecure-random" and not has_secret_word:
                continue
            if rule == "hardcoded-secret":
                value = match.group(0).split("=", 1)[-1].strip().strip("'\"")
                if value.lower() in SAFE_SECRET_VALUES or value.startswith(("os.environ", "${")):
                    continue
            if rule == "weak-pbkdf2":
                iterations = int(match.group(1).replace("_", ""))
                if iterations >= 210_000:
                    continue
                message = f"PBKDF2 iterations {iterations} < 210000"
            findings.append({"rule": rule, "level": level, "file": name,
                             "line": lineno, "message": message})
    return findings


def scan(root: Path) -> dict:
    if not root.exists():
        raise FileNotFoundError(root)
    files = [root] if root.is_file() else sorted(root.rglob("*.py"))
    findings: list[dict] = []
    for path in files:
        findings.extend(scan_text(path.read_text(encoding="utf-8", errors="replace"), str(path)))
    errors = sum(1 for f in findings if f["level"] == "error")
    return {"files": len(files), "errors": errors,
            "warnings": len(findings) - errors, "findings": findings}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("scan")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = scan(Path(args.path).resolve())
    except FileNotFoundError:
        print(f"error: not found: {args.path}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['files']} file(s), {result['errors']} error(s), "
              f"{result['warnings']} warning(s)")
        for f in result["findings"]:
            print(f"  {f['file']}:{f['line']}: {f['level']}: {f['rule']} - {f['message']}")
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
