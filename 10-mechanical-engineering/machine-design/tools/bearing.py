#!/usr/bin/env python3
"""Rolling-bearing life: L10 rating life and required dynamic load rating.

Usage:
  bearing.py life --c 30000 --p 5000 --speed 1500
  bearing.py life --c 30000 --p 5000 --speed 1500 --exponent 3.3333
  bearing.py required --life 20000 --p 5000 --speed 1500

Basic rating life: L10 = (C/P)^p million revolutions, reported also in hours at
the given speed. Exponents: 3 for ball bearings, 10/3 for roller bearings.
"""

from __future__ import annotations

import argparse
import json
import sys


class BearingError(ValueError):
    pass


def life(c: float, p: float, speed: float, exponent: float = 3.0) -> dict:
    if c <= 0 or p <= 0:
        raise BearingError("dynamic load rating and equivalent load must be positive")
    if speed <= 0:
        raise BearingError("speed must be positive")
    if exponent <= 0:
        raise BearingError("exponent must be positive")
    ratio = c / p
    million_revs = ratio ** exponent
    hours = million_revs * 1e6 / (60 * speed)
    return {"c": c, "p": p, "speed": speed, "exponent": exponent,
            "ratio": ratio, "million_revs": million_revs, "hours": hours}


def required(life_hours: float, p: float, speed: float,
             exponent: float = 3.0) -> dict:
    if life_hours <= 0 or p <= 0 or speed <= 0:
        raise BearingError("life, load and speed must be positive")
    if exponent <= 0:
        raise BearingError("exponent must be positive")
    million_revs = life_hours * 60 * speed / 1e6
    c = p * million_revs ** (1 / exponent)
    return {"required_c": c, "million_revs": million_revs, "p": p,
            "speed": speed, "life_hours": life_hours, "exponent": exponent}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("life")
    p.add_argument("--c", type=float, required=True)
    p.add_argument("--p", type=float, required=True)
    p.add_argument("--speed", type=float, required=True)
    p.add_argument("--exponent", type=float, default=3.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("required")
    p.add_argument("--life", type=float, required=True)
    p.add_argument("--p", type=float, required=True)
    p.add_argument("--speed", type=float, required=True)
    p.add_argument("--exponent", type=float, default=3.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "life":
            result = life(args.c, args.p, args.speed, args.exponent)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"C/P        {result['ratio']:.3f}")
            print(f"L10        {result['million_revs']:.1f} million revolutions")
            print(f"L10h       {result['hours']:.0f} hours")
            return 0
        result = required(args.life, args.p, args.speed, args.exponent)
    except BearingError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"required C {result['required_c']:.0f} N for {result['life_hours']:.0f} h")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
