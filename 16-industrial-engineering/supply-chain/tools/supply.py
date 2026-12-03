#!/usr/bin/env python3
"""Supply chain: bullwhip amplification and ABC inventory classification.

Usage:
  supply.py bullwhip --lead 2 --review 1
  supply.py abc --values "100,50,30,10,5,5"
  supply.py abc --values "100,50,30,10,5,5" --cuts 80,95

Bullwhip (order-up-to, L lead time, T review period):
  amplification = 1 + 2L/T + 2L²/T²
ABC assigns items by cumulative value share: A up to the first cut, B to the
second, C for the rest.
"""

from __future__ import annotations

import argparse
import json
import sys


class SupplyError(ValueError):
    pass


def bullwhip(lead: float, review: float) -> dict:
    if lead < 0 or review <= 0:
        raise SupplyError("lead time must be non-negative and review positive")
    variance_ratio = 1 + 2 * lead / review + 2 * (lead / review) ** 2
    return {"amplification": variance_ratio, "lead": lead,
            "review": review, "lead_to_review": lead / review}


def parse_values(text: str) -> list[float]:
    try:
        values = [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise SupplyError(f"invalid value list {text!r}") from exc
    if not values:
        raise SupplyError("value list is empty")
    if any(v < 0 for v in values):
        raise SupplyError("values must be non-negative")
    if sum(values) <= 0:
        raise SupplyError("total value must be positive")
    return values


def abc(values: list[float], cuts: tuple[float, float] = (80.0, 95.0)) -> dict:
    if not 0 < cuts[0] < cuts[1] <= 100:
        raise SupplyError("cuts must satisfy 0 < A < B <= 100")
    total = sum(values)
    ordered = sorted(values, reverse=True)
    cumulative = 0.0
    classes = []
    for value in ordered:
        cumulative += value
        share = 100 * cumulative / total
        if share <= cuts[0]:
            label = "A"
        elif share <= cuts[1]:
            label = "B"
        else:
            label = "C"
        classes.append({"value": value, "cumulative_percent": share,
                        "class": label})
    counts = {c: sum(1 for item in classes if item["class"] == c)
              for c in ("A", "B", "C")}
    return {"items": classes, "counts": counts, "total": total}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("bullwhip")
    p.add_argument("--lead", type=float, required=True)
    p.add_argument("--review", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("abc")
    p.add_argument("--values", required=True)
    p.add_argument("--cuts", default="80,95")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "bullwhip":
            result = bullwhip(args.lead, args.review)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"variance amplification {result['amplification']:.2f}x  "
                  f"(L/T {result['lead_to_review']:.2f})")
            return 0
        cuts = tuple(float(x) for x in args.cuts.split(","))
        if len(cuts) != 2:
            raise SupplyError("--cuts needs two values")
        result = abc(parse_values(args.values), cuts)
    except SupplyError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"A {result['counts']['A']}  B {result['counts']['B']}  "
          f"C {result['counts']['C']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
