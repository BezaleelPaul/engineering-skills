#!/usr/bin/env python3
"""Small optimisation: assignment by enumeration and 0/1 knapsack by DP.

Usage:
  or.py assign --cost "9,2,7;6,4,3;5,8,1"
  or.py knapsack --capacity 10 --items "5:10,4:40,6:30"
  or.py knapsack --capacity 10 --items "5:10,4:40,6:30" --json

Assignment is exact for up to 8 workers (permutation search). Knapsack is exact
for integer capacities. Both report the chosen set, not just the value, so the
answer can be checked.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys


class OrError(ValueError):
    pass


def parse_matrix(text: str) -> list[list[float]]:
    rows = []
    for line in text.split(";"):
        line = line.strip()
        if not line:
            continue
        try:
            rows.append([float(x) for x in line.split(",") if x.strip()])
        except ValueError as exc:
            raise OrError(f"invalid cost row {line!r}") from exc
    if not rows:
        raise OrError("cost matrix is empty")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise OrError("cost matrix rows must have equal length")
    if len(rows) > 8:
        raise OrError("enumeration is limited to 8 rows")
    return rows


def assign(cost: list[list[float]]) -> dict:
    n = len(cost)
    m = len(cost[0])
    if n > m:
        raise OrError("need at least as many columns as rows")
    best = None
    for perm in itertools.permutations(range(m), n):
        total = sum(cost[i][perm[i]] for i in range(n))
        if best is None or total < best[0]:
            best = (total, perm)
    return {"total": best[0],
            "assignment": [{"row": i + 1, "column": best[1][i] + 1}
                           for i in range(n)]}


def parse_items(text: str) -> list[tuple[int, float]]:
    items = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            weight, value = chunk.split(":")
            items.append((int(weight), float(value)))
        except ValueError as exc:
            raise OrError(f"invalid item {chunk!r}, expected weight:value") from exc
    if not items:
        raise OrError("no items provided")
    if any(w <= 0 for w, _ in items):
        raise OrError("item weights must be positive")
    return items


def knapsack(capacity: int, items: list[tuple[int, float]]) -> dict:
    if capacity < 0:
        raise OrError("capacity must be non-negative")
    if any(weight <= 0 for weight, _ in items):
        raise OrError("item weights must be positive")
    # dp[c] = best value with capacity c, and the chosen item indices.
    dp = [(0.0, ()) for _ in range(capacity + 1)]
    for index, (weight, value) in enumerate(items):
        for c in range(capacity, weight - 1, -1):
            candidate = dp[c - weight][0] + value
            if candidate > dp[c][0]:
                dp[c] = (candidate, dp[c - weight][1] + (index,))
    best_value, chosen = dp[capacity]
    return {"value": best_value,
            "items": [{"index": i + 1, "weight": items[i][0],
                       "value": items[i][1]} for i in chosen],
            "weight": sum(items[i][0] for i in chosen),
            "capacity": capacity}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("assign")
    p.add_argument("--cost", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("knapsack")
    p.add_argument("--capacity", type=int, required=True)
    p.add_argument("--items", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "assign":
            result = assign(parse_matrix(args.cost))
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"total cost {result['total']:g}")
            for a in result["assignment"]:
                print(f"  row {a['row']} -> column {a['column']}")
            return 0
        result = knapsack(args.capacity, parse_items(args.items))
    except OrError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"value {result['value']:g}  weight {result['weight']}/"
          f"{result['capacity']}")
    print("items " + ", ".join(str(i["index"]) for i in result["items"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
