#!/usr/bin/env python3
"""Join cost model: nested loop, hash and sort-merge compared.

Usage:
  cost.py join --left 1000 --right 10000 --selectivity 0.01
  cost.py join --left 10 --right 1000000 --selectivity 0.001 --index
  cost.py join --left 1000 --right 10000 --selectivity 0.01 --json

Costs are in row visits, not milliseconds:
  nested loop        left + left*right           (or left + matched*log2(right) with an index)
  hash join          left + right
  sort-merge         left*log2(left) + right*log2(right) + left + right

Output rows are left*right*selectivity. The model is deliberately small; it shows
why the planner changes plan with size, not how a specific engine prices I/O.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

METHODS = ("nested", "hash", "merge")


class CostError(ValueError):
    pass


def join(left: float, right: float, selectivity: float,
         method: str = "hash", index: bool = False) -> dict:
    if left <= 0 or right <= 0:
        raise CostError("input cardinalities must be positive")
    if not 0 < selectivity <= 1:
        raise CostError("selectivity must be in (0, 1]")
    if method not in METHODS:
        raise CostError(f"method must be one of {METHODS}")

    matched = left * right * selectivity
    log_right = max(1.0, math.log2(right))
    if method == "nested":
        cost = left + matched * log_right if index else left + left * right
    elif method == "hash":
        cost = left + right
    else:
        cost = (left * max(1.0, math.log2(left))
                + right * log_right + left + right)
    return {"method": method, "cost": cost, "rows": matched,
            "index": index}


def compare(left: float, right: float, selectivity: float,
            index: bool = False) -> dict:
    plans = [join(left, right, selectivity, m, index) for m in METHODS]
    best = min(plans, key=lambda p: p["cost"])
    return {"plans": plans, "cheapest": best["method"],
            "cost": best["cost"], "rows": best["rows"],
            "savings_vs_worst": max(p["cost"] for p in plans) / best["cost"]}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("join")
    p.add_argument("--left", type=float, required=True)
    p.add_argument("--right", type=float, required=True)
    p.add_argument("--selectivity", type=float, required=True)
    p.add_argument("--index", action="store_true")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = compare(args.left, args.right, args.selectivity, args.index)
    except CostError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    for plan in result["plans"]:
        print(f"{plan['method']:7} cost {plan['cost']:14,.0f}")
    print(f"cheapest {result['cheapest']}  rows {result['rows']:,.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
