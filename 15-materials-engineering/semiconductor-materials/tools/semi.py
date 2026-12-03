#!/usr/bin/env python3
"""Semiconductor materials: carrier concentrations, resistivity, depletion width.

Usage:
  semi.py carriers --ni 1e10 --doping 1e16 --type n
  semi.py resistivity --n 1e16 --p 1e4 --mu-n 1350 --mu-p 480
  semi.py depletion --na 1e16 --nd 1e16 --vbi 0.7 --eps-r 11.7

Units: concentrations in cm^-3, mobilities in cm^2/(V s), resistivity in ohm cm,
widths in cm. Silicon at 300 K: ni ~ 1e10 cm^-3, eps_r ~ 11.7,
mu_n ~ 1350, mu_p ~ 480.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

Q = 1.602176634e-19  # C
EPS0 = 8.8541878128e-14  # F/cm


class SemiError(ValueError):
    pass


def carriers(ni: float, doping: float, kind: str = "n") -> dict:
    if ni <= 0 or doping <= 0:
        raise SemiError("intrinsic concentration and doping must be positive")
    if kind not in {"n", "p"}:
        raise SemiError("type must be 'n' or 'p'")
    if kind == "n":
        n, p = doping, ni * ni / doping
    else:
        p, n = doping, ni * ni / doping
    return {"n": n, "p": p, "majority": "electrons" if kind == "n" else "holes",
            "ni": ni, "doping": doping}


def resistivity(n: float, p: float, mu_n: float, mu_p: float) -> dict:
    if min(n, p, mu_n, mu_p) < 0:
        raise SemiError("concentrations and mobilities must be non-negative")
    sigma = Q * (n * mu_n + p * mu_p)
    if sigma <= 0:
        raise SemiError("conductivity is zero; provide a carrier concentration")
    return {"conductivity": sigma, "resistivity": 1 / sigma,
            "n": n, "p": p, "mu_n": mu_n, "mu_p": mu_p}


def depletion(na: float, nd: float, vbi: float, eps_r: float = 11.7) -> dict:
    if na <= 0 or nd <= 0:
        raise SemiError("doping concentrations must be positive")
    if vbi < 0:
        raise SemiError("built-in voltage must be non-negative")
    if eps_r <= 0:
        raise SemiError("relative permittivity must be positive")
    eps = eps_r * EPS0
    w = math.sqrt(2 * eps * vbi / Q * (1 / na + 1 / nd))
    return {"width": w, "width_um": w * 1e4, "na": na, "nd": nd,
            "vbi": vbi, "eps_r": eps_r,
            "xn": w * nd / (na + nd), "xp": w * na / (na + nd)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("carriers")
    p.add_argument("--ni", type=float, required=True)
    p.add_argument("--doping", type=float, required=True)
    p.add_argument("--type", dest="kind", default="n")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("resistivity")
    p.add_argument("--n", type=float, default=0.0)
    p.add_argument("--p", type=float, default=0.0)
    p.add_argument("--mu-n", type=float, default=1350.0)
    p.add_argument("--mu-p", type=float, default=480.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("depletion")
    p.add_argument("--na", type=float, required=True)
    p.add_argument("--nd", type=float, required=True)
    p.add_argument("--vbi", type=float, required=True)
    p.add_argument("--eps-r", type=float, default=11.7)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "carriers":
            result = carriers(args.ni, args.doping, args.kind)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"n {result['n']:.3e}  p {result['p']:.3e}  "
                  f"({result['majority']})")
            return 0
        if args.cmd == "resistivity":
            result = resistivity(args.n, args.p, args.mu_n, args.mu_p)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"resistivity {result['resistivity']:.4f} ohm cm  "
                  f"(sigma {result['conductivity']:.4e} S/cm)")
            return 0
        result = depletion(args.na, args.nd, args.vbi, args.eps_r)
    except SemiError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"depletion width {result['width_um']:.4f} um")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
