#!/usr/bin/env python3
"""SLAM trajectory evaluation: absolute and relative trajectory error.

Usage:
  trajectory.py ate --gt "0,0;1,0;2,0" --est "0,0;1,0;2.1,0"
  trajectory.py rpe --gt "0,0;1,0;2,0" --est "0,0;1,0;2.1,0"

Points are x,y separated by semicolons. ATE is the RMSE of position differences;
RPE compares consecutive relative motions.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class TrajectoryError(ValueError):
    pass


def parse_path(text: str) -> list[tuple[float, float]]:
    points = []
    for chunk in text.split(";"):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            x, y = chunk.split(",")
            points.append((float(x), float(y)))
        except ValueError as exc:
            raise TrajectoryError(f"invalid point {chunk!r}") from exc
    if not points:
        raise TrajectoryError("empty trajectory")
    return points


def ate(gt: list[tuple[float, float]], est: list[tuple[float, float]]) -> dict:
    if len(gt) != len(est):
        raise TrajectoryError("trajectories must have the same number of poses")
    squared = [(gx - ex) ** 2 + (gy - ey) ** 2
               for (gx, gy), (ex, ey) in zip(gt, est)]
    rmse = math.sqrt(sum(squared) / len(squared))
    return {"rmse": rmse, "max": math.sqrt(max(squared)), "poses": len(gt)}


def rpe(gt: list[tuple[float, float]], est: list[tuple[float, float]]) -> dict:
    if len(gt) != len(est):
        raise TrajectoryError("trajectories must have the same number of poses")
    if len(gt) < 2:
        raise TrajectoryError("need at least two poses")
    squared = []
    for i in range(1, len(gt)):
        dg = (gt[i][0] - gt[i - 1][0], gt[i][1] - gt[i - 1][1])
        de = (est[i][0] - est[i - 1][0], est[i][1] - est[i - 1][1])
        squared.append((dg[0] - de[0]) ** 2 + (dg[1] - de[1]) ** 2)
    rmse = math.sqrt(sum(squared) / len(squared))
    return {"rmse": rmse, "max": math.sqrt(max(squared)), "steps": len(squared)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("ate", "rpe"):
        p = sub.add_parser(name)
        p.add_argument("--gt", required=True)
        p.add_argument("--est", required=True)
        p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        gt, est = parse_path(args.gt), parse_path(args.est)
        result = ate(gt, est) if args.cmd == "ate" else rpe(gt, est)
    except TrajectoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"RMSE  {result['rmse']:.6f}")
    print(f"max   {result['max']:.6f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
