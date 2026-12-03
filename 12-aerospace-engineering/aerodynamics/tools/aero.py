#!/usr/bin/env python3
"""Aerodynamics: lift, induced drag and the standard atmosphere.

Usage:
  aero.py lift --rho 1.225 --v 50 --s 16 --cl 1.2
  aero.py drag --cd0 0.02 --cl 0.6 --ar 8 --e 0.8
  aero.py isa --altitude 10000

Lift L = 0.5 ρ V² S CL. Induced drag coefficient CDi = CL²/(π AR e); total
CD = CD0 + CDi. ISA: T = 288.15 − 0.0065 h (troposphere), p and ρ follow.
"""

from __future__ import annotations

import argparse
import json
import sys

G0 = 9.80665
R_AIR = 287.05
T0 = 288.15
P0 = 101325.0
LAPSE = 0.0065


class AeroError(ValueError):
    pass


def lift(rho: float, v: float, s: float, cl: float) -> dict:
    if rho <= 0 or v < 0 or s <= 0:
        raise AeroError("density and area must be positive; speed non-negative")
    q = 0.5 * rho * v * v
    return {"lift": q * s * cl, "dynamic_pressure": q,
            "rho": rho, "v": v, "s": s, "cl": cl}


def drag(cd0: float, cl: float, ar: float, efficiency: float = 0.8) -> dict:
    if cd0 < 0 or ar <= 0 or not 0 < efficiency <= 1:
        raise AeroError("CD0 non-negative; aspect ratio and efficiency positive")
    induced = cl * cl / (3.141592653589793 * ar * efficiency)
    return {"cd": cd0 + induced, "cd0": cd0, "cdi": induced,
            "ld": cl / (cd0 + induced) if (cd0 + induced) > 0 else 0.0}


def isa(altitude: float) -> dict:
    if not 0 <= altitude <= 11000:
        raise AeroError("this ISA model covers 0–11,000 m")
    temp = T0 - LAPSE * altitude
    pressure = P0 * (temp / T0) ** (G0 / (R_AIR * LAPSE))
    density = pressure / (R_AIR * temp)
    return {"temperature_k": temp, "pressure_pa": pressure,
            "density": density, "altitude": altitude}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("lift")
    p.add_argument("--rho", type=float, required=True)
    p.add_argument("--v", type=float, required=True)
    p.add_argument("--s", type=float, required=True)
    p.add_argument("--cl", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("drag")
    p.add_argument("--cd0", type=float, required=True)
    p.add_argument("--cl", type=float, required=True)
    p.add_argument("--ar", type=float, required=True)
    p.add_argument("--e", dest="efficiency", type=float, default=0.8)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("isa")
    p.add_argument("--altitude", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "lift":
            result = lift(args.rho, args.v, args.s, args.cl)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"lift {result['lift']:.1f} N  "
                  f"q {result['dynamic_pressure']:.1f} Pa")
            return 0
        if args.cmd == "drag":
            result = drag(args.cd0, args.cl, args.ar, args.efficiency)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"CD {result['cd']:.4f}  CDi {result['cdi']:.4f}  "
                  f"L/D {result['ld']:.1f}")
            return 0
        result = isa(args.altitude)
    except AeroError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"T {result['temperature_k']:.1f} K  p {result['pressure_pa']:.0f} Pa  "
          f"rho {result['density']:.4f} kg/m3")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
