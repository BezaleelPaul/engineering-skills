#!/usr/bin/env python3
"""Beam analysis: simply supported point load and UDL.

Usage:
  beam.py point --load 10 --span 6 --ei 20000
  beam.py udl --w 10 --span 6 --ei 20000

Point load at midspan: R = P/2, Mmax = PL/4, δ = PL³/(48EI).
UDL: R = wL/2, Mmax = wL²/8, δ = 5wL⁴/(384EI).
Units are consistent: kN, m, kN·m² for EI → deflection in m.
"""

from __future__ import annotations

import argparse
import json
import sys


class BeamError(ValueError):
    pass


def point(load: float, span: float, ei: float) -> dict:
    if load <= 0 or span <= 0 or ei <= 0:
        raise BeamError("load, span and EI must be positive")
    return {"reaction": load / 2, "moment": load * span / 4,
            "deflection": load * span ** 3 / (48 * ei),
            "span": span}


def udl(w: float, span: float, ei: float) -> dict:
    if w <= 0 or span <= 0 or ei <= 0:
        raise BeamError("load, span and EI must be positive")
    return {"reaction": w * span / 2, "moment": w * span ** 2 / 8,
            "deflection": 5 * w * span ** 4 / (384 * ei),
            "span": span}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("point")
    p.add_argument("--load", type=float, required=True)
    p.add_argument("--span", type=float, required=True)
    p.add_argument("--ei", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("udl")
    p.add_argument("--w", type=float, required=True)
    p.add_argument("--span", type=float, required=True)
    p.add_argument("--ei", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "point":
            result = point(args.load, args.span, args.ei)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"R {result['reaction']:.1f}  M {result['moment']:.1f}  "
                  f"delta {result['deflection']:.4f}")
            return 0
        result = udl(args.w, args.span, args.ei)
    except BeamError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"R {result['reaction']:.1f}  M {result['moment']:.1f}  "
          f"delta {result['deflection']:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
