#!/usr/bin/env python3
"""Material balances: mixing, splitting and recycle conversion.

Usage:
  balances.py mix --streams "100:0.2,50:0.5"
  balances.py split --feed 100 --fraction 0.3 --component 0.2
  balances.py recycle --per-pass 0.6 --recycle 0.3

Mix: total mass and mass-weighted composition. Split: two streams by fraction.
Recycle: overall conversion = per-pass / (1 − recycle fraction); the recycle
fraction of reactor feed cannot exceed the unreacted fraction (1 − X).
"""

from __future__ import annotations

import argparse
import json
import sys


class BalanceError(ValueError):
    pass


def parse_streams(text: str) -> list[tuple[float, float]]:
    streams = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            mass, fraction = chunk.split(":")
            streams.append((float(mass), float(fraction)))
        except ValueError as exc:
            raise BalanceError(f"invalid stream {chunk!r}, expected mass:fraction") from exc
    if not streams:
        raise BalanceError("no streams provided")
    for mass, fraction in streams:
        if mass < 0 or not 0 <= fraction <= 1:
            raise BalanceError("mass non-negative and fraction in [0,1]")
    return streams


def mix(streams: list[tuple[float, float]]) -> dict:
    total = sum(m for m, _ in streams)
    if total <= 0:
        raise BalanceError("total mass must be positive")
    component = sum(m * f for m, f in streams)
    return {"total_mass": total, "component_mass": component,
            "fraction": component / total, "streams": len(streams)}


def split(feed: float, fraction: float, component: float) -> dict:
    if feed <= 0 or not 0 <= fraction <= 1 or not 0 <= component <= 1:
        raise BalanceError("feed positive; fractions in [0,1]")
    first = feed * fraction
    second = feed - first
    return {"first_mass": first, "second_mass": second,
            "first_component": first * component,
            "second_component": second * component,
            "component": component}


def recycle(per_pass: float, recycle_fraction: float) -> dict:
    if not 0 < per_pass < 1 or not 0 <= recycle_fraction < 1:
        raise BalanceError("per-pass conversion in (0,1); recycle in [0,1)")
    if recycle_fraction > 1 - per_pass + 1e-12:
        raise BalanceError(
            "recycle fraction exceeds the unreacted fraction; the balance "
            "cannot close (X + recycle <= 1)")
    overall = per_pass / (1 - recycle_fraction)
    return {"overall_conversion": overall, "per_pass": per_pass,
            "recycle_fraction": recycle_fraction,
            "reactor_feed_factor": 1 / (1 - recycle_fraction)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("mix")
    p.add_argument("--streams", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("split")
    p.add_argument("--feed", type=float, required=True)
    p.add_argument("--fraction", type=float, required=True)
    p.add_argument("--component", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("recycle")
    p.add_argument("--per-pass", type=float, required=True)
    p.add_argument("--recycle", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "mix":
            result = mix(parse_streams(args.streams))
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"total {result['total_mass']:.1f}  "
                  f"fraction {result['fraction']:.4f}")
            return 0
        if args.cmd == "split":
            result = split(args.feed, args.fraction, args.component)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"first {result['first_mass']:.1f}  "
                  f"second {result['second_mass']:.1f}")
            return 0
        result = recycle(args.per_pass, args.recycle)
    except BalanceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"overall conversion {result['overall_conversion']:.4f}  "
          f"(reactor feed ×{result['reactor_feed_factor']:.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
