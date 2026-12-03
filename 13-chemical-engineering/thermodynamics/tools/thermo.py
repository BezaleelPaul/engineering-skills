#!/usr/bin/env python3
"""Chemical thermodynamics: Gibbs energy, equilibrium constant, van't Hoff.

Usage:
  thermo.py gibbs --h -100 --s 0.2 --t 298
  thermo.py keq --dg -20 --t 298
  thermo.py vantoff --k1 1e-3 --h 50 --t1 298 --t2 350

Enthalpy and Gibbs energy in kJ/mol, entropy in kJ/(mol K), temperature in K.
R = 8.314462618 J/(mol K).
"""

from __future__ import annotations

import argparse
import json
import math
import sys

R = 8.314462618  # J/(mol K)


class ThermoError(ValueError):
    pass


def gibbs(h_kj: float, s_kj: float, t: float) -> dict:
    if t <= 0:
        raise ThermoError("temperature must be positive (kelvin)")
    g = h_kj - t * s_kj
    return {"delta_h_kj": h_kj, "delta_s_kj": s_kj, "temperature": t,
            "delta_g_kj": g, "spontaneous": g < 0}


def equilibrium_constant(dg_kj: float, t: float) -> dict:
    if t <= 0:
        raise ThermoError("temperature must be positive (kelvin)")
    exponent = -dg_kj * 1000 / (R * t)
    if exponent > 700:
        raise ThermoError("equilibrium constant overflows float range")
    k = math.exp(exponent)
    return {"delta_g_kj": dg_kj, "temperature": t, "k": k,
            "favoured": "products" if dg_kj < 0 else "reactants"}


def vant_hoff(k1: float, h_kj: float, t1: float, t2: float) -> dict:
    if k1 <= 0 or t1 <= 0 or t2 <= 0:
        raise ThermoError("k1 and temperatures must be positive")
    k2 = k1 * math.exp(-h_kj * 1000 / R * (1 / t2 - 1 / t1))
    return {"k1": k1, "k2": k2, "t1": t1, "t2": t2, "delta_h_kj": h_kj,
            "increases": k2 > k1}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("gibbs")
    p.add_argument("--h", type=float, required=True, help="delta H in kJ/mol")
    p.add_argument("--s", type=float, required=True, help="delta S in kJ/(mol K)")
    p.add_argument("--t", type=float, default=298.15)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("keq")
    p.add_argument("--dg", type=float, required=True, help="delta G in kJ/mol")
    p.add_argument("--t", type=float, default=298.15)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("vantoff")
    p.add_argument("--k1", type=float, required=True)
    p.add_argument("--h", type=float, required=True, help="delta H in kJ/mol")
    p.add_argument("--t1", type=float, required=True)
    p.add_argument("--t2", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "gibbs":
            result = gibbs(args.h, args.s, args.t)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"delta G  {result['delta_g_kj']:.4f} kJ/mol at {result['temperature']:g} K")
            print("spontaneous" if result["spontaneous"] else "not spontaneous")
            return 0
        if args.cmd == "keq":
            result = equilibrium_constant(args.dg, args.t)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"K = {result['k']:.6g} at {result['temperature']:g} K "
                  f"(favours {result['favoured']})")
            return 0
        result = vant_hoff(args.k1, args.h, args.t1, args.t2)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"K({args.t2:g} K) = {result['k2']:.6g}")
        print("increases with temperature" if result["increases"]
              else "decreases with temperature")
        return 0
    except (ThermoError, OverflowError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
