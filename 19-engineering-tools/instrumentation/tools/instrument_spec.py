#!/usr/bin/env python3
"""Error budget for a digital multimeter reading.

Usage:
  instrument_spec.py error --reading 4.98 --range 10 --accuracy 0.05 --counts 3 \
      --resolution 0.01 [--tolerance 0.5] [--json]

Accuracy is percent of reading + counts of the least significant digit at the
selected range. Resolution adds a quantisation term of half a count (rectangular).
Reports total error in units and percent, and pass/fail against a tolerance.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class InstrumentError(ValueError):
    pass


def budget(reading: float, range_: float, accuracy_pct: float, counts: float,
           resolution: float, tolerance_pct: float | None = None) -> dict:
    if range_ <= 0 or resolution <= 0:
        raise InstrumentError("range and resolution must be positive")
    if accuracy_pct < 0 or counts < 0:
        raise InstrumentError("accuracy and counts must be non-negative")
    if abs(reading) > range_:
        raise InstrumentError("reading exceeds the selected range")

    lsb = resolution  # least significant digit, in units
    accuracy = abs(reading) * accuracy_pct / 100
    counts_error = counts * lsb
    quantisation = (lsb / 2) / math.sqrt(3)  # half-LSB rectangular -> standard
    total = math.sqrt(accuracy ** 2 + counts_error ** 2 + quantisation ** 2)
    percent = 100 * total / abs(reading) if reading else None
    verdict = None
    if tolerance_pct is not None and percent is not None:
        verdict = "PASS" if percent <= tolerance_pct else "FAIL"
    return {
        "reading": reading, "range": range_, "lsb": lsb,
        "accuracy_component": accuracy, "counts_component": counts_error,
        "quantisation_component": quantisation, "total_error": total,
        "error_percent": percent, "tolerance_percent": tolerance_pct,
        "verdict": verdict,
    }


def compare(a: dict, b: dict) -> dict:
    return {"a": a, "b": b,
            "better": "a" if a["total_error"] <= b["total_error"] else "b"}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("error")
    p.add_argument("--reading", type=float, required=True)
    p.add_argument("--range", type=float, required=True)
    p.add_argument("--accuracy", type=float, required=True, help="percent of reading")
    p.add_argument("--counts", type=float, default=0)
    p.add_argument("--resolution", type=float, required=True)
    p.add_argument("--tolerance", type=float, help="percent of reading")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = budget(args.reading, args.range, args.accuracy, args.counts,
                        args.resolution, args.tolerance)
    except InstrumentError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"accuracy term      {result['accuracy_component']:.6g}")
    print(f"counts term        {result['counts_component']:.6g}")
    print(f"quantisation term  {result['quantisation_component']:.6g}")
    print(f"total error        {result['total_error']:.6g} "
          f"({result['error_percent']:.4f}% of reading)")
    if result["verdict"]:
        print(f"tolerance          {result['tolerance_percent']:g}% -> {result['verdict']}")
    return 0 if result["verdict"] != "FAIL" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
