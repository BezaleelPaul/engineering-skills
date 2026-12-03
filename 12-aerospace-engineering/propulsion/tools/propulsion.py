#!/usr/bin/env python3
"""Propulsion: thrust, specific fuel consumption and ideal Brayton efficiency.

Usage:
  propulsion.py thrust --mdot 50 --ve 600 --v0 250
  propulsion.py brayton --pressure-ratio 20 --gamma 1.4
  propulsion.py tsfc --thrust 20000 --fuel-flow 0.5

Thrust F = mdot (ve − v0). Ideal Brayton efficiency = 1 − rp^(−(γ−1)/γ).
TSFC = fuel mass flow / thrust (kg/(N·s), often g/(kN·s)).
"""

from __future__ import annotations

import argparse
import json
import sys


class PropulsionError(ValueError):
    pass


def thrust(mdot: float, ve: float, v0: float = 0.0) -> dict:
    if mdot <= 0 or ve <= 0 or v0 < 0:
        raise PropulsionError("mass flow and exhaust velocity must be positive")
    return {"thrust": mdot * (ve - v0), "mdot": mdot, "ve": ve, "v0": v0,
            "propulsive_efficiency": 2 * v0 / (ve + v0) if v0 > 0 else 0.0}


def brayton(pressure_ratio: float, gamma: float = 1.4) -> dict:
    if pressure_ratio <= 1 or not 1 < gamma < 2:
        raise PropulsionError("pressure ratio must exceed 1 and gamma in (1,2)")
    efficiency = 1 - pressure_ratio ** (-(gamma - 1) / gamma)
    return {"efficiency": efficiency, "pressure_ratio": pressure_ratio,
            "gamma": gamma}


def tsfc(thrust_n: float, fuel_flow: float) -> dict:
    if thrust_n <= 0 or fuel_flow < 0:
        raise PropulsionError("thrust must be positive and fuel flow non-negative")
    return {"tsfc": fuel_flow / thrust_n,
            "g_per_kn_s": fuel_flow * 1e6 / thrust_n,
            "thrust": thrust_n, "fuel_flow": fuel_flow}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("thrust")
    p.add_argument("--mdot", type=float, required=True)
    p.add_argument("--ve", type=float, required=True)
    p.add_argument("--v0", type=float, default=0.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("brayton")
    p.add_argument("--pressure-ratio", type=float, required=True)
    p.add_argument("--gamma", type=float, default=1.4)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("tsfc")
    p.add_argument("--thrust", type=float, required=True)
    p.add_argument("--fuel-flow", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "thrust":
            result = thrust(args.mdot, args.ve, args.v0)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"thrust {result['thrust']:.0f} N  "
                  f"eta_p {result['propulsive_efficiency']:.2%}")
            return 0
        if args.cmd == "brayton":
            result = brayton(args.pressure_ratio, args.gamma)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"ideal efficiency {result['efficiency']:.2%}")
            return 0
        result = tsfc(args.thrust, args.fuel_flow)
    except PropulsionError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"TSFC {result['g_per_kn_s']:.1f} g/(kN s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
