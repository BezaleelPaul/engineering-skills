#!/usr/bin/env python3
"""Population Stability Index (PSI) between a reference and a live distribution.

Usage:
  drift.py psi --expected "0.25,0.25,0.25,0.25" --actual "0.4,0.2,0.2,0.2"
  drift.py psi --expected "250,250,250,250" --actual "400,200,200,200" --counts
  drift.py psi --expected ... --actual ... --json

PSI = Σ (a_i − e_i) · ln(a_i / e_i), with proportions. Bands: <0.10 stable,
0.10–0.25 monitor, >0.25 drift. Empty bins are clamped to a small epsilon so the
log is defined, which is reported rather than hidden.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

EPSILON = 1e-4


class DriftError(ValueError):
    pass


def psi(expected: list[float], actual: list[float], counts: bool = False,
        epsilon: float = EPSILON) -> dict:
    if len(expected) != len(actual):
        raise DriftError("expected and actual must have the same number of bins")
    if not expected:
        raise DriftError("at least one bin is required")
    if any(v < 0 for v in expected) or any(v < 0 for v in actual):
        raise DriftError("bin values must be non-negative")

    if counts:
        e_total = sum(expected)
        a_total = sum(actual)
        if e_total <= 0 or a_total <= 0:
            raise DriftError("count totals must be positive")
        e = [v / e_total for v in expected]
        a = [v / a_total for v in actual]
    else:
        e_total = sum(expected)
        a_total = sum(actual)
        if not (0.99 <= e_total <= 1.01) or not (0.99 <= a_total <= 1.01):
            raise DriftError("proportions must sum to 1; use --counts for raw counts")
        e, a = list(expected), list(actual)

    clamped = 0
    value = 0.0
    contributions = []
    for e_i, a_i in zip(e, a):
        ec = max(e_i, epsilon)
        ac = max(a_i, epsilon)
        if ec != e_i or ac != a_i:
            clamped += 1
        term = (ac - ec) * math.log(ac / ec)
        contributions.append(term)
        value += term

    verdict = "stable" if value < 0.1 else "monitor" if value <= 0.25 else "drift"
    return {"psi": value, "verdict": verdict, "contributions": contributions,
            "clamped_bins": clamped, "bins": len(e)}


def parse_list(text: str) -> list[float]:
    try:
        return [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise DriftError(f"invalid list {text!r}") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("psi")
    p.add_argument("--expected", required=True)
    p.add_argument("--actual", required=True)
    p.add_argument("--counts", action="store_true")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = psi(parse_list(args.expected), parse_list(args.actual),
                     args.counts)
    except DriftError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"PSI {result['psi']:.4f}  {result['verdict']}")
    if result["clamped_bins"]:
        print(f"  {result['clamped_bins']} bin(s) clamped at epsilon")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
