#!/usr/bin/env python3
"""First-order PCB trace impedance estimates and width solving.

Formulas are the IPC-2141 / Hammerstad-Jensen approximations: accurate enough
for stackup planning and sanity checks, not a substitute for a field solver or
TDR measurement.

Usage:
  impedance.py microstrip --w 0.30 --h 1.6 --t 0.035 --er 4.3
  impedance.py stripline  --w 0.30 --h 0.8 --t 0.035 --er 4.3
  impedance.py width --kind microstrip --target 50 --h 1.6 --t 0.035 --er 4.3
All dimensions in millimetres.
"""
from __future__ import annotations

import argparse
import math


def microstrip_z0(w: float, h: float, t: float, er: float) -> float:
    if min(w, h, er) <= 0 or t < 0:
        raise ValueError("w, h, er must be positive; t non-negative")
    return (87.0 / math.sqrt(er + 1.41)) * math.log(5.98 * h / (0.8 * w + t))


def stripline_z0(w: float, h: float, t: float, er: float) -> float:
    """h is the dielectric thickness from trace to each plane (total 2h)."""
    if min(w, h, er) <= 0 or t < 0:
        raise ValueError("w, h, er must be positive; t non-negative")
    return (60.0 / math.sqrt(er)) * math.log(4.0 * h / (0.67 * math.pi * (0.8 * w + t)))


def width_for(target: float, h: float, t: float, er: float, kind: str) -> float:
    if target <= 0:
        raise ValueError("target impedance must be positive")
    fn = microstrip_z0 if kind == "microstrip" else stripline_z0
    lo, hi = 1e-4, 50 * h
    if fn(hi, h, t, er) > target:
        raise ValueError("target impedance unreachable for this stackup")
    for _ in range(100):
        mid = (lo + hi) / 2
        if fn(mid, h, t, er) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("microstrip", "stripline"):
        p = sub.add_parser(name)
        p.add_argument("--w", type=float, required=True)
        p.add_argument("--h", type=float, required=True)
        p.add_argument("--t", type=float, default=0.035)
        p.add_argument("--er", type=float, required=True)

    p = sub.add_parser("width")
    p.add_argument("--kind", choices=["microstrip", "stripline"], required=True)
    p.add_argument("--target", type=float, default=50.0)
    p.add_argument("--h", type=float, required=True)
    p.add_argument("--t", type=float, default=0.035)
    p.add_argument("--er", type=float, required=True)
    args = parser.parse_args(argv)

    if args.cmd == "width":
        w = width_for(args.target, args.h, args.t, args.er, args.kind)
        fn = microstrip_z0 if args.kind == "microstrip" else stripline_z0
        print(f"{args.kind}: width {w:.3f} mm for {args.target:.0f} ohm "
              f"(check: {fn(w, args.h, args.t, args.er):.1f} ohm)")
        return 0

    z0 = microstrip_z0(args.w, args.h, args.t, args.er) if args.cmd == "microstrip" \
        else stripline_z0(args.w, args.h, args.t, args.er)
    eff_er = args.er if args.cmd == "stripline" else (args.er + 1) / 2 + (args.er - 1) / 2 / math.sqrt(1 + 12 * args.h / args.w)
    delay_ps_mm = 3.335 * math.sqrt(eff_er)
    print(f"Z0            {z0:.2f} ohm")
    print(f"eps_eff       {eff_er:.3f}")
    print(f"prop delay    {delay_ps_mm:.2f} ps/mm")
    print("note: first-order estimate; verify with the fabricator stackup or TDR")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(__import__("sys").argv[1:]))
