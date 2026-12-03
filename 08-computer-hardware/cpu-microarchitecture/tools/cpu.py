#!/usr/bin/env python3
"""CPU microarchitecture: pipeline speedup and branch-prediction cost.

Usage:
  cpu.py pipeline --depth 5 --stall-rate 0.2 --stall-cycles 2
  cpu.py branch --miss-rate 0.05 --penalty 15
  cpu.py branch --miss-rate 0.05 --penalty 15 --base-cpi 1

Pipeline speedup = depth / (base CPI + stall_rate × stall_cycles).
Branch cost adds miss_rate × penalty to the CPI.
"""

from __future__ import annotations

import argparse
import json
import sys


class CpuError(ValueError):
    pass


def pipeline(depth: int, stall_rate: float, stall_cycles: float,
             base_cpi: float = 1.0) -> dict:
    if depth < 1 or base_cpi <= 0:
        raise CpuError("depth and base CPI must be positive")
    if not 0 <= stall_rate <= 1 or stall_cycles < 0:
        raise CpuError("stall rate in [0, 1]; stall cycles non-negative")
    effective = base_cpi + stall_rate * stall_cycles
    return {"speedup": depth / effective, "effective_cpi": effective,
            "depth": depth}


def branch(miss_rate: float, penalty: float, base_cpi: float = 1.0) -> dict:
    if not 0 <= miss_rate <= 1 or penalty < 0 or base_cpi <= 0:
        raise CpuError("miss rate in [0,1]; penalty non-negative; CPI positive")
    added = miss_rate * penalty
    return {"cpi_penalty": added, "effective_cpi": base_cpi + added,
            "miss_rate": miss_rate, "penalty": penalty}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("pipeline")
    p.add_argument("--depth", type=int, required=True)
    p.add_argument("--stall-rate", type=float, required=True)
    p.add_argument("--stall-cycles", type=float, required=True)
    p.add_argument("--base-cpi", type=float, default=1.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("branch")
    p.add_argument("--miss-rate", type=float, required=True)
    p.add_argument("--penalty", type=float, required=True)
    p.add_argument("--base-cpi", type=float, default=1.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "pipeline":
            result = pipeline(args.depth, args.stall_rate, args.stall_cycles,
                              args.base_cpi)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"speedup {result['speedup']:.3f}x  "
                  f"CPI {result['effective_cpi']:.3f}")
            return 0
        result = branch(args.miss_rate, args.penalty, args.base_cpi)
    except CpuError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"branch CPI penalty {result['cpi_penalty']:.3f}  "
          f"effective CPI {result['effective_cpi']:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
