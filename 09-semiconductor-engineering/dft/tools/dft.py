#!/usr/bin/env python3
"""Design for test: scan-chain test time and fault coverage.

Usage:
  dft.py scan --flops 10000 --chains 100 --shift-freq 50000000 --patterns 1000
  dft.py coverage --detected 9800 --total 10000

Scan test time ≈ patterns × (flops/chains + 1) / shift frequency. The +1 is the
capture cycle. Fault coverage = detected / total; the undetected set is the
escape risk.
"""

from __future__ import annotations

import argparse
import json
import sys


class DftError(ValueError):
    pass


def scan(flops: int, chains: int, shift_freq: float, patterns: int) -> dict:
    if flops <= 0 or chains <= 0 or shift_freq <= 0 or patterns <= 0:
        raise DftError("flops, chains, frequency and patterns must be positive")
    if chains > flops:
        raise DftError("chains cannot exceed the number of flops")
    cycles = flops // chains + (1 if flops % chains else 0) + 1
    seconds = patterns * cycles / shift_freq
    return {"cycles_per_pattern": cycles, "seconds": seconds,
            "seconds_per_pattern": cycles / shift_freq,
            "flops": flops, "chains": chains}


def coverage(detected: int, total: int) -> dict:
    if total <= 0 or detected < 0 or detected > total:
        raise DftError("total positive and detected in [0, total]")
    return {"coverage": detected / total, "undetected": total - detected,
            "detected": detected, "total": total}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("scan")
    p.add_argument("--flops", type=int, required=True)
    p.add_argument("--chains", type=int, required=True)
    p.add_argument("--shift-freq", type=float, required=True)
    p.add_argument("--patterns", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("coverage")
    p.add_argument("--detected", type=int, required=True)
    p.add_argument("--total", type=int, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "scan":
            result = scan(args.flops, args.chains, args.shift_freq,
                          args.patterns)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"test time {result['seconds'] * 1000:.2f} ms  "
                  f"({result['cycles_per_pattern']} cycles/pattern)")
            return 0
        result = coverage(args.detected, args.total)
    except DftError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"coverage {result['coverage']:.2%}  "
          f"undetected {result['undetected']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
