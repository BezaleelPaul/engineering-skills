#!/usr/bin/env python3
"""Tolerance stack-up: worst case and statistical (RSS).

Usage:
  stack.py analyse --dim 10:0.1 --dim -5:0.05 --target 0.2
  stack.py analyse --dim 10:0.1 --dim -5:0.05 --target 0.2 --json

Each `--dim` is nominal:tolerance, signed by direction. The stack sums nominals;
worst case sums absolute tolerances; RSS is the root-sum-square. The target is a
minimum clearance that the stack must preserve.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class StackError(ValueError):
    pass


def parse_dim(text: str) -> tuple[float, float]:
    try:
        nominal, tol = text.split(":", 1)
        return float(nominal), abs(float(tol))
    except ValueError as exc:
        raise StackError(f"invalid dimension {text!r}; expected nominal:tolerance") from exc


def analyse(dims: list[tuple[float, float]], target: float = 0.0) -> dict:
    if not dims:
        raise StackError("provide at least one dimension")
    nominal = sum(n for n, _ in dims)
    worst = sum(t for _, t in dims)
    rss = math.sqrt(sum(t * t for _, t in dims))
    wc_min, wc_max = nominal - worst, nominal + worst
    rss_min, rss_max = nominal - rss, nominal + rss
    return {
        "dimensions": len(dims),
        "nominal": nominal,
        "worst_case_tolerance": worst,
        "rss_tolerance": rss,
        "worst_case": [wc_min, wc_max],
        "statistical": [rss_min, rss_max],
        "target": target,
        "worst_case_verdict": "PASS" if wc_min >= target else "FAIL",
        "statistical_verdict": "PASS" if rss_min >= target else "FAIL",
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analyse")
    p.add_argument("--dim", action="append", default=[], required=True)
    p.add_argument("--target", type=float, default=0.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = analyse([parse_dim(d) for d in args.dim], args.target)
    except StackError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"nominal            {result['nominal']:.6g}")
    print(f"worst case         {result['worst_case'][0]:.6g} .. "
          f"{result['worst_case'][1]:.6g}  ({result['worst_case_verdict']})")
    print(f"statistical (RSS)  {result['statistical'][0]:.6g} .. "
          f"{result['statistical'][1]:.6g}  ({result['statistical_verdict']})")
    print(f"target minimum     {result['target']:.6g}")
    return 0 if result["worst_case_verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
