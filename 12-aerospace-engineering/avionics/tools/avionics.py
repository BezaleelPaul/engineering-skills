#!/usr/bin/env python3
"""Avionics: development assurance level and bus utilisation.

Usage:
  avionics.py dal --effect catastrophic
  avionics.py bus --bits-per-frame 64 --frames-per-second 100 --bandwidth 100000

DAL mapping (ARP4754A / DO-178C): catastrophic A, hazardous B, major C,
minor D, no effect E. Bus utilisation = frames × bits / bandwidth.
"""

from __future__ import annotations

import argparse
import json
import sys

DAL = {
    "catastrophic": "A",
    "hazardous": "B",
    "major": "C",
    "minor": "D",
    "no effect": "E",
}


class AvionicsError(ValueError):
    pass


def dal(effect: str) -> dict:
    key = effect.strip().lower()
    if key not in DAL:
        raise AvionicsError(f"effect must be one of {sorted(DAL)}")
    return {"dal": DAL[key], "effect": key}


def bus(bits_per_frame: float, frames_per_second: float,
        bandwidth: float) -> dict:
    if bits_per_frame <= 0 or frames_per_second < 0 or bandwidth <= 0:
        raise AvionicsError("frame size and bandwidth must be positive")
    load = bits_per_frame * frames_per_second
    utilization = load / bandwidth
    return {"bits_per_second": load, "utilization": utilization,
            "headroom": bandwidth - load, "ok": utilization <= 0.8}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("dal")
    p.add_argument("--effect", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("bus")
    p.add_argument("--bits-per-frame", type=float, required=True)
    p.add_argument("--frames-per-second", type=float, required=True)
    p.add_argument("--bandwidth", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "dal":
            result = dal(args.effect)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"DAL {result['dal']}  ({result['effect']})")
            return 0
        result = bus(args.bits_per_frame, args.frames_per_second,
                     args.bandwidth)
    except AvionicsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"utilisation {result['utilization']:.1%}  "
          f"{'ok' if result['ok'] else 'OVER 80%'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
