#!/usr/bin/env python3
"""Metric additivity: which rollups are valid, and the ratio trap.

Usage:
  metrics.py check --type additive --across region
  metrics.py check --type semi-additive --across time
  metrics.py ratio --num "10,20,30" --den "100,100,100"
  metrics.py ratio --num "1,9" --den "10,90"

Additive metrics (counts, revenue) sum across any dimension. Semi-additive
(balances, inventory) sum across entities but not across time. Non-additive
(distinct counts, ratios) must be recomputed from components, never summed.
"""

from __future__ import annotations

import argparse
import json
import sys

TYPES = {"additive", "semi-additive", "non-additive", "ratio"}
DIMENSIONS = {"time", "entity", "region"}


class MetricError(ValueError):
    pass


def check(kind: str, across: str) -> dict:
    if kind not in TYPES:
        raise MetricError(f"type must be one of {sorted(TYPES)}")
    if across not in DIMENSIONS:
        raise MetricError(f"dimension must be one of {sorted(DIMENSIONS)}")
    if kind == "additive":
        valid = True
        reason = "additive metrics sum across any dimension"
    elif kind == "semi-additive":
        valid = across != "time"
        reason = ("semi-additive metrics cannot be summed across time; "
                  "take the last value per period"
                  if across == "time" else
                  "semi-additive metrics sum across entities")
    elif kind == "ratio":
        valid = False
        reason = "ratios must be recomputed from numerator and denominator"
    else:
        valid = False
        reason = "non-additive metrics must be recomputed at the target grain"
    return {"type": kind, "across": across, "valid": valid, "reason": reason}


def ratio(numerators: list[float], denominators: list[float]) -> dict:
    if not numerators or len(numerators) != len(denominators):
        raise MetricError("numerator and denominator lists must match")
    if any(d == 0 for d in denominators):
        raise MetricError("denominator must be non-zero")
    correct = sum(numerators) / sum(denominators)
    naive = sum(n / d for n, d in zip(numerators, denominators)) / len(numerators)
    return {"correct_ratio": correct, "mean_of_ratios": naive,
            "error": naive - correct, "groups": len(numerators)}


def parse_list(text: str) -> list[float]:
    try:
        return [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise MetricError(f"invalid list {text!r}") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("check")
    p.add_argument("--type", required=True)
    p.add_argument("--across", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("ratio")
    p.add_argument("--num", required=True)
    p.add_argument("--den", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "check":
            result = check(args.type, args.across)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{'valid' if result['valid'] else 'INVALID'}  {result['reason']}")
            return 0
        result = ratio(parse_list(args.num), parse_list(args.den))
    except MetricError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"correct {result['correct_ratio']:.4f}  "
          f"mean of ratios {result['mean_of_ratios']:.4f}  "
          f"error {result['error']:+.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
