#!/usr/bin/env python3
"""Estimate observed convergence order and extrapolate a simulation result.

Usage:
  convergence.py fit --h 0.1,0.05,0.025 --value 1.23,1.19,1.17
  convergence.py fit --h 0.1,0.05,0.025 --value 2.03,2.0075,2.001875 --json

Requires three or more solutions on a uniformly refined grid, ordered coarse to
fine. Reports the observed order p, the Richardson-extrapolated value, and a
GCI-style discretisation uncertainty (factor of safety 1.25).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class ConvergenceError(ValueError):
    pass


def parse_list(text: str, name: str) -> list[float]:
    try:
        values = [float(part) for part in text.split(",") if part.strip()]
    except ValueError as exc:
        raise ConvergenceError(f"invalid {name}: {text!r}") from exc
    if len(values) < 3:
        raise ConvergenceError(f"need at least 3 {name} values, got {len(values)}")
    return values


def observed_order(h: list[float], v: list[float]) -> float:
    h0, h1, h2 = h[-3:]
    v0, v1, v2 = v[-3:]
    if not (h0 > h1 > h2 > 0):
        raise ConvergenceError("h must be positive and strictly decreasing")
    r1, r2 = h0 / h1, h1 / h2
    if abs(r1 - r2) / r1 > 0.01:
        raise ConvergenceError(f"refinement ratio not uniform: {r1:.4f} vs {r2:.4f}")
    e1, e2 = abs(v1 - v0), abs(v2 - v1)
    if e1 == 0 or e2 == 0:
        raise ConvergenceError("zero change between solutions: cannot estimate order")
    return math.log(e1 / e2) / math.log(r1)


def extrapolate(h: list[float], v: list[float], p: float) -> float:
    r = h[-2] / h[-1]
    return v[-1] + (v[-1] - v[-2]) / (r ** p - 1)


def analyse(h: list[float], v: list[float]) -> dict:
    if len(h) != len(v):
        raise ConvergenceError("h and value lists must have equal length")
    if len(h) < 3:
        raise ConvergenceError("need at least 3 samples to estimate order")
    p = observed_order(h, v)
    extrapolated = extrapolate(h, v, p)
    r = h[-2] / h[-1]
    gci = 1.25 * abs((v[-1] - v[-2]) / v[-1]) / (r ** p - 1) * 100
    change = abs(v[-1] - v[-2])
    trend = "converging" if change < abs(v[-2] - v[-3]) else "diverging"
    return {
        "samples": len(h),
        "observed_order": round(p, 3),
        "refinement_ratio": round(r, 4),
        "extrapolated": extrapolated,
        "gci_percent": round(gci, 4),
        "trend": trend,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("fit")
    p.add_argument("--h", required=True, help="grid sizes, coarse to fine")
    p.add_argument("--value", required=True, help="solution values, matching --h")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        data = analyse(parse_list(args.h, "h"), parse_list(args.value, "value"))
    except ConvergenceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    print(f"observed order    p = {data['observed_order']}")
    print(f"refinement ratio  r = {data['refinement_ratio']}")
    print(f"extrapolated      {data['extrapolated']:.10g}")
    print(f"GCI (Fs=1.25)     {data['gci_percent']:.4f}%")
    print(f"trend             {data['trend']}")
    return 0 if data["trend"] == "converging" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
