#!/usr/bin/env python3
"""Fixed-point Q-format conversion, resolution and range.

Usage:
  fixed.py q --value 1.5 --int-bits 1 --frac-bits 15
  fixed.py q --value 3.2 --int-bits 1 --frac-bits 15 --saturate
  fixed.py q --raw 49152 --int-bits 1 --frac-bits 15
  fixed.py add --a 0.9 --b 0.5 --int-bits 1 --frac-bits 15

Qm.n has 1 sign bit, m integer bits and n fractional bits: total m+n+1.
Resolution is 2^-n; range is [-2^m, 2^m - 2^-n].
"""

from __future__ import annotations

import argparse
import json
import sys


class FixedError(ValueError):
    pass


def q_format(int_bits: int, frac_bits: int) -> dict:
    if int_bits < 0 or frac_bits < 0:
        raise FixedError("bit counts must be non-negative")
    if int_bits + frac_bits + 1 > 64:
        raise FixedError("total width above 64 bits is not supported")
    return {"int_bits": int_bits, "frac_bits": frac_bits,
            "total_bits": int_bits + frac_bits + 1,
            "resolution": 2.0 ** -frac_bits,
            "min": -(2.0 ** int_bits),
            "max": 2.0 ** int_bits - 2.0 ** -frac_bits,
            "raw_min": -(2 ** (int_bits + frac_bits)),
            "raw_max": 2 ** (int_bits + frac_bits) - 1}


def to_raw(value: float, int_bits: int, frac_bits: int,
           saturate: bool = False) -> dict:
    spec = q_format(int_bits, frac_bits)
    raw = round(value * 2 ** frac_bits)
    clamped = False
    if raw < spec["raw_min"]:
        if not saturate:
            raise FixedError(f"{value} underflows Q{int_bits}.{frac_bits}")
        raw, clamped = spec["raw_min"], True
    elif raw > spec["raw_max"]:
        if not saturate:
            raise FixedError(f"{value} overflows Q{int_bits}.{frac_bits}")
        raw, clamped = spec["raw_max"], True
    return {**spec, "value": value, "raw": raw, "clamped": clamped,
            "back": raw / 2 ** frac_bits,
            "quantisation_error": raw / 2 ** frac_bits - value}


def to_value(raw: int, int_bits: int, frac_bits: int) -> dict:
    spec = q_format(int_bits, frac_bits)
    if not spec["raw_min"] <= raw <= spec["raw_max"]:
        raise FixedError(f"raw {raw} does not fit Q{int_bits}.{frac_bits}")
    return {**spec, "raw": raw, "value": raw / 2 ** frac_bits}


def add(a: float, b: float, int_bits: int, frac_bits: int) -> dict:
    result = a + b
    exact = to_raw(result, int_bits, frac_bits, saturate=False)
    return {"a": a, "b": b, "sum": result, "raw": exact["raw"],
            "fits": True, **q_format(int_bits, frac_bits)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("q")
    p.add_argument("--value", type=float)
    p.add_argument("--raw", type=int)
    p.add_argument("--int-bits", type=int, required=True)
    p.add_argument("--frac-bits", type=int, required=True)
    p.add_argument("--saturate", action="store_true")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("add")
    p.add_argument("--a", type=float, required=True)
    p.add_argument("--b", type=float, required=True)
    p.add_argument("--int-bits", type=int, required=True)
    p.add_argument("--frac-bits", type=int, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "q":
            if (args.value is None) == (args.raw is None):
                raise FixedError("give exactly one of --value or --raw")
            if args.value is not None:
                result = to_raw(args.value, args.int_bits, args.frac_bits,
                                args.saturate)
            else:
                result = to_value(args.raw, args.int_bits, args.frac_bits)
        else:
            result = add(args.a, args.b, args.int_bits, args.frac_bits)
    except FixedError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    if args.cmd == "add":
        print(f"sum {result['sum']:.6f}  raw {result['raw']}")
        return 0
    if "back" in result:
        print(f"raw {result['raw']}  back {result['back']:.6f}  "
              f"error {result['quantisation_error']:+.2e}")
        if result["clamped"]:
            print("saturated")
    else:
        print(f"raw {result['raw']}  value {result['value']:.6f}")
    print(f"resolution {result['resolution']:.3e}  "
          f"range [{result['min']:.6f}, {result['max']:.6f}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
