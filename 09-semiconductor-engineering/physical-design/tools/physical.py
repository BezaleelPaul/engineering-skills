#!/usr/bin/env python3
"""Physical design: core area from gates and wire RC delay.

Usage:
  physical.py area --gates 1000000 --gate-area 1.0 --utilization 0.7
  physical.py wire --length 1000 --r-per-um 0.1 --c-per-um 0.2

Core area = gates × gate area ÷ utilisation. Wire delay uses the Elmore
approximation 0.69 R C; with R in ohms and C in femtofarads, RC is in picoseconds
(Ω·fF × 1e-3 = ps).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class PhysicalError(ValueError):
    pass


def area(gates: float, gate_area: float, utilization: float) -> dict:
    if gates <= 0 or gate_area <= 0:
        raise PhysicalError("gates and gate area must be positive")
    if not 0 < utilization <= 1:
        raise PhysicalError("utilisation must be in (0, 1]")
    core = gates * gate_area / utilization
    return {"core_area_um2": core, "side_um": math.sqrt(core),
            "gates": gates, "utilization": utilization}


def wire(length: float, r_per_um: float, c_per_um: float) -> dict:
    if length <= 0 or r_per_um <= 0 or c_per_um <= 0:
        raise PhysicalError("length and per-unit values must be positive")
    resistance = r_per_um * length
    capacitance = c_per_um * length
    delay_ps = 0.69 * resistance * capacitance / 1000
    return {"resistance_ohm": resistance, "capacitance_ff": capacitance,
            "delay_ps": delay_ps, "length_um": length}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("area")
    p.add_argument("--gates", type=float, required=True)
    p.add_argument("--gate-area", type=float, required=True)
    p.add_argument("--utilization", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("wire")
    p.add_argument("--length", type=float, required=True)
    p.add_argument("--r-per-um", type=float, required=True)
    p.add_argument("--c-per-um", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "area":
            result = area(args.gates, args.gate_area, args.utilization)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"core {result['core_area_um2']:.0f} um2  "
                  f"side {result['side_um']:.0f} um")
            return 0
        result = wire(args.length, args.r_per_um, args.c_per_um)
    except PhysicalError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"R {result['resistance_ohm']:.1f} ohm  "
          f"C {result['capacitance_ff']:.1f} fF  "
          f"delay {result['delay_ps']:.2f} ps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
