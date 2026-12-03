#!/usr/bin/env python3
"""Heuristic RTL lint: sequential/combitional assignment rules and case defaults.

Usage:
  rtl_lint.py design.v [more.v ...] [--quiet]
Exit 1 if any finding is reported. This is a static text check, not a
substitute for synthesis or a real linter; it catches the mistakes that survive
code review most often.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ALWAYS_RE = re.compile(r"\balways[a-z_]*\b")
SEQ_RE = re.compile(r"posedge|negedge")
COMB_RE = re.compile(r"always\s*@\s*\(\s*\*\s*\)|always_comb")
BLOCKING_RE = re.compile(r"^\s*[A-Za-z_]\w*(?:\s*\[[^\]]*\]|\s*\.\w+)*\s*=(?!=)")
NONBLOCKING_RE = re.compile(r"<=")
CASE_RE = re.compile(r"\bcase[xz]?\s*\(")
ENDCASE_RE = re.compile(r"\bendcase\b")
DEFAULT_RE = re.compile(r"\bdefault\s*:")
IF_RE = re.compile(r"\bif\s*\(")
ELSE_RE = re.compile(r"\belse\b")
COMMENT_RE = re.compile(r"//.*$")


def strip_comment(line: str) -> str:
    return COMMENT_RE.sub("", line)


def blocks(lines: list[str]):
    starts = [i for i, line in enumerate(lines) if ALWAYS_RE.search(strip_comment(line))]
    for idx, start in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(lines)
        yield start, lines[start:end]


def case_without_default(chunk: list[str]) -> list[int]:
    """Line offsets of `case` statements with no `default` before `endcase`."""
    hits = []
    depth = 0
    start = None
    for offset, raw in enumerate(chunk):
        line = strip_comment(raw)
        if CASE_RE.search(line):
            if depth == 0:
                start = offset
            depth += 1
        if ENDCASE_RE.search(line):
            if depth > 0:
                depth -= 1
            if depth == 0 and start is not None:
                body = "\n".join(strip_comment(x) for x in chunk[start:offset + 1])
                if not DEFAULT_RE.search(body):
                    hits.append(start)
                start = None
    return hits


def lint_text(text: str) -> list[tuple[int, str, str]]:
    """Return (line, severity, message) findings."""
    lines = text.splitlines()
    findings: list[tuple[int, str, str]] = []

    for start, chunk in blocks(lines):
        header = strip_comment(chunk[0])
        is_seq = bool(SEQ_RE.search(header))
        is_comb = bool(COMB_RE.search(header))

        if is_seq:
            for offset in range(1, len(chunk)):
                line = strip_comment(chunk[offset])
                if BLOCKING_RE.match(line) and "for (" not in line:
                    findings.append((start + offset + 1, "error",
                                     "blocking assignment in a clocked block; use '<='"))
            for offset in case_without_default(chunk):
                findings.append((start + offset + 1, "warning",
                                 "case without default in a clocked block"))
        elif is_comb:
            for offset in range(1, len(chunk)):
                line = strip_comment(chunk[offset])
                if NONBLOCKING_RE.search(line) and not line.lstrip().startswith("//"):
                    findings.append((start + offset + 1, "error",
                                     "nonblocking assignment in a combinational block; use '='"))
            for offset in case_without_default(chunk):
                findings.append((start + offset + 1, "error",
                                 "case without default infers a latch"))
            body = "\n".join(strip_comment(x) for x in chunk)
            if IF_RE.search(body) and not ELSE_RE.search(body):
                findings.append((start + 1, "warning",
                                 "combinational if without else may infer a latch"))
    return findings


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    total = 0
    for name in args.files:
        path = Path(name)
        if not path.is_file():
            print(f"{name}: not found", file=sys.stderr)
            return 2
        findings = lint_text(path.read_text(encoding="utf-8", errors="replace"))
        total += len(findings)
        for line, severity, message in findings:
            print(f"{name}:{line}: {severity}: {message}")
        if not findings and not args.quiet:
            print(f"{name}: clean")
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main(__import__("sys").argv[1:]))
