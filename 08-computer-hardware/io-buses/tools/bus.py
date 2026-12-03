#!/usr/bin/env python3
"""I/O interconnect bandwidth: PCIe link rate and protocol efficiency.

Usage:
  bus.py pcie --lanes 16 --gt 16 --encoding "128/130"
  bus.py effective --ideal-gbs 31.5 --overhead 0.10

PCIe payload bandwidth per direction:
  lanes × GT/s × (encoding bits / encoding total) / 8 = GB/s.
Efficiency applies protocol overhead (TLP headers, flow control, etc.).
"""

from __future__ import annotations

import argparse
import json
import sys


class BusError(ValueError):
    pass


def parse_encoding(text: str) -> tuple[float, float]:
    try:
        good, total = text.split("/")
        good_f, total_f = float(good), float(total)
    except ValueError as exc:
        raise BusError(f"invalid encoding {text!r}, expected e.g. 128/130") from exc
    if good_f <= 0 or total_f <= 0 or good_f > total_f:
        raise BusError("encoding must satisfy 0 < good <= total")
    return good_f, total_f


def pcie(lanes: int, gt: float, encoding: str = "128/130") -> dict:
    if lanes < 1 or gt <= 0:
        raise BusError("lanes and transfer rate must be positive")
    good, total = parse_encoding(encoding)
    useful = lanes * gt * (good / total) / 8
    raw = lanes * gt / 8
    return {"gbs": useful, "raw_gbs": raw, "efficiency": useful / raw,
            "lanes": lanes, "gt": gt, "encoding": encoding}


def effective(ideal_gbs: float, overhead: float) -> dict:
    if ideal_gbs <= 0:
        raise BusError("ideal bandwidth must be positive")
    if not 0 <= overhead < 1:
        raise BusError("overhead must be in [0, 1)")
    return {"effective_gbs": ideal_gbs * (1 - overhead),
            "ideal_gbs": ideal_gbs, "overhead": overhead}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("pcie")
    p.add_argument("--lanes", type=int, required=True)
    p.add_argument("--gt", type=float, required=True)
    p.add_argument("--encoding", default="128/130")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("effective")
    p.add_argument("--ideal-gbs", type=float, required=True)
    p.add_argument("--overhead", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "pcie":
            result = pcie(args.lanes, args.gt, args.encoding)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['gbs']:.2f} GB/s  "
                  f"(raw {result['raw_gbs']:.2f}, "
                  f"efficiency {result['efficiency']:.1%})")
            return 0
        result = effective(args.ideal_gbs, args.overhead)
    except BusError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"effective {result['effective_gbs']:.2f} GB/s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
