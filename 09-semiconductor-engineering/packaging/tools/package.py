#!/usr/bin/env python3
"""Packaging: solder-joint shear strain and Coffin-Manson fatigue life.

Usage:
  package.py solder --length 10 --dalpha 12e-6 --dt 100 --height 0.5
  package.py solder --length 10 --dalpha 12e-6 --dt 100 --height 0.5 --ef 0.3

Shear strain ≈ L × Δα × ΔT / h. Coffin-Manson: Nf = 0.5 (Δγ/εf)^(−1/c), with c
the fatigue ductility exponent (positive, typically 0.4–0.7). The result is a
first-order cycle count for a die-to-package joint under thermal cycling.
"""

from __future__ import annotations

import argparse
import json
import sys


class PackageError(ValueError):
    pass


def solder(length_mm: float, dalpha: float, dt: float, height_mm: float,
           ef: float = 0.3, c: float = 0.44) -> dict:
    if length_mm <= 0 or height_mm <= 0:
        raise PackageError("length and joint height must be positive")
    if dalpha <= 0 or dt <= 0:
        raise PackageError("CTE mismatch and temperature swing must be positive")
    if not 0 < ef <= 1 or not 0 < c < 1:
        raise PackageError("fatigue ductility in (0,1] and exponent in (0,1)")
    strain = length_mm * dalpha * dt / height_mm
    cycles = 0.5 * (strain / ef) ** (-1 / c)
    return {"shear_strain": strain, "cycles_to_failure": cycles,
            "length_mm": length_mm, "dalpha": dalpha, "dt": dt,
            "height_mm": height_mm}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("solder")
    p.add_argument("--length", type=float, required=True)
    p.add_argument("--dalpha", type=float, required=True)
    p.add_argument("--dt", type=float, required=True)
    p.add_argument("--height", type=float, required=True)
    p.add_argument("--ef", type=float, default=0.3)
    p.add_argument("--c", type=float, default=0.44)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = solder(args.length, args.dalpha, args.dt, args.height,
                        args.ef, args.c)
    except PackageError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"strain {result['shear_strain']:.5f}  "
          f"cycles {result['cycles_to_failure']:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
