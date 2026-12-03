#!/usr/bin/env python3
"""Audit a referee report for structure, evidence and tone.

Usage:
  review_check.py audit review.md [--json]

A usable review states a summary, strengths, weaknesses and a recommendation;
grounds claims in specific locations; and avoids unsupported absolutes. Exit 1
if the review is incomplete or has no recommendation.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SECTIONS = {
    "summary": ["summary"],
    "strengths": ["strengths", "strong points", "positives"],
    "weaknesses": ["weaknesses", "weak points", "concerns", "issues"],
    "recommendation": ["recommendation", "verdict", "decision"],
}
RECOMMENDATIONS = {"accept", "minor revision", "major revision", "reject"}
LOCATION_RE = re.compile(r"\b(line|section|figure|table|eq\.?|page)\s*\d+", re.I)
ABSOLUTES = ["obviously", "clearly wrong", "the authors are wrong",
             "terrible", "nonsense", "cannot be trusted", "trivial"]


class ReviewError(ValueError):
    pass


def _sections(text: str) -> dict[str, str]:
    found: dict[str, str] = {}
    current = None
    buffer: list[str] = []
    for line in text.splitlines():
        heading = re.match(r"^#{1,6}\s*(.+?)\s*$", line)
        if heading:
            if current:
                found[current] = "\n".join(buffer).strip()
            title = heading.group(1).lower()
            current = None
            for key, aliases in SECTIONS.items():
                if any(alias in title for alias in aliases):
                    current = key
                    break
            buffer = []
        elif current:
            buffer.append(line)
    if current:
        found[current] = "\n".join(buffer).strip()
    return found


def audit(text: str) -> dict:
    if not text.strip():
        raise ReviewError("empty review")
    sections = _sections(text)
    findings: list[dict] = []

    def add(level: str, where: str, message: str) -> None:
        findings.append({"level": level, "where": where, "message": message})

    for key in SECTIONS:
        if key not in sections or not sections[key]:
            level = "error" if key in {"summary", "recommendation"} else "warning"
            add(level, key, f"missing or empty '{key}' section")
        elif len(sections[key].split()) < 8:
            add("warning", key, "section is very short; expand the reasoning")

    recommendation = sections.get("recommendation", "").lower()
    normalised = None
    for value in RECOMMENDATIONS:
        if value in recommendation:
            normalised = value
            break
    if recommendation and normalised is None:
        add("error", "recommendation",
            f"no recognised recommendation; expected one of {sorted(RECOMMENDATIONS)}")

    locations = LOCATION_RE.findall(text)
    if not locations:
        add("warning", "evidence",
            "no line/section/figure references; claims are hard to verify")

    lowered = text.lower()
    for phrase in ABSOLUTES:
        if phrase in lowered:
            add("warning", "tone", f"unsupported absolute language: '{phrase}'")

    errors = sum(1 for f in findings if f["level"] == "error")
    warnings = sum(1 for f in findings if f["level"] == "warning")
    words = len(text.split())
    completeness = max(0, 100 - 20 * errors - 5 * warnings)
    return {
        "sections": sorted(sections),
        "recommendation": normalised,
        "locations": len(locations),
        "words": words,
        "errors": errors,
        "warnings": warnings,
        "completeness": completeness,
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
    except (OSError, ReviewError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"completeness {result['completeness']}/100  words {result['words']}  "
              f"locations {result['locations']}")
        print(f"recommendation: {result['recommendation'] or 'none'}")
        for f in result["findings"]:
            print(f"  {f['level']:7} {f['where']:16} {f['message']}")
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
