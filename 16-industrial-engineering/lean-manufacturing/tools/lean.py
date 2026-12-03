#!/usr/bin/env python3
"""Lean arithmetic: takt time, line balance and OEE.

Usage:
  lean.py takt --available-min 480 --demand 240
  lean.py balance --tasks "5,3,4,2" --takt 6
  lean.py oee --availability 0.9 --performance 0.95 --quality 0.98

Takt = available time / demand. Line balance uses first-fit in task order and
reports stations, idle time and balance loss. OEE = availability × performance ×
quality.
"""

from __future__ import annotations

import argparse
import json
import sys


class LeanError(ValueError):
    pass


def takt(available_min: float, demand: float) -> dict:
    if available_min <= 0 or demand <= 0:
        raise LeanError("available time and demand must be positive")
    return {"takt_min": available_min / demand,
            "available_min": available_min, "demand": demand}


def parse_tasks(text: str) -> list[float]:
    try:
        tasks = [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise LeanError(f"invalid task list {text!r}") from exc
    if not tasks:
        raise LeanError("task list is empty")
    if any(t <= 0 for t in tasks):
        raise LeanError("task times must be positive")
    return tasks


def balance(tasks: list[float], takt_min: float) -> dict:
    if takt_min <= 0:
        raise LeanError("takt must be positive")
    if max(tasks) > takt_min:
        raise LeanError("a task exceeds takt; the line cannot be balanced")
    stations: list[list[float]] = []
    current: list[float] = []
    load = 0.0
    for task in tasks:
        if load + task > takt_min:
            stations.append(current)
            current, load = [], 0.0
        current.append(task)
        load += task
    if current:
        stations.append(current)
    total = sum(tasks)
    idle = len(stations) * takt_min - total
    return {"stations": len(stations), "assignment": stations,
            "idle_min": idle,
            "balance_loss": idle / (len(stations) * takt_min),
            "efficiency": total / (len(stations) * takt_min)}


def oee(availability: float, performance: float, quality: float) -> dict:
    for name, value in (("availability", availability),
                        ("performance", performance), ("quality", quality)):
        if not 0 <= value <= 1:
            raise LeanError(f"{name} must be in [0, 1]")
    value = availability * performance * quality
    return {"oee": value, "availability": availability,
            "performance": performance, "quality": quality}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("takt")
    p.add_argument("--available-min", type=float, required=True)
    p.add_argument("--demand", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("balance")
    p.add_argument("--tasks", required=True)
    p.add_argument("--takt", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("oee")
    p.add_argument("--availability", type=float, required=True)
    p.add_argument("--performance", type=float, required=True)
    p.add_argument("--quality", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "takt":
            result = takt(args.available_min, args.demand)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"takt {result['takt_min']:.3f} min/unit")
            return 0
        if args.cmd == "balance":
            result = balance(parse_tasks(args.tasks), args.takt)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"stations {result['stations']}  idle {result['idle_min']:.2f} min  "
                  f"loss {result['balance_loss']:.1%}")
            return 0
        result = oee(args.availability, args.performance, args.quality)
    except LeanError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"OEE {result['oee']:.2%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
