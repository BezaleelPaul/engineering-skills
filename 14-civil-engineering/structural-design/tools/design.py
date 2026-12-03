#!/usr/bin/env python3
"""Structural design: load combination and singly reinforced concrete section.

Usage:
  design.py combo --dead 10 --live 5
  design.py rc --moment 150 --b 300 --d 500 --fck 30 --fy 500

ULS combination 1.4D + 1.6L. RC section: K = M/(fck b d²); if K > 0.167 the
section needs compression steel. Lever arm z ≈ 0.95d; As = M/(0.87 fy z).
"""

from __future__ import annotations

import argparse
import json
import sys


class DesignError(ValueError):
    pass


def combo(dead: float, live: float) -> dict:
    if dead < 0 or live < 0:
        raise DesignError("loads must be non-negative")
    return {"uls": 1.4 * dead + 1.6 * live,
            "sls": dead + live, "dead": dead, "live": live}


def rc(moment: float, b: float, d: float, fck: float, fy: float) -> dict:
    if moment <= 0 or b <= 0 or d <= 0 or fck <= 0 or fy <= 0:
        raise DesignError("moment, dimensions and strengths must be positive")
    k = moment * 1e6 / (fck * b * d * d)
    z = 0.95 * d
    area = moment * 1e6 / (0.87 * fy * z)
    return {"k": k, "z": z, "as": area,
            "needs_compression_steel": k > 0.167,
            "moment": moment, "b": b, "d": d}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("combo")
    p.add_argument("--dead", type=float, required=True)
    p.add_argument("--live", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("rc")
    p.add_argument("--moment", type=float, required=True)
    p.add_argument("--b", type=float, required=True)
    p.add_argument("--d", type=float, required=True)
    p.add_argument("--fck", type=float, required=True)
    p.add_argument("--fy", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "combo":
            result = combo(args.dead, args.live)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"ULS {result['uls']:.1f}  SLS {result['sls']:.1f}")
            return 0
        result = rc(args.moment, args.b, args.d, args.fck, args.fy)
    except DesignError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"K {result['k']:.4f}  z {result['z']:.0f} mm  As {result['as']:.0f} mm2"
          + ("  needs compression steel" if result["needs_compression_steel"] else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
