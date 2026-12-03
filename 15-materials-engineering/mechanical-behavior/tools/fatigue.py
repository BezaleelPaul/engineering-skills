#!/usr/bin/env python3
"""Fatigue life from an S-N curve and cumulative damage by Miner's rule.

Usage:
  fatigue.py sn --amplitude 200 --sigma-f 900 --b -0.1
  fatigue.py miner --block 10000:200000 --block 5000:50000
  fatigue.py miner --block 10000:200000 --block 5000:50000 --limit 0.5

Basquin relation: sigma_a = sigma_f' * (2N)^b, so N = 0.5 * (sigma_a/sigma_f')^(1/b).
Miner's rule: damage D = sum(n_i / N_i); D >= 1 predicts failure.
"""

from __future__ import annotations

import argparse
import json
import sys


class FatigueError(ValueError):
    pass


def cycles_to_failure(amplitude: float, sigma_f: float, b: float) -> dict:
    if amplitude <= 0 or sigma_f <= 0:
        raise FatigueError("amplitude and fatigue strength coefficient must be positive")
    if b >= 0:
        raise FatigueError("fatigue exponent b must be negative")
    cycles = 0.5 * (amplitude / sigma_f) ** (1 / b)
    return {
        "amplitude": amplitude,
        "sigma_f": sigma_f,
        "b": b,
        "cycles": cycles,
        "reversals": 2 * cycles,
    }


def miners_rule(blocks: list[tuple[float, float]], limit: float = 1.0) -> dict:
    if not blocks:
        raise FatigueError("provide at least one block as cycles:life")
    if limit <= 0:
        raise FatigueError("damage limit must be positive")
    damage = 0.0
    details = []
    for applied, life in blocks:
        if applied < 0 or life <= 0:
            raise FatigueError("cycles must be non-negative and life positive")
        damage += applied / life
        details.append({"cycles": applied, "life": life,
                        "damage": applied / life})
    return {
        "blocks": details,
        "damage": damage,
        "limit": limit,
        "failed": damage >= limit,
        "remaining_fraction": max(0.0, 1 - damage),
    }


def parse_block(text: str) -> tuple[float, float]:
    try:
        applied, life = text.split(":", 1)
        return float(applied), float(life)
    except ValueError as exc:
        raise FatigueError(f"invalid block {text!r}; expected cycles:life") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("sn")
    p.add_argument("--amplitude", type=float, required=True)
    p.add_argument("--sigma-f", dest="sigma_f", type=float, required=True)
    p.add_argument("--b", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("miner")
    p.add_argument("--block", action="append", required=True)
    p.add_argument("--limit", type=float, default=1.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "sn":
            result = cycles_to_failure(args.amplitude, args.sigma_f, args.b)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"cycles to failure  {result['cycles']:.6g}")
            print(f"reversals          {result['reversals']:.6g}")
            return 0
        result = miners_rule([parse_block(b) for b in args.block], args.limit)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        for block in result["blocks"]:
            print(f"  {block['cycles']:g} / {block['life']:g} = "
                  f"damage {block['damage']:.4f}")
        print(f"total damage  {result['damage']:.4f} (limit {result['limit']:g})")
        print("FAILURE PREDICTED" if result["failed"] else "safe")
        return 1 if result["failed"] else 0
    except FatigueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
