#!/usr/bin/env python3
"""Memory hierarchy: AMAT for one level and for a two-level cache.

Usage:
  memory.py amat --hit 4 --miss-rate 0.05 --miss-penalty 100
  memory.py hierarchy --l1-hit 4 --l1-miss 0.05 --l2-hit 12 --l2-miss 0.2 --memory 200

AMAT = hit time + miss rate × miss penalty.
Two levels: L1 hit + L1 miss × (L2 hit + L2 miss × memory latency).
"""

from __future__ import annotations

import argparse
import json
import sys


class MemoryError(ValueError):
    pass


def amat(hit: float, miss_rate: float, miss_penalty: float) -> dict:
    if hit < 0 or miss_penalty < 0:
        raise MemoryError("times must be non-negative")
    if not 0 <= miss_rate <= 1:
        raise MemoryError("miss rate must be in [0, 1]")
    return {"amat": hit + miss_rate * miss_penalty,
            "hit": hit, "miss_rate": miss_rate,
            "miss_penalty": miss_penalty}


def hierarchy(l1_hit: float, l1_miss: float, l2_hit: float, l2_miss: float,
              memory: float) -> dict:
    for value in (l1_hit, l2_hit, memory):
        if value < 0:
            raise MemoryError("times must be non-negative")
    for rate in (l1_miss, l2_miss):
        if not 0 <= rate <= 1:
            raise MemoryError("miss rates must be in [0, 1]")
    effective = l1_hit + l1_miss * (l2_hit + l2_miss * memory)
    return {"amat": effective, "global_miss_rate": l1_miss * l2_miss,
            "l1_hit": l1_hit, "l2_hit": l2_hit, "memory": memory}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("amat")
    p.add_argument("--hit", type=float, required=True)
    p.add_argument("--miss-rate", type=float, required=True)
    p.add_argument("--miss-penalty", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("hierarchy")
    p.add_argument("--l1-hit", type=float, required=True)
    p.add_argument("--l1-miss", type=float, required=True)
    p.add_argument("--l2-hit", type=float, required=True)
    p.add_argument("--l2-miss", type=float, required=True)
    p.add_argument("--memory", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "amat":
            result = amat(args.hit, args.miss_rate, args.miss_penalty)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"AMAT {result['amat']:.2f} cycles")
            return 0
        result = hierarchy(args.l1_hit, args.l1_miss, args.l2_hit,
                           args.l2_miss, args.memory)
    except MemoryError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"AMAT {result['amat']:.2f} cycles  "
          f"global miss {result['global_miss_rate']:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
