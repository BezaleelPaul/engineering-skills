#!/usr/bin/env python3
"""Ceramics: Weibull failure probability, required strength and thermal shock.

Usage:
  ceramic.py pf --stress 300 --sigma0 400 --m 10
  ceramic.py strength --reliability 0.99 --sigma0 400 --m 10
  ceramic.py thermal-shock --strength 300e6 --poisson 0.22 --e 300e9 --alpha 8e-6

Weibull: Pf = 1 - exp(-(sigma/sigma0)^m).
Required stress for reliability R: sigma = sigma0 * (-ln R)^(1/m).
Thermal shock parameter: R = sigma_f (1 - nu) / (E alpha), in kelvin.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class CeramicError(ValueError):
    pass


def failure_probability(stress: float, sigma0: float, m: float) -> dict:
    if stress < 0 or sigma0 <= 0 or m <= 0:
        raise CeramicError("stress non-negative; sigma0 and m positive")
    pf = 1 - math.exp(-((stress / sigma0) ** m))
    return {"pf": pf, "reliability": 1 - pf, "stress": stress,
            "sigma0": sigma0, "m": m}


def required_strength(reliability: float, sigma0: float, m: float) -> dict:
    if not 0 < reliability < 1:
        raise CeramicError("reliability must be in (0, 1)")
    if sigma0 <= 0 or m <= 0:
        raise CeramicError("sigma0 and m must be positive")
    stress = sigma0 * (-math.log(reliability)) ** (1 / m)
    return {"stress": stress, "reliability": reliability,
            "sigma0": sigma0, "m": m}


def thermal_shock(strength: float, poisson: float, e: float,
                  alpha: float) -> dict:
    if strength <= 0 or e <= 0 or alpha <= 0:
        raise CeramicError("strength, modulus and expansion must be positive")
    if not 0 <= poisson < 0.5:
        raise CeramicError("Poisson ratio must be in [0, 0.5)")
    r = strength * (1 - poisson) / (e * alpha)
    return {"r_kelvin": r, "strength": strength, "poisson": poisson,
            "e": e, "alpha": alpha}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("pf")
    p.add_argument("--stress", type=float, required=True)
    p.add_argument("--sigma0", type=float, required=True)
    p.add_argument("--m", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("strength")
    p.add_argument("--reliability", type=float, required=True)
    p.add_argument("--sigma0", type=float, required=True)
    p.add_argument("--m", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("thermal-shock")
    p.add_argument("--strength", type=float, required=True)
    p.add_argument("--poisson", type=float, required=True)
    p.add_argument("--e", type=float, required=True)
    p.add_argument("--alpha", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "pf":
            result = failure_probability(args.stress, args.sigma0, args.m)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Pf {result['pf']:.4f}  reliability {result['reliability']:.4f}")
            return 0
        if args.cmd == "strength":
            result = required_strength(args.reliability, args.sigma0, args.m)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"required stress {result['stress']:.1f} "
                  f"for R={result['reliability']:.3f}")
            return 0
        result = thermal_shock(args.strength, args.poisson, args.e, args.alpha)
    except CeramicError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"thermal shock parameter {result['r_kelvin']:.1f} K")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
