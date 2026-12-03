#!/usr/bin/env python3
"""Op-amp gain, bandwidth and slew-rate checks.

Usage:
  opamp.py gain --rin 10k --rf 100k --mode inverting
  opamp.py bandwidth --gbw 1e6 --gain 10
  opamp.py slew --slew-rate 0.5e6 --vpp 3.3 --freq 100e3

Resistances may use engineering suffixes (10k, 4.7k, 1M). Slew rate is V/s.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

SUFFIX = {"": 1.0, "k": 1e3, "K": 1e3, "M": 1e6, "m": 1e-3, "R": 1.0}


class OpampError(ValueError):
    pass


def parse_value(text: str) -> float:
    match = re.fullmatch(r"\s*([0-9]*\.?[0-9]+)\s*([kKMmR]?)\s*", text)
    if not match:
        raise OpampError(f"invalid value {text!r}")
    return float(match.group(1)) * SUFFIX[match.group(2)]


def gain(rin: float, rf: float, mode: str) -> dict:
    if rin <= 0 or rf <= 0:
        raise OpampError("resistances must be positive")
    if mode == "inverting":
        value = -rf / rin
    elif mode == "noninverting":
        value = 1 + rf / rin
    else:
        raise OpampError("mode must be inverting or noninverting")
    return {"mode": mode, "rin": rin, "rf": rf, "gain": value,
            "gain_db": 20 * __import__("math").log10(abs(value))}


def bandwidth(gbw: float, gain_value: float) -> dict:
    if gbw <= 0 or gain_value == 0:
        raise OpampError("gain-bandwidth and gain must be non-zero")
    closed = gbw / abs(gain_value)
    return {"gbw": gbw, "gain": gain_value, "closed_loop_bandwidth": closed}


def slew_check(slew_rate: float, vpp: float, freq: float) -> dict:
    if slew_rate <= 0 or vpp <= 0 or freq <= 0:
        raise OpampError("slew rate, amplitude and frequency must be positive")
    required = 3.141592653589793 * vpp * freq
    return {"required": required, "available": slew_rate,
            "ok": required <= slew_rate,
            "margin": slew_rate / required if required else None}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("gain")
    p.add_argument("--rin", required=True)
    p.add_argument("--rf", required=True)
    p.add_argument("--mode", choices=["inverting", "noninverting"], required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("bandwidth")
    p.add_argument("--gbw", type=float, required=True)
    p.add_argument("--gain", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("slew")
    p.add_argument("--slew-rate", dest="slew_rate", type=float, required=True)
    p.add_argument("--vpp", type=float, required=True)
    p.add_argument("--freq", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "gain":
            result = gain(parse_value(args.rin), parse_value(args.rf), args.mode)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"gain  {result['gain']:.4f}  ({result['gain_db']:.2f} dB)")
            return 0
        if args.cmd == "bandwidth":
            result = bandwidth(args.gbw, args.gain)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"closed-loop bandwidth  {result['closed_loop_bandwidth']:.6g} Hz")
            return 0
        result = slew_check(args.slew_rate, args.vpp, args.freq)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"required {result['required']:.6g} V/s, available {result['available']:.6g}")
        print("OK" if result["ok"] else "SLEW-LIMITED")
        return 0 if result["ok"] else 1
    except OpampError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
