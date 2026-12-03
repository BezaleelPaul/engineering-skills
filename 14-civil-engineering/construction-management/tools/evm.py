#!/usr/bin/env python3
"""Construction management: earned value metrics.

Usage:
  evm.py --bac 1000000 --pv 400000 --ev 350000 --ac 380000

CPI = EV/AC, SPI = EV/PV, EAC = BAC/CPI, ETC = EAC − AC, VAC = BAC − EAC.
"""

from __future__ import annotations

import argparse
import json
import sys


class EvmError(ValueError):
    pass


def evm(bac: float, pv: float, ev: float, ac: float) -> dict:
    if bac <= 0 or pv <= 0 or ev < 0 or ac < 0:
        raise EvmError("BAC and PV positive; EV and AC non-negative")
    if ac == 0:
        raise EvmError("actual cost must be positive")
    cpi = ev / ac
    spi = ev / pv
    eac = bac / cpi if cpi > 0 else float("inf")
    return {"cpi": cpi, "spi": spi, "eac": eac, "etc": eac - ac,
            "vac": bac - eac, "sv": ev - pv, "cv": ev - ac}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("evm")
    p.add_argument("--bac", type=float, required=True)
    p.add_argument("--pv", type=float, required=True)
    p.add_argument("--ev", type=float, required=True)
    p.add_argument("--ac", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = evm(args.bac, args.pv, args.ev, args.ac)
    except EvmError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"CPI {result['cpi']:.3f}  SPI {result['spi']:.3f}  "
          f"EAC {result['eac']:.0f}  VAC {result['vac']:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
