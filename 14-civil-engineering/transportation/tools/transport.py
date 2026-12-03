#!/usr/bin/env python3
"""Transportation: stopping sight distance.

Usage:
  transport.py ssd --speed 100 --friction 0.35 --grade 0

SSD = v t + v² / (2 g (f + G)), with v in m/s, t the perception-reaction time
(default 2.5 s), f the friction coefficient, G the grade (rise/run, signed).
"""

from __future__ import annotations

import argparse
import json
import sys

G0 = 9.80665


class TransportError(ValueError):
    pass


def ssd(speed_kmh: float, friction: float, grade: float = 0.0,
        reaction: float = 2.5) -> dict:
    if speed_kmh <= 0 or friction <= 0 or reaction <= 0:
        raise TransportError("speed, friction and reaction time must be positive")
    if not -0.1 <= grade <= 0.1:
        raise TransportError("grade must be within ±10%")
    if friction + grade <= 0:
        raise TransportError("friction plus grade must be positive")
    v = speed_kmh / 3.6
    brake = v * v / (2 * G0 * (friction + grade))
    return {"ssd": v * reaction + brake, "braking": brake,
            "reaction_distance": v * reaction, "speed_kmh": speed_kmh}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ssd")
    p.add_argument("--speed", type=float, required=True)
    p.add_argument("--friction", type=float, required=True)
    p.add_argument("--grade", type=float, default=0.0)
    p.add_argument("--reaction", type=float, default=2.5)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = ssd(args.speed, args.friction, args.grade, args.reaction)
    except TransportError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"SSD {result['ssd']:.1f} m  "
          f"(reaction {result['reaction_distance']:.1f} + "
          f"braking {result['braking']:.1f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
