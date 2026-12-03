#!/usr/bin/env python3
"""Estimate empirical growth of an algorithm from (n, time) samples.

Usage:
  bench_scale.py --demo
  bench_scale.py --csv samples.csv        # columns: n,seconds
  echo "100,0.001\n200,0.004" | bench_scale.py --stdin

The estimate is the slope of log(time) against log(n), fitted by ordinary least
squares. A slope near 1 means linear, 2 quadratic, 3 cubic. Use it to check a
complexity claim instead of trusting one timing at one size.
"""
from __future__ import annotations

import argparse
import math
import sys
import time
from pathlib import Path


def fit_exponent(samples: list[tuple[float, float]]) -> tuple[float, float]:
    """Return (slope, r_squared) for log t vs log n. Needs >= 2 points."""
    points = [(math.log(n), math.log(t)) for n, t in samples if n > 0 and t > 0]
    if len(points) < 2:
        raise ValueError("need at least two positive (n, time) samples")
    mx = sum(x for x, _ in points) / len(points)
    my = sum(y for _, y in points) / len(points)
    sxx = sum((x - mx) ** 2 for x, _ in points)
    if sxx == 0:
        raise ValueError("all sample sizes are identical")
    sxy = sum((x - mx) * (y - my) for x, y in points)
    slope = sxy / sxx
    syy = sum((y - my) ** 2 for _, y in points)
    r2 = 1.0 if syy == 0 else (sxy * sxy) / (sxx * syy)
    return slope, r2


def verdict(slope: float) -> str:
    table = [(0.35, "constant"), (1.15, "linear"),
             (1.45, "linear or linearithmic"), (1.80, "linearithmic"),
             (2.35, "quadratic"), (3.35, "cubic")]
    for limit, name in table:
        if slope <= limit:
            return name
    return "super-cubic / exponential-like"


def demo() -> None:
    def linear_scan(xs, target):
        for i, x in enumerate(xs):
            if x == target:
                return i
        return -1

    def quadratic_pairs(xs):
        count = 0
        for a in xs:
            for b in xs:
                if a < b:
                    count += 1
        return count

    for label, fn in (("linear_scan", linear_scan), ("quadratic_pairs", quadratic_pairs)):
        samples = []
        for n in (2000, 4000, 8000, 16000):
            xs = list(range(n))
            start = time.perf_counter()
            fn(xs, n - 1) if label == "linear_scan" else fn(xs)
            samples.append((n, time.perf_counter() - start))
        slope, r2 = fit_exponent(samples)
        print(f"{label:16} slope={slope:5.2f}  r2={r2:.3f}  -> {verdict(slope)}")


def read_samples(args) -> list[tuple[float, float]]:
    if args.csv:
        rows = Path(args.csv).read_text(encoding="utf-8").strip().splitlines()
    elif args.stdin:
        rows = sys.stdin.read().strip().splitlines()
    else:
        raise SystemExit("provide --demo, --csv FILE or --stdin")
    out = []
    for row in rows:
        if not row.strip() or row.lower().startswith("n,"):
            continue
        n, t = row.split(",")[:2]
        out.append((float(n), float(t)))
    return out


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--csv")
    parser.add_argument("--stdin", action="store_true")
    args = parser.parse_args(argv)
    if args.demo:
        demo()
        return 0
    samples = read_samples(args)
    slope, r2 = fit_exponent(samples)
    print(f"samples: {len(samples)}  slope: {slope:.3f}  r2: {r2:.4f}")
    print(f"empirical class: {verdict(slope)}")
    if r2 < 0.95:
        print("warning: poor log-log fit; the workload may change regime across sizes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
