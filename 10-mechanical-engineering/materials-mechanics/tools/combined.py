#!/usr/bin/env python3
"""Combined loading: principal stresses, von Mises and yield safety factor.

Usage:
  combined.py analyse --axial 10e6 --bending 50e6 --torsion 40e6 --yield 250e6
  combined.py analyse --axial -20e6 --bending 0 --torsion 30e6 --yield 355e6 --json

Plane-stress state: sigma_x = axial + bending (signed), tau_xy = torsion.
Units are Pa; output is Pa and MPa where useful.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class StressError(ValueError):
    pass


def analyse(axial: float, bending: float, torsion: float, yield_strength: float) -> dict:
    if yield_strength <= 0:
        raise StressError("yield strength must be positive")
    sigma_x = axial + bending
    tau_xy = torsion
    centre = sigma_x / 2
    radius = math.hypot(centre, tau_xy)
    sigma_1 = centre + radius
    sigma_2 = centre - radius
    max_shear = radius
    von_mises = math.sqrt(sigma_x ** 2 + 3 * tau_xy ** 2)
    safety = yield_strength / von_mises if von_mises > 0 else float("inf")
    return {
        "sigma_x": sigma_x,
        "tau_xy": tau_xy,
        "principal_1": sigma_1,
        "principal_2": sigma_2,
        "max_shear": max_shear,
        "von_mises": von_mises,
        "yield_strength": yield_strength,
        "safety_factor": safety,
        "yields": von_mises >= yield_strength,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analyse")
    p.add_argument("--axial", type=float, required=True)
    p.add_argument("--bending", type=float, default=0.0)
    p.add_argument("--torsion", type=float, default=0.0)
    p.add_argument("--yield", dest="yield_strength", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = analyse(args.axial, args.bending, args.torsion, args.yield_strength)
    except StressError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"sigma_x            {result['sigma_x'] / 1e6:.3f} MPa")
    print(f"tau_xy             {result['tau_xy'] / 1e6:.3f} MPa")
    print(f"principal 1        {result['principal_1'] / 1e6:.3f} MPa")
    print(f"principal 2        {result['principal_2'] / 1e6:.3f} MPa")
    print(f"max shear          {result['max_shear'] / 1e6:.3f} MPa")
    print(f"von Mises          {result['von_mises'] / 1e6:.3f} MPa")
    print(f"safety factor      {result['safety_factor']:.3f}")
    print("YIELDS" if result["yields"] else "safe against yield")
    return 1 if result["yields"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
