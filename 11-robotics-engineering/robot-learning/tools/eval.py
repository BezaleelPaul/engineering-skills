#!/usr/bin/env python3
"""Policy evaluation: success rate with a Wilson interval, and policy comparison.

Usage:
  eval.py success --successes 42 --trials 50
  eval.py compare --a 42/50 --b 30/50
  eval.py success --successes 42 --trials 50 --json

A bare success rate hides sample size. The Wilson score interval is used because
it behaves well for rates near 0 or 1, which is exactly where robot policies live.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

Z = 1.959963984540054  # 95%


class EvalError(ValueError):
    pass


def success(k: int, n: int, z: float = Z) -> dict:
    if n <= 0:
        raise EvalError("trials must be positive")
    if not 0 <= k <= n:
        raise EvalError("successes must be between 0 and trials")
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return {"successes": k, "trials": n, "rate": p,
            "low": max(0.0, centre - half), "high": min(1.0, centre + half),
            "z": z}


def compare(a: int, na: int, b: int, nb: int, z: float = Z) -> dict:
    ra = success(a, na, z)
    rb = success(b, nb, z)
    diff = rb["rate"] - ra["rate"]
    se = math.sqrt(ra["rate"] * (1 - ra["rate"]) / na +
                   rb["rate"] * (1 - rb["rate"]) / nb)
    half = z * se
    return {
        "a": ra, "b": rb, "difference": diff,
        "diff_low": diff - half, "diff_high": diff + half,
        "separated": diff - half > 0 or diff + half < 0,
        "better": "b" if diff > 0 else "a" if diff < 0 else "equal",
    }


def parse_fraction(text: str) -> tuple[int, int]:
    try:
        k, n = text.split("/")
        return int(k), int(n)
    except ValueError as exc:
        raise EvalError(f"invalid fraction {text!r}, expected k/n") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("success")
    p.add_argument("--successes", type=int, required=True)
    p.add_argument("--trials", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("compare")
    p.add_argument("--a", required=True)
    p.add_argument("--b", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "success":
            result = success(args.successes, args.trials)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"success {result['rate']:.3f}  "
                  f"95% CI [{result['low']:.3f}, {result['high']:.3f}]  "
                  f"n={result['trials']}")
            return 0
        a, na = parse_fraction(args.a)
        b, nb = parse_fraction(args.b)
        result = compare(a, na, b, nb)
    except EvalError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"A {result['a']['rate']:.3f}  B {result['b']['rate']:.3f}  "
          f"difference {result['difference']:+.3f} "
          f"[{result['diff_low']:+.3f}, {result['diff_high']:+.3f}]")
    print("separated" if result["separated"] else "not separated at 95%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
