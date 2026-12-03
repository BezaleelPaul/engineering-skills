#!/usr/bin/env python3
"""Lifecycle carbon and energy comparisons with a stated boundary.

Usage:
  carbon.py emissions --kwh 1200 --factor 0.71
  carbon.py compare --a 1200 --b 800 --factor 0.71
  carbon.py payback --embodied 500 --annual 180

Energy in kWh, factor in kg CO2e per kWh, embodied carbon in kg CO2e.
"""

from __future__ import annotations

import argparse
import json
import sys


class CarbonError(ValueError):
    pass


def emissions(kwh: float, factor: float) -> dict:
    if kwh < 0 or factor < 0:
        raise CarbonError("energy and factor must be non-negative")
    return {"kwh": kwh, "factor": factor, "kg_co2e": kwh * factor}


def compare(a_kwh: float, b_kwh: float, factor: float) -> dict:
    a = emissions(a_kwh, factor)["kg_co2e"]
    b = emissions(b_kwh, factor)["kg_co2e"]
    return {"a": a, "b": b, "saved": a - b,
            "percent_saved": (a - b) / a * 100 if a else None,
            "better": "b" if b < a else "a" if a < b else "equal"}


def payback(embodied: float, annual_saving: float) -> dict:
    if embodied < 0 or annual_saving <= 0:
        raise CarbonError("embodied must be non-negative and saving positive")
    return {"payback_years": embodied / annual_saving,
            "embodied": embodied, "annual_saving": annual_saving}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("emissions")
    p.add_argument("--kwh", type=float, required=True)
    p.add_argument("--factor", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("compare")
    p.add_argument("--a", type=float, required=True)
    p.add_argument("--b", type=float, required=True)
    p.add_argument("--factor", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("payback")
    p.add_argument("--embodied", type=float, required=True)
    p.add_argument("--annual", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "emissions":
            result = emissions(args.kwh, args.factor)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['kg_co2e']:.1f} kg CO2e for {args.kwh:g} kWh "
                  f"at {args.factor:g} kg/kWh")
            return 0
        if args.cmd == "compare":
            result = compare(args.a, args.b, args.factor)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"A {result['a']:.1f} kg  B {result['b']:.1f} kg  "
                  f"saved {result['saved']:.1f} kg")
            return 0
        result = payback(args.embodied, args.annual)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"carbon payback  {result['payback_years']:.2f} years")
        return 0
    except CarbonError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
