#!/usr/bin/env python3
"""Quorum arithmetic: overlap, consistency and failure tolerance.

Usage:
  quorum.py check --replicas 3 --read 2 --write 2
  quorum.py check --replicas 5 --read 2 --write 2
  quorum.py check --replicas 3 --read 1 --write 1 --json

Strong consistency needs R + W > N so every read set intersects every write set.
The overlap margin is R + W − N. With f node failures, reads need R <= N − f and
writes need W <= N − f, so the tolerated failures are N − max(R, W).
"""

from __future__ import annotations

import argparse
import json
import sys


class QuorumError(ValueError):
    pass


def check(replicas: int, read: int, write: int) -> dict:
    if replicas < 1:
        raise QuorumError("replicas must be at least 1")
    if not 1 <= read <= replicas or not 1 <= write <= replicas:
        raise QuorumError("read and write quorums must be within 1..replicas")
    overlap = read + write - replicas
    tolerable = replicas - max(read, write)
    return {
        "replicas": replicas,
        "read": read,
        "write": write,
        "strong_consistency": overlap > 0,
        "overlap": overlap,
        "tolerated_failures": tolerable,
        "read_tolerated": replicas - read,
        "write_tolerated": replicas - write,
        "write_availability_percent": 100 * write / replicas,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("--replicas", type=int, required=True)
    p.add_argument("--read", type=int, required=True)
    p.add_argument("--write", type=int, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = check(args.replicas, args.read, args.write)
    except QuorumError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"R+W-N {result['overlap']:+d}  "
          f"strong {'yes' if result['strong_consistency'] else 'no'}")
    print(f"tolerated failures {result['tolerated_failures']}  "
          f"(read {result['read_tolerated']}, write {result['write_tolerated']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
