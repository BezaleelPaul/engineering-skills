#!/usr/bin/env python3
"""Computer architecture arithmetic: execution time, effective CPI and speedup.

Usage:
  arch.py time --instructions 1e9 --cpi 1.5 --clock-ghz 3
  arch.py cpi --base 1 --stalls 0.2 --stall-cycles 10
  arch.py speedup --old 10 --new 4

CPU time = instructions × CPI ÷ clock. Effective CPI = base + stall rate × stall
cost. Speedup = old time ÷ new time.
"""

from __future__ import annotations

import argparse
import json
import sys


class ArchError(ValueError):
    pass


def time(instructions: float, cpi: float, clock_ghz: float) -> dict:
    if instructions < 0 or cpi <= 0 or clock_ghz <= 0:
        raise ArchError("instructions non-negative; CPI and clock positive")
    seconds = instructions * cpi / (clock_ghz * 1e9)
    return {"seconds": seconds, "mips": instructions / seconds / 1e6,
            "instructions": instructions, "cpi": cpi, "clock_ghz": clock_ghz}


def cpi(base: float, stalls: float, stall_cycles: float) -> dict:
    if base <= 0 or stalls < 0 or stall_cycles < 0:
        raise ArchError("base CPI positive; stalls and cost non-negative")
    effective = base + stalls * stall_cycles
    return {"effective_cpi": effective, "base": base, "stalls": stalls,
            "stall_cycles": stall_cycles}


def speedup(old: float, new: float) -> dict:
    if old <= 0 or new <= 0:
        raise ArchError("times must be positive")
    return {"speedup": old / new, "old": old, "new": new}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("time")
    p.add_argument("--instructions", type=float, required=True)
    p.add_argument("--cpi", type=float, required=True)
    p.add_argument("--clock-ghz", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("cpi")
    p.add_argument("--base", type=float, default=1.0)
    p.add_argument("--stalls", type=float, required=True)
    p.add_argument("--stall-cycles", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("speedup")
    p.add_argument("--old", type=float, required=True)
    p.add_argument("--new", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "time":
            result = time(args.instructions, args.cpi, args.clock_ghz)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"time {result['seconds']:.6f} s  ({result['mips']:.1f} MIPS)")
            return 0
        if args.cmd == "cpi":
            result = cpi(args.base, args.stalls, args.stall_cycles)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"effective CPI {result['effective_cpi']:.3f}")
            return 0
        result = speedup(args.old, args.new)
    except ArchError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"speedup {result['speedup']:.3f}x")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
