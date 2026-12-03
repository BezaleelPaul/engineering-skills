#!/usr/bin/env python3
"""Flight dynamics: climb rate, turn performance and load factor.

Usage:
  flight.py climb --thrust 20000 --drag 15000 --v 100 --weight 50000
  flight.py turn --v 100 --bank 30

Rate of climb = (T − D) V / W. Level turn: n = 1/cos(bank), radius = V²/(g√(n²−1)).
"""

from __future__ import annotations

import argparse
import json
import math
import sys

G0 = 9.80665


class FlightError(ValueError):
    pass


def climb(thrust: float, drag: float, v: float, weight: float) -> dict:
    if v <= 0 or weight <= 0:
        raise FlightError("speed and weight must be positive")
    excess = thrust - drag
    return {"roc": excess * v / weight, "excess_power": excess * v,
            "excess_thrust": excess, "v": v, "weight": weight}


def turn(v: float, bank_deg: float) -> dict:
    if v <= 0:
        raise FlightError("speed must be positive")
    if not 0 <= bank_deg < 90:
        raise FlightError("bank must be in [0, 90) degrees")
    bank = math.radians(bank_deg)
    load_factor = 1 / math.cos(bank)
    if bank_deg == 0:
        radius = float("inf")
        rate = 0.0
    else:
        radius = v * v / (G0 * math.sqrt(load_factor ** 2 - 1))
        rate = v / radius
    return {"load_factor": load_factor, "radius": radius,
            "turn_rate": rate, "bank": bank_deg, "v": v}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("climb")
    p.add_argument("--thrust", type=float, required=True)
    p.add_argument("--drag", type=float, required=True)
    p.add_argument("--v", type=float, required=True)
    p.add_argument("--weight", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("turn")
    p.add_argument("--v", type=float, required=True)
    p.add_argument("--bank", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "climb":
            result = climb(args.thrust, args.drag, args.v, args.weight)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"ROC {result['roc']:.2f} m/s  "
                  f"excess power {result['excess_power']:.0f} W")
            return 0
        result = turn(args.v, args.bank)
    except FlightError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"load factor {result['load_factor']:.3f}  "
          f"radius {result['radius']:.1f} m")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
