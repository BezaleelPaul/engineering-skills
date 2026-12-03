#!/usr/bin/env python3
"""Guidance: proportional navigation acceleration and lead angle.

Usage:
  gnc.py pn --n 4 --closing 500 --los-rate 0.01
  gnc.py lead --v-target 200 --v-missile 600

Proportional navigation: a = N × Vc × λ̇. Lead angle: sin θ = Vt/Vm (pure
collision triangle for a non-manoeuvring target).
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class GncError(ValueError):
    pass


def pn(n: float, closing: float, los_rate: float) -> dict:
    if n <= 0 or closing <= 0:
        raise GncError("navigation constant and closing velocity must be positive")
    return {"acceleration": n * closing * los_rate,
            "n": n, "closing": closing, "los_rate": los_rate}


def lead(v_target: float, v_missile: float) -> dict:
    if v_target <= 0 or v_missile <= 0:
        raise GncError("velocities must be positive")
    if v_target >= v_missile:
        raise GncError("missile must be faster than the target to lead")
    return {"lead_angle_deg": math.degrees(math.asin(v_target / v_missile)),
            "ratio": v_target / v_missile}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("pn")
    p.add_argument("--n", type=float, required=True)
    p.add_argument("--closing", type=float, required=True)
    p.add_argument("--los-rate", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("lead")
    p.add_argument("--v-target", type=float, required=True)
    p.add_argument("--v-missile", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "pn":
            result = pn(args.n, args.closing, args.los_rate)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"acceleration {result['acceleration']:.2f} m/s2")
            return 0
        result = lead(args.v_target, args.v_missile)
    except GncError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"lead angle {result['lead_angle_deg']:.2f} deg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
