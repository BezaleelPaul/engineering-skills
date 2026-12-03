#!/usr/bin/env python3
"""1D axial bar by finite elements: displacement, stress and reaction.

Usage:
  bar.py solve --length 1 --area 1e-4 --e 200e9 --force 1000 --elements 4
  bar.py solve --length 2 --area 5e-4 --e 70e9 --force 500 --elements 8 --json

A bar fixed at x=0 with a tensile force at x=L. For a uniform bar the exact
solution is u(x) = F x / (A E), so every mesh should reproduce the tip
displacement exactly; this makes the solver verifiable rather than merely
plausible.
"""

from __future__ import annotations

import argparse
import json
import sys


class FeaError(ValueError):
    pass


def solve_tridiagonal(lower: list[float], diag: list[float],
                      upper: list[float], rhs: list[float]) -> list[float]:
    n = len(diag)
    if not (len(lower) == len(upper) == n - 1 and len(rhs) == n):
        raise FeaError("lower/upper must be n-1 and rhs must be n")
    c = upper[:]
    d = rhs[:]
    b = diag[:]
    for i in range(1, n):
        factor = lower[i - 1] / b[i - 1]
        b[i] -= factor * c[i - 1]
        d[i] -= factor * d[i - 1]
    x = [0.0] * n
    x[-1] = d[-1] / b[-1]
    for i in range(n - 2, -1, -1):
        x[i] = (d[i] - c[i] * x[i + 1]) / b[i]
    return x


def solve(length: float, area: float, e: float, force: float,
          elements: int) -> dict:
    if length <= 0 or area <= 0 or e <= 0:
        raise FeaError("length, area and modulus must be positive")
    if elements < 1:
        raise FeaError("elements must be at least 1")
    h = length / elements
    k = e * area / h
    nodes = elements + 1

    # Assemble the free block (node 0 fixed): tridiagonal of size `elements`.
    diag = [2 * k] * elements
    diag[-1] = k
    lower = [-k] * (elements - 1)
    upper = [-k] * (elements - 1)
    rhs = [0.0] * elements
    rhs[-1] = force

    free = solve_tridiagonal(lower, diag, upper, rhs)
    displacement = [0.0] + free
    stress = [force / area] * elements
    reaction = -force
    exact = force * length / (area * e)
    return {
        "displacement": displacement,
        "tip_displacement": displacement[-1],
        "exact_tip": exact,
        "relative_error": abs(displacement[-1] - exact) / exact if exact else 0.0,
        "stress": stress,
        "reaction": reaction,
        "nodes": nodes,
        "elements": elements,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("solve")
    p.add_argument("--length", type=float, required=True)
    p.add_argument("--area", type=float, required=True)
    p.add_argument("--e", type=float, required=True)
    p.add_argument("--force", type=float, required=True)
    p.add_argument("--elements", type=int, default=4)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = solve(args.length, args.area, args.e, args.force,
                       args.elements)
    except FeaError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"tip displacement {result['tip_displacement']:.6e} m  "
          f"(exact {result['exact_tip']:.6e})")
    print(f"stress {result['stress'][0]:.1f} Pa  "
          f"reaction {result['reaction']:.1f} N")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
