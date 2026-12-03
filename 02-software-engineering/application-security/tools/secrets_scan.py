#!/usr/bin/env python3
"""Scan a tree for committed secrets.

Usage:
  secrets_scan.py scan <path> [--json] [--exclude PATTERN ...]

Detects private-key blocks and well-known token formats, plus generic
secret-looking assignments. Placeholders and environment references are ignored.
Exit 1 if any finding is reported.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PATTERNS = [
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
     "private key material committed"),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key id"),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"), "GitHub token"),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"), "Slack token"),
    ("generic-secret", re.compile(
        r"(?i)\b(secret|token|password|passwd|api[_-]?key)\b\s*[:=]\s*(['\"])([^'\"]{12,})\2"),
     "hard-coded secret-looking value"),
]
PLACEHOLDERS = {"changeme", "example", "placeholder", "redacted", "dummy", "test",
                "your-token-here", "xxxxxxxxxxxx"}
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".gz", ".pyc",
                 ".so", ".dylib", ".woff", ".woff2", ".ico"}


class ScanError(ValueError):
    pass


def scan_text(text: str, name: str = "<text>") -> list[dict]:
    findings: list[dict] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for rule, pattern, message in PATTERNS:
            match = pattern.search(line)
            if not match:
                continue
            if rule == "generic-secret":
                value = match.group(3)
                if value.lower() in PLACEHOLDERS or value.startswith(("${", "os.environ", "$")):
                    continue
                # env lookups and format strings are configuration, not secrets
                if "(" in value or "{" in value:
                    continue
            findings.append({"rule": rule, "file": name, "line": lineno,
                             "message": message})
    return findings


def scan(root: Path, excludes: list[str]) -> dict:
    if not root.exists():
        raise ScanError(f"not found: {root}")
    files = [root] if root.is_file() else [
        p for p in root.rglob("*")
        if p.is_file()
        and not any(part in SKIP_DIRS for part in p.parts)
        and p.suffix.lower() not in SKIP_SUFFIXES
        and not any(pat in str(p) for pat in excludes)
    ]
    findings: list[dict] = []
    for path in sorted(files):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        findings.extend(scan_text(text, str(path)))
    return {"files": len(files), "findings": findings}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("scan")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    p.add_argument("--exclude", action="append", default=[])
    args = parser.parse_args(argv)

    try:
        result = scan(Path(args.path).resolve(), args.exclude)
    except ScanError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['files']} file(s), {len(result['findings'])} finding(s)")
        for f in result["findings"]:
            print(f"  {f['file']}:{f['line']}: {f['rule']} - {f['message']}")
    return 1 if result["findings"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
