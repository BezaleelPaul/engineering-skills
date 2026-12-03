#!/usr/bin/env python3
"""EMC arithmetic: LC filter corner, emission margin and distance conversion.

Usage:
  emc.py filter --l 10e-6 --c 1e-6 --f 1e6
  emc.py margin --limit 40 --measured 45
  emc.py distance --value 45 --from 3 --to 10

Filter: fc = 1/(2π√(LC)); a second-order low-pass falls at 40 dB/decade, so the
asymptotic attenuation is 40·log10(f/fc) for f above fc, and 0 below.
Margin: limit − measured in dB; positive is compliant headroom.
Distance: far-field values fall 20·log10(from/to) dB; pass from/to in metres.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class EmcError(ValueError):
    pass


def filter_lc(l: float, c: float, f: float | None = None) -> dict:
    if l <= 0 or c <= 0:
        raise EmcError("inductance and capacitance must be positive")
    fc = 1 / (2 * math.pi * math.sqrt(l * c))
    result = {"fc": fc, "l": l, "c": c}
    if f is not None:
        if f <= 0:
            raise EmcError("frequency must be positive")
        attenuation = 40 * math.log10(f / fc) if f > fc else 0.0
        result.update({"f": f, "attenuation_db": attenuation})
    return result


def margin(limit: float, measured: float) -> dict:
    diff = limit - measured
    return {"limit": limit, "measured": measured, "margin": diff,
            "passes": diff >= 0}


def distance(value: float, from_m: float, to_m: float) -> dict:
    if from_m <= 0 or to_m <= 0:
        raise EmcError("distances must be positive")
    converted = value + 20 * math.log10(from_m / to_m)
    return {"value": value, "from": from_m, "to": to_m,
            "converted": converted,
            "delta_db": 20 * math.log10(from_m / to_m)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("filter")
    p.add_argument("--l", type=float, required=True, help="henries")
    p.add_argument("--c", type=float, required=True, help="farads")
    p.add_argument("--f", type=float)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("margin")
    p.add_argument("--limit", type=float, required=True)
    p.add_argument("--measured", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("distance")
    p.add_argument("--value", type=float, required=True)
    p.add_argument("--from", dest="from_m", type=float, required=True)
    p.add_argument("--to", dest="to_m", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "filter":
            result = filter_lc(args.l, args.c, args.f)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"fc {result['fc']:.1f} Hz")
            if "attenuation_db" in result:
                print(f"attenuation {result['attenuation_db']:.1f} dB "
                      f"at {result['f']:.1f} Hz")
            return 0
        if args.cmd == "distance":
            result = distance(args.value, args.from_m, args.to_m)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['value']:.1f} dB at {result['from']:g} m -> "
                  f"{result['converted']:.1f} dB at {result['to']:g} m")
            return 0
        result = margin(args.limit, args.measured)
    except EmcError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["passes"] else 1
    print(f"margin {result['margin']:+.1f} dB  "
          f"{'PASS' if result['passes'] else 'FAIL'}")
    return 0 if result["passes"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
