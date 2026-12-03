#!/usr/bin/env python3
"""Binary phase-diagram helpers: lever rule and eutectic classification.

Usage:
  lever.py lever --alloy 30 --alpha 10 --beta 60
  lever.py eutectic --alloy 30 --eutectic 40
  lever.py lever --alloy 30 --alpha 10 --beta 60 --json

Compositions are in the same units (wt% or at%) and must lie between the two
phase boundaries for the lever rule to apply.
"""

from __future__ import annotations

import argparse
import json
import sys


class PhaseError(ValueError):
    pass


def lever_rule(alloy: float, alpha: float, beta: float) -> dict:
    if alpha == beta:
        raise PhaseError("phase compositions must differ")
    low, high = sorted((alpha, beta))
    if not low <= alloy <= high:
        raise PhaseError(
            f"alloy composition {alloy:g} is outside the two-phase region "
            f"[{low:g}, {high:g}]")
    fraction_alpha = (high - alloy) / (high - low)
    fraction_beta = 1 - fraction_alpha
    return {
        "alloy": alloy,
        "alpha_composition": alpha,
        "beta_composition": beta,
        "fraction_alpha": fraction_alpha,
        "fraction_beta": fraction_beta,
        "percent_alpha": round(100 * fraction_alpha, 2),
        "percent_beta": round(100 * fraction_beta, 2),
    }


def classify(alloy: float, eutectic: float) -> dict:
    if eutectic <= 0 or alloy <= 0:
        raise PhaseError("compositions must be positive")
    if alloy == eutectic:
        kind = "eutectic"
    elif alloy < eutectic:
        kind = "hypoeutectic"
    else:
        kind = "hypereutectic"
    return {"alloy": alloy, "eutectic": eutectic, "classification": kind}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("lever")
    p.add_argument("--alloy", type=float, required=True)
    p.add_argument("--alpha", type=float, required=True)
    p.add_argument("--beta", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("eutectic")
    p.add_argument("--alloy", type=float, required=True)
    p.add_argument("--eutectic", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "lever":
            result = lever_rule(args.alloy, args.alpha, args.beta)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"alpha ({result['alpha_composition']:g})  "
                  f"{result['percent_alpha']}%")
            print(f"beta  ({result['beta_composition']:g})  "
                  f"{result['percent_beta']}%")
            return 0
        result = classify(args.alloy, args.eutectic)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"{result['alloy']:g} vs eutectic {result['eutectic']:g}: "
              f"{result['classification']}")
        return 0
    except PhaseError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
