#!/usr/bin/env python3
"""Audit a lab risk assessment (JSON) for completeness and residual risk.

Usage:
  risk_assessment.py audit assessment.json [--json]

Expected JSON:
  {
    "activity": "...",
    "assessor": "...",
    "ppe": ["gloves", "goggles"],
    "isolation": "...",
    "emergency": "...",
    "hazards": [
      {"name": "...", "likelihood": 1-5, "severity": 1-5, "controls": ["..."]}
    ]
  }

Hazards scoring >= 8 require at least one control; any hazard with residual
score > 12 is a blocker. Exit 1 if the assessment is incomplete or blocked.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


class AssessmentError(ValueError):
    pass


def audit(data: dict) -> dict:
    if not isinstance(data, dict):
        raise AssessmentError("assessment must be a JSON object")
    findings: list[dict] = []

    def add(level: str, where: str, message: str) -> None:
        findings.append({"level": level, "where": where, "message": message})

    for key in ("activity", "assessor", "isolation", "emergency"):
        if not str(data.get(key, "")).strip():
            add("error", key, f"missing '{key}'")
    ppe = data.get("ppe") or []
    if not isinstance(ppe, list) or not ppe:
        add("error", "ppe", "at least one PPE item is required")

    hazards = data.get("hazards") or []
    if not isinstance(hazards, list) or not hazards:
        add("error", "hazards", "at least one hazard is required")
        hazards = []

    rows = []
    for index, hazard in enumerate(hazards):
        where = f"hazards[{index}]"
        if not isinstance(hazard, dict) or not hazard.get("name"):
            add("error", where, "hazard needs a name")
            continue
        try:
            likelihood = int(hazard["likelihood"])
            severity = int(hazard["severity"])
        except (KeyError, TypeError, ValueError):
            add("error", where, "likelihood and severity must be integers 1-5")
            continue
        if not (1 <= likelihood <= 5 and 1 <= severity <= 5):
            add("error", where, "likelihood and severity must be 1-5")
            continue
        controls = hazard.get("controls") or []
        score = likelihood * severity
        if score >= 8 and not controls:
            add("error", where, f"risk score {score} requires at least one control")
        if score > 12:
            add("error", where, f"residual risk {score} is a blocker")
        rows.append({"name": hazard["name"], "likelihood": likelihood,
                     "severity": severity, "score": score,
                     "controls": len(controls)})

    errors = sum(1 for f in findings if f["level"] == "error")
    return {"activity": data.get("activity"), "hazards": rows,
            "max_score": max((r["score"] for r in rows), default=0),
            "errors": errors, "findings": findings}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("audit")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        data = json.loads(Path(args.path).read_text(encoding="utf-8"))
        result = audit(data)
    except (OSError, json.JSONDecodeError, AssessmentError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['activity']!r}: {len(result['hazards'])} hazard(s), "
              f"max score {result['max_score']}")
        for row in result["hazards"]:
            print(f"  {row['score']:2d}  {row['name']} "
                  f"(L{row['likelihood']}xS{row['severity']}, {row['controls']} control(s))")
        for f in result["findings"]:
            print(f"  {f['level']:7} {f['where']:14} {f['message']}")
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
