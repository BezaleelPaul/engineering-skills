#!/usr/bin/env python3
"""Space systems: rocket equation, circular orbit and Hohmann transfer.

Usage:
  space.py rocket --isp 300 --m0 1000 --mf 100
  space.py orbit --altitude 400
  space.py hohmann --r1 6771 --r2 42164

dv = Isp g0 ln(m0/mf). Circular velocity v = √(μ/r). Hohmann: two impulses at the
apsides; μ = 398600.4418 km³/s², Earth radius 6371 km.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

G0 = 9.80665
MU_EARTH = 398600.4418
R_EARTH = 6371.0


class SpaceError(ValueError):
    pass


def rocket(isp: float, m0: float, mf: float) -> dict:
    if isp <= 0 or m0 <= 0 or mf <= 0:
        raise SpaceError("Isp and masses must be positive")
    if m0 <= mf:
        raise SpaceError("initial mass must exceed final mass")
    return {"delta_v": isp * G0 * math.log(m0 / mf),
            "mass_ratio": m0 / mf, "isp": isp}


def orbit(altitude: float) -> dict:
    if altitude < 0:
        raise SpaceError("altitude must be non-negative")
    radius = R_EARTH + altitude
    return {"velocity_km_s": math.sqrt(MU_EARTH / radius),
            "radius_km": radius, "period_s": 2 * math.pi * math.sqrt(radius ** 3 / MU_EARTH)}


def hohmann(r1: float, r2: float) -> dict:
    if r1 <= 0 or r2 <= 0 or r1 == r2:
        raise SpaceError("radii must be positive and distinct")
    a = (r1 + r2) / 2
    dv1 = math.sqrt(MU_EARTH / r1) * (math.sqrt(2 * r2 / (r1 + r2)) - 1)
    dv2 = math.sqrt(MU_EARTH / r2) * (1 - math.sqrt(2 * r1 / (r1 + r2)))
    transfer = math.pi * math.sqrt(a ** 3 / MU_EARTH)
    return {"dv1": abs(dv1), "dv2": abs(dv2), "total": abs(dv1) + abs(dv2),
            "transfer_s": transfer}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("rocket")
    p.add_argument("--isp", type=float, required=True)
    p.add_argument("--m0", type=float, required=True)
    p.add_argument("--mf", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("orbit")
    p.add_argument("--altitude", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("hohmann")
    p.add_argument("--r1", type=float, required=True)
    p.add_argument("--r2", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "rocket":
            result = rocket(args.isp, args.m0, args.mf)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"delta-v {result['delta_v']:.0f} m/s  "
                  f"(mass ratio {result['mass_ratio']:.1f})")
            return 0
        if args.cmd == "orbit":
            result = orbit(args.altitude)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['velocity_km_s']:.3f} km/s  "
                  f"period {result['period_s'] / 60:.1f} min")
            return 0
        result = hohmann(args.r1, args.r2)
    except SpaceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"dv1 {result['dv1']:.3f}  dv2 {result['dv2']:.3f}  "
          f"total {result['total']:.3f} km/s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
