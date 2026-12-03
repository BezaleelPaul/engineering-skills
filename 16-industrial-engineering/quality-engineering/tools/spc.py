#!/usr/bin/env python3
"""SPC control limits and process capability.

Usage:
  spc.py limits --mean 10 --sigma 0.2 --n 5
  spc.py capability --mean 10 --sigma 0.15 --usl 10.5 --lsl 9.5
  spc.py capability --mean 10 --sigma 0.15 --usl 10.5 --lsl 9.5 --json

Control limits are the natural process limits (mean +/- 3 sigma) and the
X-bar limits (mean +/- 3 sigma/sqrt(n)). Capability reports Cp and Cpk.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class SpcError(ValueError):
    pass


def limits(mean: float, sigma: float, n: int) -> dict:
    if sigma <= 0:
        raise SpcError("sigma must be positive")
    if n < 1:
        raise SpcError("subgroup size must be at least 1")
    three_sigma = 3 * sigma
    xbar = 3 * sigma / math.sqrt(n)
    return {
        "mean": mean,
        "sigma": sigma,
        "n": n,
        "individual": [mean - three_sigma, mean + three_sigma],
        "xbar": [mean - xbar, mean + xbar],
        "sigma_level": 3,
    }


def capability(mean: float, sigma: float, usl: float, lsl: float) -> dict:
    if sigma <= 0:
        raise SpcError("sigma must be positive")
    if usl <= lsl:
        raise SpcError("USL must be greater than LSL")
    if not lsl <= mean <= usl:
        raise SpcError("mean lies outside the specification limits")
    cp = (usl - lsl) / (6 * sigma)
    cpu = (usl - mean) / (3 * sigma)
    cpl = (mean - lsl) / (3 * sigma)
    cpk = min(cpu, cpl)
    verdict = ("capable" if cpk >= 1.33 else
               "marginal" if cpk >= 1.0 else "not capable")
    return {"mean": mean, "sigma": sigma, "usl": usl, "lsl": lsl,
            "cp": cp, "cpk": cpk, "cpu": cpu, "cpl": cpl,
            "verdict": verdict}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("limits")
    p.add_argument("--mean", type=float, required=True)
    p.add_argument("--sigma", type=float, required=True)
    p.add_argument("--n", type=int, default=1)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("capability")
    p.add_argument("--mean", type=float, required=True)
    p.add_argument("--sigma", type=float, required=True)
    p.add_argument("--usl", type=float, required=True)
    p.add_argument("--lsl", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "limits":
            result = limits(args.mean, args.sigma, args.n)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"individual   {result['individual'][0]:.4f} .. "
                  f"{result['individual'][1]:.4f}")
            print(f"x-bar (n={result['n']}) {result['xbar'][0]:.4f} .. "
                  f"{result['xbar'][1]:.4f}")
            return 0
        result = capability(args.mean, args.sigma, args.usl, args.lsl)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"Cp   {result['cp']:.3f}")
        print(f"Cpk  {result['cpk']:.3f}  ({result['verdict']})")
        print(f"CPU  {result['cpu']:.3f}  CPL {result['cpl']:.3f}")
        return 0 if result["cpk"] >= 1.33 else 1
    except SpcError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
