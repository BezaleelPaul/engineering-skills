#!/usr/bin/env python3
"""Geotechnical: Terzaghi bearing capacity for a strip footing.

Usage:
  geo.py bearing --c 10 --phi 30 --gamma 18 --b 1.5 --df 1.0

Nq = e^(π tanφ) tan²(45+φ/2); Nc = (Nq−1)cotφ; Nγ ≈ 2(Nq+1)tanφ.
qu = c Nc + γ Df Nq + 0.5 γ B Nγ; allowable = qu / factor (default 3).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class GeoError(ValueError):
    pass


def bearing(c: float, phi_deg: float, gamma: float, b: float, df: float,
            factor: float = 3.0) -> dict:
    if c < 0 or gamma <= 0 or b <= 0 or df < 0:
        raise GeoError("cohesion non-negative; unit weight and width positive")
    if not 0 <= phi_deg < 50:
        raise GeoError("friction angle must be in [0, 50) degrees")
    if factor <= 1:
        raise GeoError("factor of safety must exceed 1")
    phi = math.radians(phi_deg)
    nq = math.exp(math.pi * math.tan(phi)) * math.tan(math.pi / 4 + phi / 2) ** 2
    nc = (nq - 1) / math.tan(phi) if phi > 0 else 5.7
    ng = 2 * (nq + 1) * math.tan(phi)
    qu = c * nc + gamma * df * nq + 0.5 * gamma * b * ng
    return {"qu": qu, "qa": qu / factor, "nc": nc, "nq": nq, "ng": ng,
            "factor": factor}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("bearing")
    p.add_argument("--c", type=float, required=True)
    p.add_argument("--phi", type=float, required=True)
    p.add_argument("--gamma", type=float, required=True)
    p.add_argument("--b", type=float, required=True)
    p.add_argument("--df", type=float, required=True)
    p.add_argument("--factor", type=float, default=3.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = bearing(args.c, args.phi, args.gamma, args.b, args.df,
                         args.factor)
    except GeoError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"qu {result['qu']:.0f} kPa  qa {result['qa']:.0f} kPa  "
          f"(Nc {result['nc']:.1f}, Nq {result['nq']:.1f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
