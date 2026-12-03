#!/usr/bin/env python3
"""CMOS process arithmetic: lithography resolution and dies per wafer.

Usage:
  process.py resolution --wavelength 193 --na 0.93 --k1 0.35
  process.py dies --diameter 300 --die-x 10 --die-y 10 --edge 3

Resolution R = k1 λ / NA; depth of focus DOF = k2 λ / NA².
Dies per wafer ≈ π (D/2 − edge)² / (die_x × die_y), a gross estimate.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class ProcessError(ValueError):
    pass


def resolution(wavelength_nm: float, na: float, k1: float = 0.35,
               k2: float = 0.5) -> dict:
    if wavelength_nm <= 0 or na <= 0 or k1 <= 0 or k2 <= 0:
        raise ProcessError("wavelength, NA and k factors must be positive")
    r_nm = k1 * wavelength_nm / na
    dof_nm = k2 * wavelength_nm / (na ** 2)
    return {"resolution_nm": r_nm, "dof_nm": dof_nm,
            "wavelength_nm": wavelength_nm, "na": na}


def dies(diameter_mm: float, die_x_mm: float, die_y_mm: float,
         edge_mm: float = 3.0) -> dict:
    if diameter_mm <= 0 or die_x_mm <= 0 or die_y_mm <= 0:
        raise ProcessError("diameter and die dimensions must be positive")
    if edge_mm < 0 or edge_mm * 2 >= diameter_mm:
        raise ProcessError("edge exclusion must be non-negative and smaller than the radius")
    usable_radius = diameter_mm / 2 - edge_mm
    area = math.pi * usable_radius ** 2
    gross = area / (die_x_mm * die_y_mm)
    return {"gross_dies": gross, "usable_area_mm2": area,
            "die_area_mm2": die_x_mm * die_y_mm, "diameter_mm": diameter_mm}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("resolution")
    p.add_argument("--wavelength", type=float, required=True)
    p.add_argument("--na", type=float, required=True)
    p.add_argument("--k1", type=float, default=0.35)
    p.add_argument("--k2", type=float, default=0.5)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("dies")
    p.add_argument("--diameter", type=float, required=True)
    p.add_argument("--die-x", type=float, required=True)
    p.add_argument("--die-y", type=float, required=True)
    p.add_argument("--edge", type=float, default=3.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "resolution":
            result = resolution(args.wavelength, args.na, args.k1, args.k2)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"resolution {result['resolution_nm']:.1f} nm  "
                  f"DOF {result['dof_nm']:.1f} nm")
            return 0
        result = dies(args.diameter, args.die_x, args.die_y, args.edge)
    except ProcessError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"gross dies {result['gross_dies']:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
