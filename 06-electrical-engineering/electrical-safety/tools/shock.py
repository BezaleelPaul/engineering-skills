#!/usr/bin/env python3
"""Body-current and fault-current estimates for electrical safety education.

Usage:
  shock.py current --voltage 120 --resistance 1000
  shock.py fault --voltage 230 --impedance 0.5

This is a teaching aid, not a compliance tool. Real arc-flash and shock
assessment requires NFPA 70E / IEEE 1584 procedures, measured fault levels and a
qualified person. Thresholds are approximate 60 Hz values for hand-to-hand paths.
"""

from __future__ import annotations

import argparse
import json
import sys


class SafetyError(ValueError):
    pass


# Approximate 60 Hz thresholds for current through the body (mA).
THRESHOLDS = [
    (0.5, "below perception"),
    (10.0, "perception to let-go"),
    (30.0, "respiratory arrest possible"),
    (100.0, "ventricular fibrillation likely"),
]


def classify(milliamps: float) -> str:
    for limit, label in THRESHOLDS:
        if milliamps < limit:
            return label
    return "severe: defibrillation required"


def body_current(voltage: float, resistance: float) -> dict:
    if voltage < 0:
        raise SafetyError("voltage must be non-negative")
    if resistance <= 0:
        raise SafetyError("resistance must be positive")
    amps = voltage / resistance
    ma = amps * 1000
    return {"voltage": voltage, "resistance": resistance,
            "current_a": amps, "current_ma": ma, "effect": classify(ma)}


def fault_current(voltage: float, impedance: float) -> dict:
    if voltage <= 0 or impedance <= 0:
        raise SafetyError("voltage and impedance must be positive")
    current = voltage / impedance
    return {"voltage": voltage, "impedance": impedance,
            "fault_current": current,
            "apparent_power_kva": voltage * current / 1000}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("current")
    p.add_argument("--voltage", type=float, required=True)
    p.add_argument("--resistance", type=float, default=1000)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("fault")
    p.add_argument("--voltage", type=float, required=True)
    p.add_argument("--impedance", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "current":
            result = body_current(args.voltage, args.resistance)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['current_ma']:.2f} mA through the body")
            print(result["effect"])
            print("Educational estimate only; not a safety assessment.")
            return 0
        result = fault_current(args.voltage, args.impedance)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"fault current  {result['fault_current']:.1f} A")
        print(f"apparent power {result['apparent_power_kva']:.1f} kVA")
        return 0
    except SafetyError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
