#!/usr/bin/env python3
"""Sample-size and minimum-detectable-effect calculator (stdlib only).

Normal-approximation formulas for comparing two proportions.

Usage:
  power.py two-proportions --p1 0.10 --p2 0.20 --alpha 0.05 --power 0.8
  power.py mde --p1 0.10 --n 200 --alpha 0.05 --power 0.8
  power.py t-test --d 0.5 --alpha 0.05 --power 0.8     # Cohen's d, two-sided
"""
from __future__ import annotations

import argparse
import math
from statistics import NormalDist


def z(alpha: float, power: float) -> tuple[float, float]:
    return NormalDist().inv_cdf(1 - alpha / 2), NormalDist().inv_cdf(power)


def n_two_proportions(p1: float, p2: float, alpha: float, power: float) -> int:
    if not (0 < p1 < 1 and 0 < p2 < 1):
        raise ValueError("proportions must be between 0 and 1")
    if p1 == p2:
        raise ValueError("proportions must differ")
    za, zb = z(alpha, power)
    variance = p1 * (1 - p1) + p2 * (1 - p2)
    return math.ceil(((za + zb) ** 2) * variance / ((p2 - p1) ** 2))


def mde_two_proportions(p1: float, n: int, alpha: float, power: float,
                        max_delta: float = 0.5) -> float:
    """Smallest absolute difference detectable with n per group (bisection)."""
    za, zb = z(alpha, power)
    if n <= 0:
        raise ValueError("n must be positive")

    def required(delta: float) -> int:
        p2 = min(max(p1 + delta, 0.0001), 0.9999)
        variance = p1 * (1 - p1) + p2 * (1 - p2)
        return math.ceil(((za + zb) ** 2) * variance / ((p2 - p1) ** 2))

    lo, hi = 1e-6, max_delta
    if required(hi) > n:
        return float("nan")
    for _ in range(80):
        mid = (lo + hi) / 2
        if required(mid) > n:
            lo = mid
        else:
            hi = mid
    return hi


def n_t_test(d: float, alpha: float, power: float, ratio: float = 1.0) -> int:
    if d == 0:
        raise ValueError("effect size must be non-zero")
    za, zb = z(alpha, power)
    return math.ceil(((za + zb) ** 2) * (1 + 1 / ratio) / (d ** 2))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("two-proportions")
    p.add_argument("--p1", type=float, required=True)
    p.add_argument("--p2", type=float, required=True)
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)

    p = sub.add_parser("mde")
    p.add_argument("--p1", type=float, required=True)
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)

    p = sub.add_parser("t-test")
    p.add_argument("--d", type=float, required=True)
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)

    args = parser.parse_args(argv)
    if args.cmd == "two-proportions":
        n = n_two_proportions(args.p1, args.p2, args.alpha, args.power)
        print(f"n per group: {n} (total {2 * n}) for {args.p1:.3f} vs {args.p2:.3f}")
        print(f"assumptions: two-sided alpha={args.alpha}, power={args.power}, normal approximation")
    elif args.cmd == "mde":
        d = mde_two_proportions(args.p1, args.n, args.alpha, args.power)
        if math.isnan(d):
            print(f"n={args.n} is too small for any effect within the search range")
            return 1
        print(f"minimum detectable difference: {d:.4f} absolute ({100 * d:.2f} points)")
        print(f"meaning: with n={args.n} per group you can only detect {args.p1:.3f} -> {args.p1 + d:.3f}")
    else:
        n = n_t_test(args.d, args.alpha, args.power)
        print(f"n per group: {n} for Cohen's d={args.d}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(__import__("sys").argv[1:]))
