#!/usr/bin/env python3
"""Reactor sizing: CSTR versus PFR for first-order kinetics.

Usage:
  reactor.py volume --flow 1 --k 0.5 --conversion 0.9
  reactor.py conversion --damkohler 2 --type cstr
  reactor.py conversion --damkohler 2 --type pfr

First-order, isothermal, constant density.
  CSTR: V = Q X / (k (1−X)),   X = Da/(1+Da)
  PFR:  V = −(Q/k) ln(1−X),    X = 1 − e^(−Da)
Da = k τ = k V / Q.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class ReactorError(ValueError):
    pass


def volume(flow: float, k: float, conversion: float) -> dict:
    if flow <= 0 or k <= 0:
        raise ReactorError("flow and rate constant must be positive")
    if not 0 < conversion < 1:
        raise ReactorError("conversion must be in (0, 1)")
    cstr = flow * conversion / (k * (1 - conversion))
    pfr = -flow / k * math.log(1 - conversion)
    return {"cstr": cstr, "pfr": pfr, "ratio": cstr / pfr,
            "flow": flow, "k": k, "conversion": conversion}


def conversion(damkohler: float, kind: str = "cstr") -> dict:
    if damkohler <= 0:
        raise ReactorError("Damkohler number must be positive")
    if kind not in {"cstr", "pfr"}:
        raise ReactorError("type must be cstr or pfr")
    x = damkohler / (1 + damkohler) if kind == "cstr" else 1 - math.exp(-damkohler)
    return {"conversion": x, "damkohler": damkohler, "type": kind}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("volume")
    p.add_argument("--flow", type=float, required=True)
    p.add_argument("--k", type=float, required=True)
    p.add_argument("--conversion", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("conversion")
    p.add_argument("--damkohler", type=float, required=True)
    p.add_argument("--type", dest="kind", default="cstr")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "volume":
            result = volume(args.flow, args.k, args.conversion)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"CSTR {result['cstr']:.3f}  PFR {result['pfr']:.3f}  "
                  f"(CSTR/PFR {result['ratio']:.2f})")
            return 0
        result = conversion(args.damkohler, args.kind)
    except ReactorError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"conversion {result['conversion']:.4f}  ({result['type']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
