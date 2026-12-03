#!/usr/bin/env python3
"""Data-quality checks: schema compatibility, freshness and volume.

Usage:
  dq.py schema --expected "id:int,name:str,ts:datetime" --actual "id:int,name:str"
  dq.py freshness --updated 2026-12-03T09:00:00 --now 2026-12-03T12:00:00 --sla-hours 3
  dq.py volume --rows 1000 --expected 1200 --tolerance 0.2

Schema rules: a missing expected column or a changed type is breaking; an extra
column is additive. Freshness compares the newest update with the SLA. Volume
compares row count with the expected value within a relative tolerance.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime


class DqError(ValueError):
    pass


def parse_schema(text: str) -> dict[str, str]:
    schema = {}
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        if ":" not in chunk:
            raise DqError(f"column {chunk!r} is missing a type")
        name, kind = (s.strip().lower() for s in chunk.split(":"))
        if not name or not kind:
            raise DqError(f"invalid column {chunk!r}")
        if name in schema:
            raise DqError(f"duplicate column {name!r}")
        schema[name] = kind
    if not schema:
        raise DqError("schema is empty")
    return schema


def schema_check(expected: dict[str, str], actual: dict[str, str]) -> dict:
    missing = sorted(set(expected) - set(actual))
    extra = sorted(set(actual) - set(expected))
    changed = sorted(name for name in set(expected) & set(actual)
                     if expected[name] != actual[name])
    issues = ([{"kind": "missing", "column": c} for c in missing]
              + [{"kind": "type_changed", "column": c,
                  "expected": expected[c], "actual": actual[c]} for c in changed])
    return {"compatible": not issues, "breaking": len(issues),
            "missing": missing, "extra": extra,
            "type_changed": changed, "issues": issues}


def parse_time(text: str) -> datetime:
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError as exc:
        raise DqError(f"invalid timestamp {text!r}") from exc


def freshness(updated: str, now: str, sla_hours: float) -> dict:
    if sla_hours <= 0:
        raise DqError("SLA must be positive")
    age = (parse_time(now) - parse_time(updated)).total_seconds() / 3600
    return {"age_hours": age, "sla_hours": sla_hours,
            "fresh": 0 <= age <= sla_hours,
            "overdue_hours": max(0.0, age - sla_hours)}


def volume(rows: int, expected: float, tolerance: float) -> dict:
    if rows < 0 or expected <= 0:
        raise DqError("rows must be non-negative and expected positive")
    if not 0 <= tolerance < 1:
        raise DqError("tolerance must be in [0, 1)")
    deviation = (rows - expected) / expected
    return {"rows": rows, "expected": expected, "deviation": deviation,
            "tolerance": tolerance, "ok": abs(deviation) <= tolerance}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("schema")
    p.add_argument("--expected", required=True)
    p.add_argument("--actual", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("freshness")
    p.add_argument("--updated", required=True)
    p.add_argument("--now", required=True)
    p.add_argument("--sla-hours", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("volume")
    p.add_argument("--rows", type=int, required=True)
    p.add_argument("--expected", type=float, required=True)
    p.add_argument("--tolerance", type=float, default=0.2)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "schema":
            result = schema_check(parse_schema(args.expected),
                                  parse_schema(args.actual))
            if args.json:
                print(json.dumps(result, indent=2))
                return 0 if result["compatible"] else 1
            print("compatible" if result["compatible"] else "INCOMPATIBLE")
            for issue in result["issues"]:
                print(f"  {issue['kind']}: {issue['column']}")
            if result["extra"]:
                print(f"  additive: {', '.join(result['extra'])}")
            return 0 if result["compatible"] else 1
        if args.cmd == "freshness":
            result = freshness(args.updated, args.now, args.sla_hours)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0 if result["fresh"] else 1
            print(f"age {result['age_hours']:.2f}h  SLA {result['sla_hours']:g}h  "
                  f"{'fresh' if result['fresh'] else 'STALE'}")
            return 0 if result["fresh"] else 1
        result = volume(args.rows, args.expected, args.tolerance)
    except DqError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["ok"] else 1
    print(f"rows {result['rows']}  deviation {result['deviation']:+.1%}  "
          f"{'ok' if result['ok'] else 'OUT OF BAND'}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
