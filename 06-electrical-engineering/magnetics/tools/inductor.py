#!/usr/bin/env python3
"""Magnetics: buck inductor sizing, stored energy, saturation flux.

Usage:
  inductor.py buck --vin 24 --vout 12 --f 100e3 --iout 2 --ripple 0.3
  inductor.py energy --l 100e-6 --i 3
  inductor.py flux --n 40 --ae 100e-6 --l 100e-6 --i 3

Units: V, A, H, Hz, m^2, T.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class MagneticError(ValueError):
    pass


def buck_inductor(vin: float, vout: float, freq: float, iout: float,
                  ripple: float = 0.3) -> dict:
    if min(vin, vout, freq, iout) <= 0:
        raise MagneticError("vin, vout, frequency and current must be positive")
    if vout >= vin:
        raise MagneticError("buck requires vout < vin")
    if not 0 < ripple < 1:
        raise MagneticError("ripple fraction must be between 0 and 1")
    duty = vout / vin
    delta_i = ripple * iout
    inductance = (vin - vout) * duty / (delta_i * freq)
    peak = iout + delta_i / 2
    return {"duty": duty, "delta_i": delta_i, "inductance": inductance,
            "peak_current": peak, "rms_current": math.sqrt(iout ** 2 + delta_i ** 2 / 12)}


def energy(inductance: float, current: float) -> dict:
    if inductance <= 0:
        raise MagneticError("inductance must be positive")
    return {"energy": 0.5 * inductance * current ** 2, "inductance": inductance,
            "current": current}


def flux_density(turns: int, area: float, inductance: float, current: float) -> dict:
    if turns <= 0 or area <= 0:
        raise MagneticError("turns and area must be positive")
    b = inductance * current / (turns * area)
    return {"flux_density": b, "turns": turns, "area": area}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("buck")
    p.add_argument("--vin", type=float, required=True)
    p.add_argument("--vout", type=float, required=True)
    p.add_argument("--f", type=float, required=True)
    p.add_argument("--iout", type=float, required=True)
    p.add_argument("--ripple", type=float, default=0.3)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("energy")
    p.add_argument("--l", type=float, required=True)
    p.add_argument("--i", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("flux")
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--ae", type=float, required=True)
    p.add_argument("--l", type=float, required=True)
    p.add_argument("--i", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "buck":
            result = buck_inductor(args.vin, args.vout, args.f, args.iout, args.ripple)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"duty        {result['duty']:.4f}")
            print(f"delta I     {result['delta_i']:.4f} A")
            print(f"L required  {result['inductance'] * 1e6:.2f} uH")
            print(f"peak        {result['peak_current']:.4f} A")
            return 0
        if args.cmd == "energy":
            result = energy(args.l, args.i)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"energy  {result['energy'] * 1000:.4f} mJ")
            return 0
        result = flux_density(args.n, args.ae, args.l, args.i)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"B = {result['flux_density']:.4f} T")
        return 0
    except MagneticError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
