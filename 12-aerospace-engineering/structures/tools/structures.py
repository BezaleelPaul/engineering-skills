#!/usr/bin/env python3
"""Aerospace structures: bending stress and column buckling.

Usage:
  structures.py beam --moment 1000 --c 0.05 --inertia 1e-6
  structures.py buckling --e 70e9 --inertia 1e-6 --length 2 --k 1

Bending stress σ = M c / I. Euler buckling Pcr = π² E I / (K L)², with K the
effective-length factor (1 pinned-pinned, 0.5 fixed-fixed, 2 cantilever).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class StructuresError(ValueError):
    pass


def beam(moment: float, c: float, inertia: float) -> dict:
    if c <= 0 or inertia <= 0:
        raise StructuresError("distance to extreme fibre and inertia must be positive")
    stress = moment * c / inertia
    return {"stress": stress, "moment": moment, "c": c, "inertia": inertia}


def buckling(e: float, inertia: float, length: float, k: float = 1.0) -> dict:
    if e <= 0 or inertia <= 0 or length <= 0 or k <= 0:
        raise StructuresError("modulus, inertia, length and K must be positive")
    effective = k * length
    return {"pcr": math.pi ** 2 * e * inertia / effective ** 2,
            "effective_length": effective, "e": e, "inertia": inertia,
            "length": length, "k": k}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("beam")
    p.add_argument("--moment", type=float, required=True)
    p.add_argument("--c", type=float, required=True)
    p.add_argument("--inertia", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("buckling")
    p.add_argument("--e", type=float, required=True)
    p.add_argument("--inertia", type=float, required=True)
    p.add_argument("--length", type=float, required=True)
    p.add_argument("--k", type=float, default=1.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "beam":
            result = beam(args.moment, args.c, args.inertia)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"stress {result['stress']:.3e} Pa")
            return 0
        result = buckling(args.e, args.inertia, args.length, args.k)
    except StructuresError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"Pcr {result['pcr']:.3e} N  (Le {result['effective_length']:.3f} m)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
