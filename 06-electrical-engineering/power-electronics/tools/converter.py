#!/usr/bin/env python3
"""Buck/boost operating point and switching-loss estimate.

Usage:
  converter.py buck --vin 24 --vout 12 --iout 2 --eff 0.9
  converter.py boost --vin 12 --vout 24 --iout 1
  converter.py loss --vin 24 --iout 2 --duty 0.5 --f 100e3 --tr 20e-9 --tf 20e-9 --rds 0.05

Units: V, A, Hz, seconds, ohms. Efficiency is 0-1.
"""

from __future__ import annotations

import argparse
import json
import sys


class ConverterError(ValueError):
    pass


def buck(vin: float, vout: float, iout: float, eff: float = 1.0) -> dict:
    if min(vin, vout, iout) <= 0:
        raise ConverterError("vin, vout and iout must be positive")
    if vout >= vin:
        raise ConverterError("buck requires vout < vin")
    if not 0 < eff <= 1:
        raise ConverterError("efficiency must be in (0, 1]")
    duty = vout / vin
    pout = vout * iout
    pin = pout / eff
    return {"duty": duty, "pout": pout, "pin": pin, "losses": pin - pout,
            "iin": pin / vin, "efficiency": eff}


def boost(vin: float, vout: float, iout: float, eff: float = 1.0) -> dict:
    if min(vin, vout, iout) <= 0:
        raise ConverterError("vin, vout and iout must be positive")
    if vout <= vin:
        raise ConverterError("boost requires vout > vin")
    if not 0 < eff <= 1:
        raise ConverterError("efficiency must be in (0, 1]")
    duty = 1 - vin / vout
    pout = vout * iout
    pin = pout / eff
    return {"duty": duty, "pout": pout, "pin": pin, "losses": pin - pout,
            "iin": pin / vin, "efficiency": eff}


def switching_loss(vin: float, iout: float, duty: float, freq: float,
                   tr: float, tf: float, rds_on: float) -> dict:
    if not 0 < duty < 1:
        raise ConverterError("duty must be in (0, 1)")
    if min(vin, iout, freq) <= 0 or tr < 0 or tf < 0 or rds_on < 0:
        raise ConverterError("invalid loss parameters")
    conduction = iout ** 2 * rds_on * duty
    switching = 0.5 * vin * iout * (tr + tf) * freq
    return {"conduction": conduction, "switching": switching,
            "total": conduction + switching}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("buck")
    p.add_argument("--vin", type=float, required=True)
    p.add_argument("--vout", type=float, required=True)
    p.add_argument("--iout", type=float, required=True)
    p.add_argument("--eff", type=float, default=1.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("boost")
    p.add_argument("--vin", type=float, required=True)
    p.add_argument("--vout", type=float, required=True)
    p.add_argument("--iout", type=float, required=True)
    p.add_argument("--eff", type=float, default=1.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("loss")
    p.add_argument("--vin", type=float, required=True)
    p.add_argument("--iout", type=float, required=True)
    p.add_argument("--duty", type=float, required=True)
    p.add_argument("--f", type=float, required=True)
    p.add_argument("--tr", type=float, required=True)
    p.add_argument("--tf", type=float, required=True)
    p.add_argument("--rds", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd in ("buck", "boost"):
            fn = buck if args.cmd == "buck" else boost
            result = fn(args.vin, args.vout, args.iout, args.eff)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"duty    {result['duty']:.4f}")
            print(f"pin     {result['pin']:.3f} W  (pout {result['pout']:.3f} W)")
            print(f"losses  {result['losses']:.3f} W")
            print(f"iin     {result['iin']:.3f} A")
            return 0
        result = switching_loss(args.vin, args.iout, args.duty, args.f,
                                args.tr, args.tf, args.rds)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"conduction  {result['conduction']:.3f} W")
        print(f"switching   {result['switching']:.3f} W")
        print(f"total       {result['total']:.3f} W")
        return 0
    except ConverterError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
