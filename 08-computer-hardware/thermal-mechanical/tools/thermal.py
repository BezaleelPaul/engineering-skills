#!/usr/bin/env python3
"""Thermal design for electronics: junction temperature and required heat sink.

Usage:
  thermal.py junction --power 50 --ambient 30 --r-jc 0.5 --r-cs 0.2 --r-sa 1.0
  thermal.py required --power 50 --ambient 30 --tj-max 100 --r-jc 0.5 --r-cs 0.2

Tj = Ta + P × (Rjc + Rcs + Rsa). The required heat-sink resistance for a target Tj
is (Tj − Ta)/P − Rjc − Rcs; if negative, the package cannot meet the target
without a different cooling path.
"""

from __future__ import annotations

import argparse
import json
import sys


class ThermalError(ValueError):
    pass


def junction(power: float, ambient: float, r_jc: float, r_cs: float,
             r_sa: float) -> dict:
    if power < 0:
        raise ThermalError("power must be non-negative")
    if min(r_jc, r_cs, r_sa) < 0:
        raise ThermalError("thermal resistances must be non-negative")
    total = r_jc + r_cs + r_sa
    return {"tj": ambient + power * total, "total_r": total,
            "rise": power * total, "power": power, "ambient": ambient}


def required(power: float, ambient: float, tj_max: float, r_jc: float,
             r_cs: float) -> dict:
    if power < 0 or min(r_jc, r_cs) < 0:
        raise ThermalError("power and resistances must be non-negative")
    if power == 0:
        raise ThermalError("power must be positive")
    budget = (tj_max - ambient) / power - r_jc - r_cs
    return {"max_r_sa": budget, "feasible": budget >= 0,
            "budget_r": (tj_max - ambient) / power,
            "tj_max": tj_max, "ambient": ambient, "power": power}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("junction")
    p.add_argument("--power", type=float, required=True)
    p.add_argument("--ambient", type=float, required=True)
    p.add_argument("--r-jc", type=float, required=True)
    p.add_argument("--r-cs", type=float, default=0.0)
    p.add_argument("--r-sa", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("required")
    p.add_argument("--power", type=float, required=True)
    p.add_argument("--ambient", type=float, required=True)
    p.add_argument("--tj-max", type=float, required=True)
    p.add_argument("--r-jc", type=float, required=True)
    p.add_argument("--r-cs", type=float, default=0.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "junction":
            result = junction(args.power, args.ambient, args.r_jc, args.r_cs,
                              args.r_sa)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Tj {result['tj']:.1f} C  (rise {result['rise']:.1f} K, "
                  f"R total {result['total_r']:.2f} K/W)")
            return 0
        result = required(args.power, args.ambient, args.tj_max, args.r_jc,
                          args.r_cs)
    except ThermalError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["feasible"] else 1
    if result["feasible"]:
        print(f"max heat-sink R {result['max_r_sa']:.2f} K/W")
    else:
        print("INFEASIBLE: package alone exceeds the junction budget")
    return 0 if result["feasible"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
