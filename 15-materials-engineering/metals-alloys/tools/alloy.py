#!/usr/bin/env python3
"""Alloy helpers: carbon equivalent for weldability and rule-of-mixtures density.

Usage:
  alloy.py ce --c 0.2 --mn 1.0 --cr 0.1 --mo 0.02 --v 0.01 --ni 0.1 --cu 0.1
  alloy.py mix --phase "0.7:7.8,0.3:2.7"

Carbon equivalent (IIW):
  CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15
CE <= 0.40 is readily weldable; 0.40-0.45 needs care; above 0.45 needs preheat
and a qualified procedure. The thresholds are guidance, not a substitute for the
standard and a procedure test.
"""

from __future__ import annotations

import argparse
import json
import sys


class AlloyError(ValueError):
    pass


def carbon_equivalent(c: float, mn: float = 0.0, cr: float = 0.0,
                      mo: float = 0.0, v: float = 0.0, ni: float = 0.0,
                      cu: float = 0.0) -> dict:
    values = [c, mn, cr, mo, v, ni, cu]
    if any(x < 0 for x in values):
        raise AlloyError("composition values must be non-negative")
    ce = c + mn / 6 + (cr + mo + v) / 5 + (ni + cu) / 15
    if ce <= 0.40:
        verdict = "readily weldable"
    elif ce <= 0.45:
        verdict = "care required"
    else:
        verdict = "preheat and qualified procedure"
    return {"ce": ce, "verdict": verdict}


def mix(phases: list[tuple[float, float]]) -> dict:
    if not phases:
        raise AlloyError("provide at least one phase")
    total = sum(f for f, _ in phases)
    if abs(total - 1.0) > 1e-6:
        raise AlloyError("phase fractions must sum to 1")
    if any(f < 0 or d <= 0 for f, d in phases):
        raise AlloyError("fractions non-negative and densities positive")
    density = sum(f * d for f, d in phases)
    return {"density": density, "phases": len(phases)}


def parse_phases(text: str) -> list[tuple[float, float]]:
    phases = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            fraction, density = chunk.split(":")
            phases.append((float(fraction), float(density)))
        except ValueError as exc:
            raise AlloyError(f"invalid phase {chunk!r}, expected fraction:density") from exc
    return phases


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("ce")
    p.add_argument("--c", type=float, required=True)
    p.add_argument("--mn", type=float, default=0.0)
    p.add_argument("--cr", type=float, default=0.0)
    p.add_argument("--mo", type=float, default=0.0)
    p.add_argument("--v", type=float, default=0.0)
    p.add_argument("--ni", type=float, default=0.0)
    p.add_argument("--cu", type=float, default=0.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("mix")
    p.add_argument("--phase", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "ce":
            result = carbon_equivalent(args.c, args.mn, args.cr, args.mo,
                                       args.v, args.ni, args.cu)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"CE {result['ce']:.3f}  {result['verdict']}")
            return 0
        result = mix(parse_phases(args.phase))
    except AlloyError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"density {result['density']:.3f} g/cm3")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
