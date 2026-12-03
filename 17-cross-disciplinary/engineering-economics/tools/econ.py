#!/usr/bin/env python3
"""Engineering economics: NPV, IRR and payback.

Usage:
  econ.py npv --rate 0.08 --cashflow -1000,300,300,300,300
  econ.py irr --cashflow -1000,300,300,300,300
  econ.py payback --cashflow -1000,300,300,300,300

Cash flows are at yearly intervals, first value at t=0.
"""

from __future__ import annotations

import argparse
import json
import sys


class EconError(ValueError):
    pass


def parse_flows(text: str) -> list[float]:
    try:
        flows = [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise EconError(f"invalid cashflow {text!r}") from exc
    if not flows:
        raise EconError("cashflow must not be empty")
    return flows


def npv(rate: float, flows: list[float]) -> float:
    if rate <= -1:
        raise EconError("rate must be greater than -100%")
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows: list[float]) -> float:
    if not any(cf < 0 for cf in flows) or not any(cf > 0 for cf in flows):
        raise EconError("IRR requires both negative and positive cash flows")

    def f(rate: float) -> float:
        return npv(rate, flows)

    lo, hi = -0.9999, 10.0
    f_lo, f_hi = f(lo), f(hi)
    if f_lo * f_hi > 0:
        raise EconError("no sign change in the search range; IRR not bracketed")
    for _ in range(200):
        mid = (lo + hi) / 2
        f_mid = f(mid)
        if abs(f_mid) < 1e-9:
            return mid
        if f_lo * f_mid < 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2


def payback(flows: list[float]) -> dict:
    cumulative = 0.0
    for year, cf in enumerate(flows):
        previous = cumulative
        cumulative += cf
        if cumulative >= 0 and year > 0 and previous < 0:
            fraction = -previous / cf if cf else 0.0
            return {"payback_years": year - 1 + fraction, "exact": True}
    return {"payback_years": None, "exact": False}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("npv")
    p.add_argument("--rate", type=float, required=True)
    p.add_argument("--cashflow", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("irr")
    p.add_argument("--cashflow", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("payback")
    p.add_argument("--cashflow", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        flows = parse_flows(args.cashflow)
        if args.cmd == "npv":
            result = {"npv": npv(args.rate, flows), "rate": args.rate}
        elif args.cmd == "irr":
            result = {"irr": irr(flows)}
        else:
            result = payback(flows)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        if args.cmd == "npv":
            print(f"NPV  {result['npv']:.2f} at {args.rate:.2%}")
        elif args.cmd == "irr":
            print(f"IRR  {result['irr']:.4%}")
        else:
            if result["payback_years"] is None:
                print("payback  never")
                return 1
            print(f"payback  {result['payback_years']:.2f} years")
        return 0
    except EconError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
