#!/usr/bin/env python3
"""Mechatronic control-loop latency budget.

Usage:
  budget.py check --period 10 --sensor 1 --compute 2 --actuation 1
  budget.py check --period 10 --sensor 4 --compute 4 --actuation 3

All values in milliseconds. A loop is healthy when total latency is at most the
configured fraction of the period (default 50%).
"""

from __future__ import annotations

import argparse
import json
import sys


class BudgetError(ValueError):
    pass


def check(period: float, sensor: float, compute: float, actuation: float,
          max_fraction: float = 0.5) -> dict:
    if period <= 0 or sensor < 0 or compute < 0 or actuation < 0:
        raise BudgetError("period must be positive; latencies non-negative")
    if not 0 < max_fraction <= 1:
        raise BudgetError("max fraction must be in (0, 1]")
    total = sensor + compute + actuation
    allowed = period * max_fraction
    return {
        "period": period,
        "total_latency": total,
        "allowed": allowed,
        "margin": allowed - total,
        "utilization_percent": 100 * total / period,
        "ok": total <= allowed,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("--period", type=float, required=True)
    p.add_argument("--sensor", type=float, required=True)
    p.add_argument("--compute", type=float, required=True)
    p.add_argument("--actuation", type=float, required=True)
    p.add_argument("--fraction", type=float, default=0.5)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = check(args.period, args.sensor, args.compute, args.actuation,
                       args.fraction)
    except BudgetError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"latency  {result['total_latency']:.2f} ms of {result['period']:.2f} ms "
          f"({result['utilization_percent']:.1f}%)")
    print(f"budget   {result['allowed']:.2f} ms  margin {result['margin']:.2f} ms")
    print("OK" if result["ok"] else "OVER BUDGET")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
