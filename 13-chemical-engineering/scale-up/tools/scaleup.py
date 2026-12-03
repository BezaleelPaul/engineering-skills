#!/usr/bin/env python3
"""Scale-up of agitated vessels: impeller speed and power under a rule.

Usage:
  scaleup.py impeller --d1 0.1 --d2 1 --n1 10 --mode power
  scaleup.py impeller --d1 0.1 --d2 1 --n1 10 --mode tip

Rules:
  constant tip speed:      n2 = n1 (D1/D2)
  constant power/volume:   n2 = n1 (D1/D2)^(2/3)
  constant Reynolds:       n2 = n1 (D1/D2)^2
Power scales as P ∝ n³ D⁵, so P2/P1 = (n2/n1)³ (D2/D1)⁵.
"""

from __future__ import annotations

import argparse
import json
import sys


class ScaleupError(ValueError):
    pass


def impeller(d1: float, d2: float, n1: float, mode: str = "power") -> dict:
    if d1 <= 0 or d2 <= 0 or n1 <= 0:
        raise ScaleupError("diameters and speed must be positive")
    if mode not in {"tip", "power", "reynolds"}:
        raise ScaleupError("mode must be tip, power or reynolds")
    ratio = d2 / d1
    if mode == "tip":
        n2 = n1 / ratio
    elif mode == "power":
        n2 = n1 * ratio ** (-2 / 3)
    else:
        n2 = n1 / ratio ** 2
    power_ratio = (n2 / n1) ** 3 * ratio ** 5
    return {"n2": n2, "speed_ratio": n2 / n1, "power_ratio": power_ratio,
            "diameter_ratio": ratio, "mode": mode}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("impeller")
    p.add_argument("--d1", type=float, required=True)
    p.add_argument("--d2", type=float, required=True)
    p.add_argument("--n1", type=float, required=True)
    p.add_argument("--mode", default="power")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = impeller(args.d1, args.d2, args.n1, args.mode)
    except ScaleupError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"n2 {result['n2']:.4g}  speed ratio {result['speed_ratio']:.4g}  "
          f"power ratio {result['power_ratio']:.4g}  ({result['mode']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
