#!/usr/bin/env python3
"""Polymer basics: degree of polymerisation, copolymer Tg (Fox) and crystallinity.

Usage:
  polymer.py dp --mn 100000 --monomer 104
  polymer.py fox --w1 0.4 --tg1 373 --w2 0.6 --tg2 243
  polymer.py crystallinity --rho 0.95 --rho-amorphous 0.85 --rho-crystal 1.0

Fox equation: 1/Tg = w1/Tg1 + w2/Tg2, with Tg in kelvin.
Crystallinity from density: Xc = (rho_c/rho)(rho - rho_a)/(rho_c - rho_a).
"""

from __future__ import annotations

import argparse
import json
import sys


class PolymerError(ValueError):
    pass


def degree_of_polymerisation(mn: float, monomer: float) -> dict:
    if mn <= 0 or monomer <= 0:
        raise PolymerError("molecular weights must be positive")
    return {"dp": mn / monomer, "mn": mn, "monomer": monomer}


def fox(w1: float, tg1_k: float, w2: float, tg2_k: float) -> dict:
    if not 0 <= w1 <= 1 or not 0 <= w2 <= 1:
        raise PolymerError("weight fractions must be in [0, 1]")
    if abs(w1 + w2 - 1) > 1e-6:
        raise PolymerError("weight fractions must sum to 1")
    if tg1_k <= 0 or tg2_k <= 0:
        raise PolymerError("glass transition temperatures must be positive kelvin")
    tg = 1 / (w1 / tg1_k + w2 / tg2_k)
    return {"tg_k": tg, "tg_c": tg - 273.15, "w1": w1, "w2": w2}


def crystallinity(rho: float, rho_amorphous: float, rho_crystal: float) -> dict:
    if not 0 < rho_amorphous < rho_crystal:
        raise PolymerError("need 0 < rho_amorphous < rho_crystal")
    if not rho_amorphous <= rho <= rho_crystal:
        raise PolymerError("density must lie between the amorphous and crystal values")
    xc = (rho_crystal / rho) * (rho - rho_amorphous) / (rho_crystal - rho_amorphous)
    return {"crystallinity": xc, "rho": rho,
            "rho_amorphous": rho_amorphous, "rho_crystal": rho_crystal}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("dp")
    p.add_argument("--mn", type=float, required=True)
    p.add_argument("--monomer", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("fox")
    p.add_argument("--w1", type=float, required=True)
    p.add_argument("--tg1", type=float, required=True, help="kelvin")
    p.add_argument("--w2", type=float, required=True)
    p.add_argument("--tg2", type=float, required=True, help="kelvin")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("crystallinity")
    p.add_argument("--rho", type=float, required=True)
    p.add_argument("--rho-amorphous", type=float, required=True)
    p.add_argument("--rho-crystal", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "dp":
            result = degree_of_polymerisation(args.mn, args.monomer)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"DP {result['dp']:.1f}")
            return 0
        if args.cmd == "fox":
            result = fox(args.w1, args.tg1, args.w2, args.tg2)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Tg {result['tg_k']:.1f} K  ({result['tg_c']:.1f} C)")
            return 0
        result = crystallinity(args.rho, args.rho_amorphous,
                               args.rho_crystal)
    except PolymerError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"crystallinity {result['crystallinity'] * 100:.1f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
