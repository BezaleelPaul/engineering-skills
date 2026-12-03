#!/usr/bin/env python3
"""Audit a manuscript for structure, claim discipline and reporting basics.

Usage:
  paper_check.py audit paper.md [--json]

Checks required sections, abstract length, figure/table references, a limitations
statement and unsupported absolutes. Exit 1 if required structure is missing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED = {
    "abstract": ["abstract"],
    "introduction": ["introduction", "background"],
    "methods": ["method", "materials and methods", "methodology"],
    "results": ["results", "findings"],
    "discussion": ["discussion", "analysis"],
    "conclusion": ["conclusion", "conclusions"],
    "references": ["references", "bibliography"],
}
OPTIONAL = {"limitations": ["limitation", "threats to validity"]}
ABSOLUTES = ["proves", "revolutionary", "first ever", "unprecedented",
             "solves the problem", "undeniably", "obviously"]
FIGURE_RE = re.compile(r"\b(figure|fig\.|table)\s*\d+", re.I)


class PaperError(ValueError):
    pass


def sections(text: str) -> dict[str, str]:
    found: dict[str, list[str]] = {}
    current = None
    buffer: list[str] = []
    for line in text.splitlines():
        heading = re.match(r"^#{1,6}\s*(.+?)\s*$", line)
        if heading:
            if current:
                found.setdefault(current, []).append("\n".join(buffer).strip())
            title = heading.group(1).lower()
            current = None
            for key, aliases in {**REQUIRED, **OPTIONAL}.items():
                if any(alias in title for alias in aliases):
                    current = key
                    break
            buffer = []
        elif current:
            buffer.append(line)
    if current:
        found.setdefault(current, []).append("\n".join(buffer).strip())
    return {k: "\n".join(v) for k, v in found.items()}


def audit(text: str) -> dict:
    if not text.strip():
        raise PaperError("empty manuscript")
    found = sections(text)
    findings: list[dict] = []

    def add(level: str, where: str, message: str) -> None:
        findings.append({"level": level, "where": where, "message": message})

    for key in REQUIRED:
        if key not in found or not found[key].strip():
            add("error", key, f"missing or empty '{key}' section")
    if "limitations" not in found:
        add("warning", "limitations", "no limitations or threats-to-validity section")

    abstract = found.get("abstract", "")
    words = len(abstract.split())
    if abstract and not 100 <= words <= 350:
        add("warning", "abstract",
            f"abstract is {words} words; typical is 100-350")

    figures = len(FIGURE_RE.findall(text))
    if figures == 0:
        add("warning", "figures", "no figure/table references; claims need evidence")

    lowered = text.lower()
    for phrase in ABSOLUTES:
        if phrase in lowered:
            add("warning", "claims", f"unsupported absolute: '{phrase}'")

    errors = sum(1 for f in findings if f["level"] == "error")
    warnings = sum(1 for f in findings if f["level"] == "warning")
    return {
        "sections": sorted(found),
        "abstract_words": words,
        "figure_refs": figures,
        "errors": errors,
        "warnings": warnings,
        "findings": findings,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("audit")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = audit(Path(args.path).read_text(encoding="utf-8"))
    except (OSError, PaperError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['errors']} error(s), {result['warnings']} warning(s); "
              f"abstract {result['abstract_words']} words; "
              f"{result['figure_refs']} figure/table ref(s)")
        for f in result["findings"]:
            print(f"  {f['level']:7} {f['where']:12} {f['message']}")
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
