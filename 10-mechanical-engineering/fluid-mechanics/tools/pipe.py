#!/usr/bin/env python3
"""Pipe flow: Reynolds number, friction factor and pressure drop.

Usage:
  pipe.py re --density 1000 --velocity 2 --diameter 0.05 --viscosity 0.001
  pipe.py friction --re 100000 --roughness 0.000045 --diameter 0.05
  pipe.py drop --friction 0.018 --length 10 --diameter 0.05 --density 1000 --velocity 2
  pipe.py power --flow 0.004 --drop 18000 --efficiency 0.7

Laminar (Re < 2300): f = 64/Re. Turbulent: Swamee-Jain explicit approximation to
Colebrook. Pressure drop: Δp = f (L/D) (ρ v² / 2). Pump power: Q Δp / η.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class PipeError(ValueError):
    pass


def reynolds(density: float, velocity: float, diameter: float,
             viscosity: float) -> dict:
    if density <= 0 or diameter <= 0 or viscosity <= 0:
        raise PipeError("density, diameter and viscosity must be positive")
    if velocity < 0:
        raise PipeError("velocity must be non-negative")
    re = density * velocity * diameter / viscosity
    regime = "laminar" if re < 2300 else "transitional" if re < 4000 else "turbulent"
    return {"re": re, "regime": regime}


def friction(re: float, roughness: float = 0.0, diameter: float = 1.0) -> dict:
    if re <= 0:
        raise PipeError("Reynolds number must be positive")
    if roughness < 0 or diameter <= 0:
        raise PipeError("roughness must be non-negative and diameter positive")
    if re < 2300:
        return {"friction_factor": 64 / re, "regime": "laminar", "re": re}
    relative = roughness / diameter
    f = 0.25 / math.log10(relative / 3.7 + 5.74 / re ** 0.9) ** 2
    return {"friction_factor": f, "regime": "turbulent", "re": re,
            "relative_roughness": relative}


def drop(f: float, length: float, diameter: float, density: float,
         velocity: float) -> dict:
    if f <= 0 or length < 0 or diameter <= 0 or density <= 0:
        raise PipeError("friction, length, diameter and density must be positive")
    if velocity < 0:
        raise PipeError("velocity must be non-negative")
    dp = f * (length / diameter) * density * velocity ** 2 / 2
    return {"pressure_drop": dp, "head_loss": dp / (density * 9.81),
            "f": f, "length": length, "diameter": diameter}


def power(flow: float, dp: float, efficiency: float = 1.0) -> dict:
    if flow < 0 or dp < 0:
        raise PipeError("flow and pressure drop must be non-negative")
    if not 0 < efficiency <= 1:
        raise PipeError("efficiency must be in (0, 1]")
    hydraulic = flow * dp
    return {"hydraulic_power": hydraulic,
            "shaft_power": hydraulic / efficiency,
            "efficiency": efficiency}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("re")
    p.add_argument("--density", type=float, required=True)
    p.add_argument("--velocity", type=float, required=True)
    p.add_argument("--diameter", type=float, required=True)
    p.add_argument("--viscosity", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("friction")
    p.add_argument("--re", type=float, required=True)
    p.add_argument("--roughness", type=float, default=0.0)
    p.add_argument("--diameter", type=float, default=1.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("drop")
    p.add_argument("--friction", type=float, required=True)
    p.add_argument("--length", type=float, required=True)
    p.add_argument("--diameter", type=float, required=True)
    p.add_argument("--density", type=float, required=True)
    p.add_argument("--velocity", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("power")
    p.add_argument("--flow", type=float, required=True)
    p.add_argument("--drop", type=float, required=True)
    p.add_argument("--efficiency", type=float, default=1.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "re":
            result = reynolds(args.density, args.velocity, args.diameter,
                              args.viscosity)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Re {result['re']:.1f}  {result['regime']}")
            return 0
        if args.cmd == "friction":
            result = friction(args.re, args.roughness, args.diameter)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"f {result['friction_factor']:.5f}  {result['regime']}")
            return 0
        if args.cmd == "power":
            result = power(args.flow, args.drop, args.efficiency)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"hydraulic {result['hydraulic_power']:.1f} W  "
                  f"shaft {result['shaft_power']:.1f} W")
            return 0
        result = drop(args.friction, args.length, args.diameter, args.density,
                      args.velocity)
    except PipeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"pressure drop {result['pressure_drop']:.1f} Pa  "
          f"head {result['head_loss']:.3f} m")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
