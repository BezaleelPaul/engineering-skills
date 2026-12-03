#!/usr/bin/env python3
"""Board bring-up: test coverage, escape rate and residual defects.

Usage:
  bringup.py coverage --stages "0.5:10,0.8:20,0.9:30"
  bringup.py dppm --escapes 2 --units 1000000
  bringup.py residual --units 10000 --defect-rate 0.01 --coverage 0.99

Stages are coverage:minutes. Cumulative coverage assumes independent stages:
1 − Π(1 − c_i). Residual defects = units × defect rate × (1 − coverage).
"""

from __future__ import annotations

import argparse
import json
import sys


class BringupError(ValueError):
    pass


def parse_stages(text: str) -> list[tuple[float, float]]:
    stages = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            coverage, minutes = chunk.split(":")
            stages.append((float(coverage), float(minutes)))
        except ValueError as exc:
            raise BringupError(f"invalid stage {chunk!r}, expected coverage:minutes") from exc
    if not stages:
        raise BringupError("no stages provided")
    for coverage, minutes in stages:
        if not 0 <= coverage <= 1 or minutes < 0:
            raise BringupError("coverage must be in [0,1] and time non-negative")
    return stages


def coverage(stages: list[tuple[float, float]]) -> dict:
    miss = 1.0
    for c, _ in stages:
        miss *= 1 - c
    return {"coverage": 1 - miss, "escape_rate": miss,
            "total_minutes": sum(m for _, m in stages),
            "stages": len(stages)}


def dppm(escapes: int, units: int) -> dict:
    if escapes < 0 or units <= 0:
        raise BringupError("escapes non-negative and units positive")
    return {"dppm": escapes / units * 1e6, "escapes": escapes, "units": units}


def residual(units: int, defect_rate: float, cov: float) -> dict:
    if units < 0 or not 0 <= defect_rate <= 1 or not 0 <= cov <= 1:
        raise BringupError("units non-negative; rate and coverage in [0,1]")
    expected = units * defect_rate * (1 - cov)
    return {"residual_units": expected,
            "residual_dppm": defect_rate * (1 - cov) * 1e6,
            "units": units, "defect_rate": defect_rate, "coverage": cov}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("coverage")
    p.add_argument("--stages", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("dppm")
    p.add_argument("--escapes", type=int, required=True)
    p.add_argument("--units", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("residual")
    p.add_argument("--units", type=int, required=True)
    p.add_argument("--defect-rate", type=float, required=True)
    p.add_argument("--coverage", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "coverage":
            result = coverage(parse_stages(args.stages))
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"coverage {result['coverage']:.2%}  "
                  f"escape {result['escape_rate']:.2%}  "
                  f"time {result['total_minutes']:.0f} min")
            return 0
        if args.cmd == "dppm":
            result = dppm(args.escapes, args.units)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['dppm']:.2f} DPPM")
            return 0
        result = residual(args.units, args.defect_rate, args.coverage)
    except BringupError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"residual {result['residual_units']:.2f} units  "
          f"({result['residual_dppm']:.0f} DPPM)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
