#!/usr/bin/env python3
"""Yield and reliability: defect-limited yield models and Arrhenius acceleration.

Usage:
  yield.py wafer --defect-density 0.5 --area 1.0
  yield.py arrhenius --ea 0.7 --t-use 55 --t-stress 125

Poisson: Y = e^(−D A). Murphy: Y = ((1 − e^(−D A)) / (D A))². Seeds: Y = 1/(1 + D A).
Arrhenius acceleration factor: AF = exp((Ea/k)(1/T_use − 1/T_stress)), k = 8.617e−5 eV/K.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

K_BOLTZMANN = 8.617333262e-5


class YieldError(ValueError):
    pass


def wafer(defect_density: float, area: float) -> dict:
    if defect_density < 0 or area <= 0:
        raise YieldError("defect density non-negative and die area positive")
    da = defect_density * area
    poisson = math.exp(-da)
    murphy = ((1 - math.exp(-da)) / da) ** 2 if da > 0 else 1.0
    seeds = 1 / (1 + da)
    return {"poisson": poisson, "murphy": murphy, "seeds": seeds,
            "defect_density": defect_density, "area": area}


def arrhenius(ea: float, t_use_c: float, t_stress_c: float) -> dict:
    if ea <= 0:
        raise YieldError("activation energy must be positive")
    t_use = t_use_c + 273.15
    t_stress = t_stress_c + 273.15
    if t_use <= 0 or t_stress <= 0:
        raise YieldError("temperatures must be above absolute zero")
    if t_stress <= t_use:
        raise YieldError("stress temperature must exceed use temperature")
    exponent = (ea / K_BOLTZMANN) * (1 / t_use - 1 / t_stress)
    return {"acceleration_factor": math.exp(exponent), "ea": ea,
            "t_use_c": t_use_c, "t_stress_c": t_stress_c}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("wafer")
    p.add_argument("--defect-density", type=float, required=True)
    p.add_argument("--area", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("arrhenius")
    p.add_argument("--ea", type=float, required=True)
    p.add_argument("--t-use", type=float, required=True)
    p.add_argument("--t-stress", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "wafer":
            result = wafer(args.defect_density, args.area)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"yield Poisson {result['poisson']:.3f}  "
                  f"Murphy {result['murphy']:.3f}  Seeds {result['seeds']:.3f}")
            return 0
        result = arrhenius(args.ea, args.t_use, args.t_stress)
    except YieldError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"acceleration factor {result['acceleration_factor']:.1f}x")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
