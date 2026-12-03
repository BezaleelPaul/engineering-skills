#!/usr/bin/env python3
"""Tolerance stack-up: worst case, statistical (RSS) and specification check.

Usage:
  stack.py check --nominal 10,5,2 --tol 0.1,0.05,0.02 --spec-min 16.8 --spec-max 17.2
  stack.py check --nominal 10,5,2 --tol 0.1,0.05,0.02
  stack.py check --nominal 10,5,2 --tol 0.1,0.05,0.02 --json

Worst case sums the absolute tolerances; statistical assumes independent,
centred variables and uses the root-sum-square, treating the result as a 3σ
equivalent for a rough yield estimate. Both are reported because the truth is
between them and the difference is the cost of not controlling the process.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class StackError(ValueError):
    pass


def check(nominal: list[float], tol: list[float],
          spec_min: float | None = None, spec_max: float | None = None) -> dict:
    if not nominal or len(nominal) != len(tol):
        raise StackError("nominal and tolerance lists must be non-empty and equal")
    if any(t < 0 for t in tol):
        raise StackError("tolerances must be non-negative")
    total = sum(nominal)
    worst = sum(abs(t) for t in tol)
    rss = math.sqrt(sum(t * t for t in tol))
    sigma = rss / 3 if rss else 0.0
    result = {
        "nominal": total,
        "worst_plus": total + worst,
        "worst_minus": total - worst,
        "worst_tol": worst,
        "rss_plus": total + rss,
        "rss_minus": total - rss,
        "rss_tol": rss,
        "sigma_equivalent": sigma,
        "parts": len(nominal),
    }
    if spec_min is not None and spec_max is not None:
        if spec_min > spec_max:
            raise StackError("spec_min must not exceed spec_max")
        result["worst_fits"] = (total - worst >= spec_min
                                and total + worst <= spec_max)
        result["rss_fits"] = (total - rss >= spec_min
                              and total + rss <= spec_max)
        result["margin_worst"] = min(total - worst - spec_min,
                                     spec_max - (total + worst))
        result["margin_rss"] = min(total - rss - spec_min,
                                   spec_max - (total + rss))
    return result


def parse_list(text: str) -> list[float]:
    try:
        return [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise StackError(f"invalid list {text!r}") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("--nominal", required=True)
    p.add_argument("--tol", required=True)
    p.add_argument("--spec-min", type=float)
    p.add_argument("--spec-max", type=float)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = check(parse_list(args.nominal), parse_list(args.tol),
                       args.spec_min, args.spec_max)
    except StackError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"nominal {result['nominal']:.4f}  worst ±{result['worst_tol']:.4f}  "
          f"RSS ±{result['rss_tol']:.4f}")
    print(f"worst case [{result['worst_minus']:.4f}, {result['worst_plus']:.4f}]")
    print(f"statistical [{result['rss_minus']:.4f}, {result['rss_plus']:.4f}]")
    if "worst_fits" in result:
        print(f"worst fits {result['worst_fits']}  RSS fits {result['rss_fits']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
