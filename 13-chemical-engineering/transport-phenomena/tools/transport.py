#!/usr/bin/env python3
"""Transport correlations: heat- and mass-transfer coefficients.

Usage:
  transport.py heat --re 10000 --pr 7 --k 0.6 --d 0.05
  transport.py mass --re 10000 --sc 1000 --d 0.05 --diff 1e-9

Dittus-Boelter: Nu = 0.023 Re^0.8 Pr^0.4 (heating). h = Nu k / D.
Mass analog: Sh = 0.023 Re^0.8 Sc^0.4, kc = Sh D_ab / D.
"""

from __future__ import annotations

import argparse
import json
import sys


class TransportError(ValueError):
    pass


def heat(re: float, pr: float, k: float, d: float) -> dict:
    if re <= 0 or pr <= 0 or k <= 0 or d <= 0:
        raise TransportError("Re, Pr, conductivity and diameter must be positive")
    nu = 0.023 * re ** 0.8 * pr ** 0.4
    h = nu * k / d
    return {"nusselt": nu, "h": h, "re": re, "pr": pr, "k": k, "d": d}


def mass(re: float, sc: float, d: float, diff: float) -> dict:
    if re <= 0 or sc <= 0 or d <= 0 or diff <= 0:
        raise TransportError("Re, Sc, diameter and diffusivity must be positive")
    sh = 0.023 * re ** 0.8 * sc ** 0.4
    kc = sh * diff / d
    return {"sherwood": sh, "kc": kc, "re": re, "sc": sc,
            "d": d, "diff": diff}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("heat")
    p.add_argument("--re", type=float, required=True)
    p.add_argument("--pr", type=float, required=True)
    p.add_argument("--k", type=float, required=True)
    p.add_argument("--d", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("mass")
    p.add_argument("--re", type=float, required=True)
    p.add_argument("--sc", type=float, required=True)
    p.add_argument("--d", type=float, required=True)
    p.add_argument("--diff", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "heat":
            result = heat(args.re, args.pr, args.k, args.d)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Nu {result['nusselt']:.1f}  h {result['h']:.1f} W/m2K")
            return 0
        result = mass(args.re, args.sc, args.d, args.diff)
    except TransportError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"Sh {result['sherwood']:.1f}  kc {result['kc']:.3e} m/s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
