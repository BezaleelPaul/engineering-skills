#!/usr/bin/env python3
"""Surveying: traverse coordinates, closure and precision.

Usage:
  survey.py traverse --legs "100:45,150:135"

Each leg is distance:bearing, with bearing in degrees clockwise from north.
ΔE = d sin θ, ΔN = d cos θ. For a closed traverse the sums should be zero; the
closure error and precision ratio are reported.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class SurveyError(ValueError):
    pass


def parse_legs(text: str) -> list[tuple[float, float]]:
    legs = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            distance, bearing = chunk.split(":")
            legs.append((float(distance), float(bearing)))
        except ValueError as exc:
            raise SurveyError(f"invalid leg {chunk!r}, expected distance:bearing") from exc
    if not legs:
        raise SurveyError("no legs provided")
    if any(d < 0 for d, _ in legs):
        raise SurveyError("distance must be non-negative")
    return legs


def traverse(legs: list[tuple[float, float]]) -> dict:
    east = 0.0
    north = 0.0
    total = 0.0
    for distance, bearing in legs:
        angle = math.radians(bearing)
        east += distance * math.sin(angle)
        north += distance * math.cos(angle)
        total += distance
    error = math.hypot(east, north)
    precision = total / error if error > 0 else float("inf")
    return {"east": east, "north": north, "closure": error,
            "perimeter": total, "precision": precision}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("traverse")
    p.add_argument("--legs", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = traverse(parse_legs(args.legs))
    except SurveyError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"dE {result['east']:.3f}  dN {result['north']:.3f}  "
          f"closure {result['closure']:.3f}")
    if result["precision"] != float("inf"):
        print(f"precision 1:{result['precision']:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
