#!/usr/bin/env python3
"""Resistor divider and RC transient calculations with tolerance analysis.

Usage:
  divider.py divider --vin 12 --r1 10000 --r2 2200 [--tol 0.01]
  divider.py solve   --vin 12 --vout 3.3 --r1 10000
  divider.py rc      --v 5 --r 1000 --c 1e-6 --t 1e-3
"""
from __future__ import annotations

import argparse
import math


def divider(vin: float, r1: float, r2: float) -> dict:
    if r1 <= 0 or r2 <= 0:
        raise ValueError("resistances must be positive")
    vout = vin * r2 / (r1 + r2)
    current = vin / (r1 + r2)
    return {
        "vout": vout,
        "current": current,
        "p_r1": current * current * r1,
        "p_r2": current * current * r2,
        "ratio": r2 / (r1 + r2),
    }


def worst_case(vin: float, r1: float, r2: float, tol: float) -> tuple[float, float]:
    """Extremes of Vout when each resistor is within +/- tol of nominal."""
    lo_r1, hi_r1 = r1 * (1 - tol), r1 * (1 + tol)
    lo_r2, hi_r2 = r2 * (1 - tol), r2 * (1 + tol)
    # Vout rises with r2 and falls with r1
    v_min = vin * lo_r2 / (hi_r1 + lo_r2)
    v_max = vin * hi_r2 / (lo_r1 + hi_r2)
    return v_min, v_max


def solve_r2(vin: float, vout: float, r1: float) -> float:
    if not 0 < vout < vin:
        raise ValueError("require 0 < vout < vin")
    return r1 * vout / (vin - vout)


def rc_step(v: float, r: float, c: float, t: float) -> dict:
    if r <= 0 or c <= 0 or t < 0:
        raise ValueError("r, c must be positive and t non-negative")
    tau = r * c
    vc = v * (1 - math.exp(-t / tau))
    return {"tau": tau, "vc": vc, "percent": 100 * vc / v, "current": (v - vc) / r}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("divider")
    p.add_argument("--vin", type=float, required=True)
    p.add_argument("--r1", type=float, required=True)
    p.add_argument("--r2", type=float, required=True)
    p.add_argument("--tol", type=float, default=0.0)

    p = sub.add_parser("solve")
    p.add_argument("--vin", type=float, required=True)
    p.add_argument("--vout", type=float, required=True)
    p.add_argument("--r1", type=float, required=True)

    p = sub.add_parser("rc")
    p.add_argument("--v", type=float, required=True)
    p.add_argument("--r", type=float, required=True)
    p.add_argument("--c", type=float, required=True)
    p.add_argument("--t", type=float, required=True)

    args = parser.parse_args(argv)
    if args.cmd == "divider":
        d = divider(args.vin, args.r1, args.r2)
        print(f"Vout      {d['vout']:.4f} V  ({d['ratio'] * 100:.2f}% of Vin)")
        print(f"Current   {d['current'] * 1000:.3f} mA")
        print(f"P(R1)     {d['p_r1'] * 1000:.3f} mW   P(R2) {d['p_r2'] * 1000:.3f} mW")
        if args.tol:
            lo, hi = worst_case(args.vin, args.r1, args.r2, args.tol)
            print(f"Worst case +/-{args.tol * 100:.1f}%: {lo:.4f} .. {hi:.4f} V "
                  f"(+/-{100 * (hi - lo) / (2 * d['vout']):.2f}% around nominal)")
    elif args.cmd == "solve":
        r2 = solve_r2(args.vin, args.vout, args.r1)
        print(f"R2 = {r2:.2f} ohm  (use nearest E24 value and re-check Vout)")
    else:
        r = rc_step(args.v, args.r, args.c, args.t)
        print(f"tau       {r['tau'] * 1000:.4f} ms")
        print(f"Vc(t)     {r['vc']:.4f} V  ({r['percent']:.2f}% of step)")
        print(f"I(t)      {r['current'] * 1000:.4f} mA")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(__import__("sys").argv[1:]))
