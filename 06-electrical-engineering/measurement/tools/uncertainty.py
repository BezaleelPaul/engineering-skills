#!/usr/bin/env python3
"""Combine measurement uncertainties and report an expanded uncertainty.

Usage:
  uncertainty.py combine --value 5.0 --u 0.10,0.20,0.05
  uncertainty.py combine --value 5.0 --rect 0.3,0.2 --tri 0.1
  uncertainty.py combine --value 5.0 --u 0.10 --coverage 2 --json

Type A components are already standard uncertainties. Rectangular and triangular
bounds are converted with the standard divisors (sqrt(3), sqrt(6)). The combined
standard uncertainty is the root-sum-square; expanded is k times that.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class UncertaintyError(ValueError):
    pass


def _parse(text: str, name: str) -> list[float]:
    try:
        values = [float(part) for part in text.split(",") if part.strip()]
    except ValueError as exc:
        raise UncertaintyError(f"invalid {name}: {text!r}") from exc
    if any(v < 0 for v in values):
        raise UncertaintyError(f"{name} components must be non-negative")
    return values


def combine(standard: list[float], rectangular: list[float],
            triangular: list[float], coverage: float = 2.0) -> dict:
    if coverage <= 0:
        raise UncertaintyError("coverage factor must be positive")
    for name, group in (("standard", standard), ("rectangular", rectangular),
                        ("triangular", triangular)):
        if any(value < 0 for value in group):
            raise UncertaintyError(f"{name} components must be non-negative")
    components = list(standard)
    components += [bound / math.sqrt(3) for bound in rectangular]
    components += [bound / math.sqrt(6) for bound in triangular]
    if not components:
        raise UncertaintyError("provide at least one uncertainty component")
    combined = math.sqrt(sum(u * u for u in components))
    return {
        "components": len(components),
        "standard_uncertainty": combined,
        "coverage_factor": coverage,
        "expanded_uncertainty": coverage * combined,
        "relative_percent": None,
    }


def report(value: float, result: dict) -> dict:
    result = dict(result)
    if value != 0:
        result["relative_percent"] = 100 * result["standard_uncertainty"] / abs(value)
    return result


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("combine")
    p.add_argument("--value", type=float, required=True)
    p.add_argument("--u", default="", help="standard uncertainties (comma separated)")
    p.add_argument("--rect", default="", help="rectangular bounds")
    p.add_argument("--tri", default="", help="triangular bounds")
    p.add_argument("--coverage", type=float, default=2.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = combine(_parse(args.u, "u"), _parse(args.rect, "rect"),
                         _parse(args.tri, "tri"), args.coverage)
        result = report(args.value, result)
    except UncertaintyError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"components            {result['components']}")
    print(f"standard uncertainty  {result['standard_uncertainty']:.6g}")
    print(f"expanded (k={result['coverage_factor']:g})     {result['expanded_uncertainty']:.6g}")
    if result["relative_percent"] is not None:
        print(f"relative              {result['relative_percent']:.4f}% of {args.value:g}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
