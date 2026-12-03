#!/usr/bin/env python3
"""Simply supported beam: reactions, moment, stress and deflection.

Usage:
  beam.py point --span 4 --load 2000 --e 210e9 --i 8e-6 [--c 0.1]
  beam.py required --span 4 --load 2000 --e 210e9 --deflection 0.005

Units: N, m, Pa. `--c` is the distance from the neutral axis to the extreme
fibre (half the section depth for a symmetric section).
"""

from __future__ import annotations

import argparse
import json
import sys


class BeamError(ValueError):
    pass


def point_load(span: float, load: float, e_modulus: float, inertia: float,
               c: float | None = None) -> dict:
    if min(span, load, e_modulus, inertia) <= 0:
        raise BeamError("span, load, E and I must be positive")
    reaction = load / 2
    moment = load * span / 4
    deflection = load * span ** 3 / (48 * e_modulus * inertia)
    stress = moment * c / inertia if c else None
    if c is not None and c <= 0:
        raise BeamError("c must be positive")
    return {
        "reaction": reaction,
        "max_moment": moment,
        "max_deflection": deflection,
        "bending_stress": stress,
        "span_over_deflection": span / deflection,
    }


def required_inertia(span: float, load: float, e_modulus: float,
                     deflection_limit: float) -> dict:
    if min(span, load, e_modulus, deflection_limit) <= 0:
        raise BeamError("span, load, E and the deflection limit must be positive")
    inertia = load * span ** 3 / (48 * e_modulus * deflection_limit)
    return {"required_inertia": inertia,
            "deflection_limit": deflection_limit,
            "limit_ratio": span / deflection_limit}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("point")
    p.add_argument("--span", type=float, required=True)
    p.add_argument("--load", type=float, required=True)
    p.add_argument("--e", type=float, required=True)
    p.add_argument("--i", type=float, required=True)
    p.add_argument("--c", type=float)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("required")
    p.add_argument("--span", type=float, required=True)
    p.add_argument("--load", type=float, required=True)
    p.add_argument("--e", type=float, required=True)
    p.add_argument("--deflection", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "point":
            result = point_load(args.span, args.load, args.e, args.i, args.c)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"reaction           {result['reaction']:.6g} N")
            print(f"max moment         {result['max_moment']:.6g} N m")
            print(f"max deflection     {result['max_deflection'] * 1000:.4f} mm "
                  f"(L/{result['span_over_deflection']:.0f})")
            if result["bending_stress"] is not None:
                print(f"bending stress     {result['bending_stress'] / 1e6:.4f} MPa")
            return 0
        result = required_inertia(args.span, args.load, args.e, args.deflection)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"required I         {result['required_inertia']:.6g} m^4")
        print(f"limit ratio        L/{result['limit_ratio']:.0f}")
        return 0
    except BeamError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
