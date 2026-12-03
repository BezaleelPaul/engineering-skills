#!/usr/bin/env python3
"""NIOSH lifting equation: recommended weight limit and lifting index.

Usage:
  ergonomics.py lift --load 20 --h 25 --v 75 --d 25 --a 0
  ergonomics.py lift --load 15 --h 40 --v 90 --d 40 --a 30 --fm 0.85 --cm 0.95

RWL = 23 × HM × VM × DM × AM × FM × CM, with
  HM = 25/H (H in [25, 63] cm)
  VM = 1 − 0.003|V − 75|
  DM = 0.82 + 4.5/D (1.0 when D < 25)
  AM = 1 − 0.0032A
FM and CM come from the standard's tables; pass the values in. LI = load / RWL;
LI > 1 means the lift exceeds the recommended limit.
"""

from __future__ import annotations

import argparse
import json
import sys


class ErgonomicsError(ValueError):
    pass


def lift(load: float, h: float, v: float, d: float, a: float,
         fm: float = 1.0, cm: float = 1.0) -> dict:
    if load <= 0:
        raise ErgonomicsError("load must be positive")
    if not 25 <= h <= 63:
        raise ErgonomicsError("horizontal distance H must be in [25, 63] cm")
    if not 0 <= v <= 175:
        raise ErgonomicsError("vertical location V must be in [0, 175] cm")
    if not 25 <= d <= 175:
        raise ErgonomicsError("travel distance D must be in [25, 175] cm")
    if not 0 <= a <= 135:
        raise ErgonomicsError("asymmetry angle A must be in [0, 135] degrees")
    if not 0 < fm <= 1 or not 0 < cm <= 1:
        raise ErgonomicsError("FM and CM must be in (0, 1]")

    hm = 25 / h
    vm = 1 - 0.003 * abs(v - 75)
    dm = 1.0 if d < 25 else 0.82 + 4.5 / d
    am = 1 - 0.0032 * a
    rwl = 23 * hm * vm * dm * am * fm * cm
    return {"rwl": rwl, "li": load / rwl,
            "hm": hm, "vm": vm, "dm": dm, "am": am,
            "fm": fm, "cm": cm, "load": load}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lift")
    p.add_argument("--load", type=float, required=True)
    p.add_argument("--h", type=float, required=True)
    p.add_argument("--v", type=float, required=True)
    p.add_argument("--d", type=float, required=True)
    p.add_argument("--a", type=float, required=True)
    p.add_argument("--fm", type=float, default=1.0)
    p.add_argument("--cm", type=float, default=1.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = lift(args.load, args.h, args.v, args.d, args.a, args.fm, args.cm)
    except ErgonomicsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["li"] <= 1 else 1
    print(f"RWL {result['rwl']:.2f} kg  LI {result['li']:.3f}  "
          f"{'within limit' if result['li'] <= 1 else 'EXCEEDS LIMIT'}")
    return 0 if result["li"] <= 1 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
