#!/usr/bin/env python3
"""Hydraulics: Manning open-channel flow and rational runoff.

Usage:
  hydraulics.py manning --n 0.013 --area 2 --radius 0.5 --slope 0.001
  hydraulics.py rational --c 0.6 --intensity 50 --area 2

Manning: Q = (1/n) A R^(2/3) S^(1/2).
Rational method: Q = C i A / 360, with i in mm/h and A in ha, giving m³/s.
"""

from __future__ import annotations

import argparse
import json
import sys


class HydraulicsError(ValueError):
    pass


def manning(n: float, area: float, radius: float, slope: float) -> dict:
    if n <= 0 or area <= 0 or radius <= 0 or slope <= 0:
        raise HydraulicsError("roughness, area, radius and slope must be positive")
    flow = (1 / n) * area * radius ** (2 / 3) * slope ** 0.5
    velocity = flow / area
    return {"flow": flow, "velocity": velocity, "n": n,
            "area": area, "radius": radius, "slope": slope}


def rational(c: float, intensity: float, area: float) -> dict:
    if not 0 < c <= 1:
        raise HydraulicsError("runoff coefficient must be in (0, 1]")
    if intensity <= 0 or area <= 0:
        raise HydraulicsError("intensity and area must be positive")
    return {"flow": c * intensity * area / 360, "c": c,
            "intensity": intensity, "area": area}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("manning")
    p.add_argument("--n", type=float, required=True)
    p.add_argument("--area", type=float, required=True)
    p.add_argument("--radius", type=float, required=True)
    p.add_argument("--slope", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("rational")
    p.add_argument("--c", type=float, required=True)
    p.add_argument("--intensity", type=float, required=True)
    p.add_argument("--area", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "manning":
            result = manning(args.n, args.area, args.radius, args.slope)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Q {result['flow']:.3f} m3/s  V {result['velocity']:.2f} m/s")
            return 0
        result = rational(args.c, args.intensity, args.area)
    except HydraulicsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"Q {result['flow']:.4f} m3/s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
