#!/usr/bin/env python3
"""Distillation: Fenske minimum stages and required relative volatility.

Usage:
  separations.py fenske --xd 0.95 --xb 0.05 --alpha 2.5
  separations.py alpha --stages 10 --xd 0.95 --xb 0.05

Fenske: Nmin = ln[(xD/(1−xD))((1−xB)/xB)] / ln α.
Required α for N stages: α = exp(ln(ratio)/N).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class SeparationError(ValueError):
    pass


def ratio(xd: float, xb: float) -> float:
    if not 0 < xb < xd < 1:
        raise SeparationError("need 0 < xb < xd < 1")
    return (xd / (1 - xd)) * ((1 - xb) / xb)


def fenske(xd: float, xb: float, alpha: float) -> dict:
    if alpha <= 1:
        raise SeparationError("relative volatility must exceed 1")
    r = ratio(xd, xb)
    stages = math.log(r) / math.log(alpha)
    return {"min_stages": stages, "ratio": r, "alpha": alpha,
            "xd": xd, "xb": xb}


def alpha_for(stages: float, xd: float, xb: float) -> dict:
    if stages <= 0:
        raise SeparationError("stages must be positive")
    r = ratio(xd, xb)
    alpha = math.exp(math.log(r) / stages)
    return {"required_alpha": alpha, "ratio": r, "stages": stages}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("fenske")
    p.add_argument("--xd", type=float, required=True)
    p.add_argument("--xb", type=float, required=True)
    p.add_argument("--alpha", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("alpha")
    p.add_argument("--stages", type=float, required=True)
    p.add_argument("--xd", type=float, required=True)
    p.add_argument("--xb", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "fenske":
            result = fenske(args.xd, args.xb, args.alpha)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"minimum stages {result['min_stages']:.2f}  "
                  f"(ratio {result['ratio']:.1f})")
            return 0
        result = alpha_for(args.stages, args.xd, args.xb)
    except SeparationError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"required alpha {result['required_alpha']:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
