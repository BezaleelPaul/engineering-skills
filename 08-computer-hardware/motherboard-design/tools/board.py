#!/usr/bin/env python3
"""Motherboard power delivery: VRM phase loading and rail budget.

Usage:
  board.py vrm --volts 1.0 --load 120 --phases 6 --per-phase 30 --efficiency 0.9
  board.py rails --rails "3.3:2,5:3,12:10"

Per-phase current = total load ÷ phases; margin = per-phase rating − that.
Output power = volts × load; input power = output ÷ efficiency.
Rails are volt:amp pairs summed as watts.
"""

from __future__ import annotations

import argparse
import json
import sys


class BoardError(ValueError):
    pass


def vrm(volts: float, load: float, phases: int, per_phase: float,
        efficiency: float) -> dict:
    if volts <= 0 or load < 0 or phases < 1 or per_phase <= 0:
        raise BoardError("voltage, load, phases and rating must be positive")
    if not 0 < efficiency <= 1:
        raise BoardError("efficiency must be in (0, 1]")
    phase_current = load / phases
    return {"per_phase_current": phase_current,
            "margin_per_phase": per_phase - phase_current,
            "ok": phase_current <= per_phase,
            "output_watts": volts * load,
            "input_watts": volts * load / efficiency,
            "loss_watts": volts * load * (1 / efficiency - 1)}


def parse_rails(text: str) -> list[tuple[float, float]]:
    rails = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            volts, amps = chunk.split(":")
            rails.append((float(volts), float(amps)))
        except ValueError as exc:
            raise BoardError(f"invalid rail {chunk!r}, expected volts:amps") from exc
    if not rails:
        raise BoardError("no rails provided")
    if any(v <= 0 or a < 0 for v, a in rails):
        raise BoardError("volts must be positive and amps non-negative")
    return rails


def rails(pairs: list[tuple[float, float]]) -> dict:
    watts = [v * a for v, a in pairs]
    return {"total_watts": sum(watts), "rails": watts, "count": len(pairs)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("vrm")
    p.add_argument("--volts", type=float, required=True)
    p.add_argument("--load", type=float, required=True)
    p.add_argument("--phases", type=int, required=True)
    p.add_argument("--per-phase", type=float, required=True)
    p.add_argument("--efficiency", type=float, default=1.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("rails")
    p.add_argument("--rails", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "vrm":
            result = vrm(args.volts, args.load, args.phases, args.per_phase,
                         args.efficiency)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0 if result["ok"] else 1
            print(f"{result['per_phase_current']:.1f} A/phase  "
                  f"margin {result['margin_per_phase']:.1f} A  "
                  f"{'OK' if result['ok'] else 'OVER RATING'}")
            return 0 if result["ok"] else 1
        result = rails(parse_rails(args.rails))
    except BoardError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"total {result['total_watts']:.1f} W over {result['count']} rails")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
