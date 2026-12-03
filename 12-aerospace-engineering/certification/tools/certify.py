#!/usr/bin/env python3
"""Certification evidence: demonstration hours and fleet failure rate.

Usage:
  certify.py demo --rate 1e-6 --confidence 0.95
  certify.py fleet --failures 2 --hours 1000000 --target 1e-5

With zero failures, the upper confidence bound on the failure rate is
−ln(1−C)/n, so the hours needed to demonstrate a target rate are
−ln(1−C)/rate. Fleet rate = failures / hours; compare with the target.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class CertifyError(ValueError):
    pass


def demo(rate: float, confidence: float = 0.95) -> dict:
    if rate <= 0:
        raise CertifyError("failure rate must be positive")
    if not 0 < confidence < 1:
        raise CertifyError("confidence must be in (0, 1)")
    return {"hours": -math.log(1 - confidence) / rate,
            "rate": rate, "confidence": confidence}


def fleet(failures: int, hours: float, target: float) -> dict:
    if failures < 0 or hours <= 0 or target <= 0:
        raise CertifyError("failures non-negative; hours and target positive")
    observed = failures / hours
    return {"observed": observed, "target": target,
            "meets": observed <= target, "ratio": observed / target}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("demo")
    p.add_argument("--rate", type=float, required=True)
    p.add_argument("--confidence", type=float, default=0.95)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("fleet")
    p.add_argument("--failures", type=int, required=True)
    p.add_argument("--hours", type=float, required=True)
    p.add_argument("--target", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "demo":
            result = demo(args.rate, args.confidence)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['hours']:.3e} hours for {result['rate']:.1e} "
                  f"at {result['confidence']:.0%}")
            return 0
        result = fleet(args.failures, args.hours, args.target)
    except CertifyError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["meets"] else 1
    print(f"observed {result['observed']:.2e}  target {result['target']:.2e}  "
          f"{'meets' if result['meets'] else 'EXCEEDS'}")
    return 0 if result["meets"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
