#!/usr/bin/env python3
"""Two-link planar arm: forward and inverse kinematics.

Usage:
  arm.py fk --l1 1 --l2 1 --t1 30 --t2 60
  arm.py ik --l1 1 --l2 1 --x 1.2 --y 0.5

Angles in degrees, lengths in metres. IK returns elbow-down and elbow-up
solutions when the point is reachable.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class KinematicsError(ValueError):
    pass


def fk(l1: float, l2: float, t1_deg: float, t2_deg: float) -> dict:
    if l1 <= 0 or l2 <= 0:
        raise KinematicsError("link lengths must be positive")
    t1, t2 = math.radians(t1_deg), math.radians(t2_deg)
    x = l1 * math.cos(t1) + l2 * math.cos(t1 + t2)
    y = l1 * math.sin(t1) + l2 * math.sin(t1 + t2)
    return {"x": x, "y": y, "t1": t1_deg, "t2": t2_deg}


def ik(l1: float, l2: float, x: float, y: float) -> dict:
    if l1 <= 0 or l2 <= 0:
        raise KinematicsError("link lengths must be positive")
    r2 = x * x + y * y
    cos2 = (r2 - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    if cos2 > 1.0000001 or cos2 < -1.0000001:
        raise KinematicsError(f"point ({x:g}, {y:g}) is outside the workspace")
    cos2 = max(-1.0, min(1.0, cos2))
    t2_a = math.acos(cos2)
    solutions = []
    for t2 in (t2_a, -t2_a):
        t1 = math.atan2(y, x) - math.atan2(l2 * math.sin(t2),
                                           l1 + l2 * math.cos(t2))
        solutions.append({"t1": math.degrees(t1) % 360,
                          "t2": math.degrees(t2) % 360})
    return {"x": x, "y": y, "solutions": solutions,
            "reach": math.sqrt(r2),
            "max_reach": l1 + l2,
            "min_reach": abs(l1 - l2)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("fk")
    p.add_argument("--l1", type=float, required=True)
    p.add_argument("--l2", type=float, required=True)
    p.add_argument("--t1", type=float, required=True)
    p.add_argument("--t2", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("ik")
    p.add_argument("--l1", type=float, required=True)
    p.add_argument("--l2", type=float, required=True)
    p.add_argument("--x", type=float, required=True)
    p.add_argument("--y", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "fk":
            result = fk(args.l1, args.l2, args.t1, args.t2)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"x = {result['x']:.6f}  y = {result['y']:.6f}")
            return 0
        result = ik(args.l1, args.l2, args.x, args.y)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"reach {result['reach']:.4f} of {result['max_reach']:.4f}")
        for i, sol in enumerate(result["solutions"], 1):
            print(f"  solution {i}: t1={sol['t1']:.2f}  t2={sol['t2']:.2f}")
        return 0
    except KinematicsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
