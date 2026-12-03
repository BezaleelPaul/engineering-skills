#!/usr/bin/env python3
"""Construction materials: aggregate fineness modulus and concrete mix content.

Usage:
  materials.py fm --retained "0,10,30,60,85,98"
  materials.py mix --water 180 --wc 0.5

Fineness modulus = sum of cumulative percentages retained / 100. Cement content =
water / (w/c). Lower w/c means higher strength and lower permeability, down to the
workability limit.
"""

from __future__ import annotations

import argparse
import json
import sys


class MaterialsError(ValueError):
    pass


def parse_retained(text: str) -> list[float]:
    try:
        values = [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise MaterialsError(f"invalid retained list {text!r}") from exc
    if not values:
        raise MaterialsError("retained list is empty")
    if any(not 0 <= v <= 100 for v in values):
        raise MaterialsError("percentages must be in [0, 100]")
    return values


def fm(retained: list[float]) -> dict:
    cumulative = []
    total = 0.0
    for value in retained:
        total += value
        cumulative.append(total)
    if total <= 0:
        raise MaterialsError("cumulative retained must be positive")
    return {"fineness_modulus": sum(cumulative) / 100,
            "cumulative": cumulative, "samples": len(retained)}


def mix(water: float, wc: float) -> dict:
    if water <= 0 or wc <= 0:
        raise MaterialsError("water and w/c must be positive")
    return {"cement": water / wc, "water": water, "wc": wc,
            "paste": water + water / wc}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("fm")
    p.add_argument("--retained", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("mix")
    p.add_argument("--water", type=float, required=True)
    p.add_argument("--wc", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "fm":
            result = fm(parse_retained(args.retained))
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"fineness modulus {result['fineness_modulus']:.2f}")
            return 0
        result = mix(args.water, args.wc)
    except MaterialsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"cement {result['cement']:.0f} kg/m3  paste {result['paste']:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
