#!/usr/bin/env python3
"""Triage a log file into ranked error signatures.

Usage:
  log_triage.py scan app.log [--top 5] [--json]
  log_triage.py scan app.log --level fatal

Normalises volatile tokens (ids, numbers, hex, timestamps, paths) so variants of
the same failure group together. Prints count, first line, last line and a
sample per signature.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

LEVELS = {"error", "fatal", "critical", "exception", "traceback", "panic"}
VOLATILE = [
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I), "<uuid>"),
    (re.compile(r"\b0x[0-9a-f]+\b", re.I), "<hex>"),
    (re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?\b"), "<ts>"),
    (re.compile(r"\b\d{2}:\d{2}:\d{2}(?:\.\d+)?\b"), "<time>"),
    (re.compile(r"(?:/[\w.\-]+){2,}"), "<path>"),
    (re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b"), "<ip>"),
    (re.compile(r"\b\d+\.\d+\b"), "<float>"),
    (re.compile(r"\d+"), "<n>"),
]


class TriageError(ValueError):
    pass


def fingerprint(line: str) -> str:
    text = line.strip()
    for pattern, token in VOLATILE:
        text = pattern.sub(token, text)
    return re.sub(r"\s+", " ", text)


def is_error_line(line: str) -> bool:
    """A level counts only in the level position, not anywhere in a sentence."""
    stripped = line.strip()
    if stripped.lower().startswith(("traceback", "panic:")):
        return True
    tokens = stripped.split()
    if not tokens:
        return False

    def level_token(token: str) -> bool:
        return token.strip("[]:().").lower() in LEVELS

    if level_token(tokens[0]):
        return True
    if len(tokens) > 1 and re.match(r"^\d{2}:\d{2}", tokens[0]) and level_token(tokens[1]):
        return True
    return False


def scan(text: str, level: str | None = None) -> dict:
    groups: dict[str, dict] = {}
    total = 0
    for lineno, line in enumerate(text.splitlines(), 1):
        if not is_error_line(line):
            continue
        if level and level.lower() not in line.lower():
            continue
        total += 1
        key = fingerprint(line)
        entry = groups.setdefault(key, {"signature": key, "count": 0,
                                        "first_line": lineno, "last_line": lineno,
                                        "sample": line.strip()[:300]})
        entry["count"] += 1
        entry["last_line"] = lineno
    ranked = sorted(groups.values(), key=lambda e: (-e["count"], e["first_line"]))
    return {"error_lines": total, "signatures": len(ranked), "ranked": ranked}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("scan")
    p.add_argument("path")
    p.add_argument("--top", type=int, default=10)
    p.add_argument("--level")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        text = Path(args.path).read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    result = scan(text, args.level)
    result["ranked"] = result["ranked"][:args.top]

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['error_lines']} error line(s), {result['signatures']} signature(s)")
        for entry in result["ranked"]:
            print(f"  x{entry['count']:<4} lines {entry['first_line']}-{entry['last_line']}  "
                  f"{entry['signature'][:120]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
