#!/usr/bin/env python3
"""Microcontroller arithmetic: PWM timing and ADC resolution.

Usage:
  mcu.py pwm --clock 72e6 --prescaler 72 --arr 999
  mcu.py adc --vref 3.3 --bits 12 --raw 2048
  mcu.py adc --vref 3.3 --bits 12 --volts 1.65

PWM: f = clock / (prescaler * (arr + 1)). Resolution is log2(arr + 1) bits.
ADC: LSB = Vref / 2^bits.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class McuError(ValueError):
    pass


def pwm(clock: float, prescaler: int, arr: int) -> dict:
    if clock <= 0 or prescaler <= 0 or arr <= 0:
        raise McuError("clock, prescaler and ARR must be positive")
    frequency = clock / (prescaler * (arr + 1))
    steps = arr + 1
    return {"frequency": frequency, "period": 1 / frequency,
            "steps": steps, "resolution_bits": math.log2(steps),
            "duty_step_percent": 100 / steps}


def adc(vref: float, bits: int, raw: int | None = None,
        volts: float | None = None) -> dict:
    if vref <= 0 or bits < 1:
        raise McuError("reference voltage and bit count must be positive")
    max_code = 2 ** bits - 1
    lsb = vref / 2 ** bits
    if raw is not None:
        if not 0 <= raw <= max_code:
            raise McuError(f"raw code must be 0..{max_code}")
        value = raw * lsb
        code = raw
    elif volts is not None:
        if not 0 <= volts <= vref:
            raise McuError(f"voltage must be 0..{vref}")
        value = volts
        code = round(volts / lsb)
    else:
        raise McuError("provide --raw or --volts")
    return {"vref": vref, "bits": bits, "lsb": lsb, "code": code,
            "volts": value, "max_code": max_code}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("pwm")
    p.add_argument("--clock", type=float, required=True)
    p.add_argument("--prescaler", type=int, required=True)
    p.add_argument("--arr", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("adc")
    p.add_argument("--vref", type=float, required=True)
    p.add_argument("--bits", type=int, required=True)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--raw", type=int)
    group.add_argument("--volts", type=float)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "pwm":
            result = pwm(args.clock, args.prescaler, args.arr)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"frequency     {result['frequency']:.3f} Hz")
            print(f"steps         {result['steps']}")
            print(f"resolution    {result['resolution_bits']:.2f} bits")
            print(f"duty step     {result['duty_step_percent']:.4f}%")
            return 0
        result = adc(args.vref, args.bits, args.raw, args.volts)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"LSB    {result['lsb']:.6g} V")
        print(f"code   {result['code']}  ->  {result['volts']:.6g} V")
        return 0
    except McuError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
