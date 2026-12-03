#!/usr/bin/env python3
"""Heat engines, heat pumps and heat-exchanger LMTD.

Usage:
  thermal.py carnot --th 800 --tc 300
  thermal.py heat --mass 2 --cp 4180 --dt 20
  thermal.py lmtd --thi 90 --tho 60 --tci 20 --tco 50 --flow counter

Temperatures in kelvin for carnot; celsius or kelvin for LMTD as long as they are
consistent. Efficiency = 1 - Tc/Th. COP_heat = Th/(Th-Tc), COP_cool = Tc/(Th-Tc).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class ThermalError(ValueError):
    pass


def carnot(th: float, tc: float) -> dict:
    if th <= 0 or tc <= 0:
        raise ThermalError("temperatures must be positive (kelvin)")
    if th <= tc:
        raise ThermalError("hot reservoir must be hotter than cold")
    efficiency = 1 - tc / th
    delta = th - tc
    return {"efficiency": efficiency, "cop_heat": th / delta,
            "cop_cool": tc / delta, "th": th, "tc": tc}


def heat(mass: float, cp: float, dt: float) -> dict:
    if mass < 0 or cp <= 0:
        raise ThermalError("mass must be non-negative and cp positive")
    return {"q": mass * cp * dt, "mass": mass, "cp": cp, "dt": dt}


def lmtd(thi: float, tho: float, tci: float, tco: float,
         flow: str = "counter") -> dict:
    if flow not in {"counter", "parallel"}:
        raise ThermalError("flow must be 'counter' or 'parallel'")
    if flow == "counter":
        d1, d2 = thi - tco, tho - tci
    else:
        d1, d2 = thi - tci, tho - tco
    if d1 <= 0 or d2 <= 0:
        raise ThermalError("temperature differences must be positive")
    if abs(d1 - d2) < 1e-12:
        value = d1
    else:
        value = (d1 - d2) / math.log(d1 / d2)
    return {"lmtd": value, "d1": d1, "d2": d2, "flow": flow}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("carnot")
    p.add_argument("--th", type=float, required=True)
    p.add_argument("--tc", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("heat")
    p.add_argument("--mass", type=float, required=True)
    p.add_argument("--cp", type=float, required=True)
    p.add_argument("--dt", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("lmtd")
    p.add_argument("--thi", type=float, required=True)
    p.add_argument("--tho", type=float, required=True)
    p.add_argument("--tci", type=float, required=True)
    p.add_argument("--tco", type=float, required=True)
    p.add_argument("--flow", default="counter")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "carnot":
            result = carnot(args.th, args.tc)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"efficiency {result['efficiency'] * 100:.1f}%")
            print(f"COP heat {result['cop_heat']:.3f}  "
                  f"COP cool {result['cop_cool']:.3f}")
            return 0
        if args.cmd == "heat":
            result = heat(args.mass, args.cp, args.dt)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Q {result['q']:.1f} J")
            return 0
        result = lmtd(args.thi, args.tho, args.tci, args.tco, args.flow)
    except ThermalError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"LMTD {result['lmtd']:.2f} K  ({result['flow']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
