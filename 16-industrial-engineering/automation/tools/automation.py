#!/usr/bin/env python3
"""Real-time schedulability: utilisation, RMS bound and response-time analysis.

Usage:
  automation.py rms --tasks "1:0.2,2:0.4,4:0.5"
  automation.py rms --tasks "2:1,5:1,10:1" --json

Tasks are period:worst-case-execution. Priority is rate-monotonic (shorter period
wins, ties by input order). The utilisation bound n(2^(1/n)-1) is sufficient, not
necessary; exact response-time analysis decides the rest.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class AutomationError(ValueError):
    pass


def parse_tasks(text: str) -> list[tuple[float, float]]:
    tasks = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        try:
            period, wcet = chunk.split(":")
            tasks.append((float(period), float(wcet)))
        except ValueError as exc:
            raise AutomationError(f"invalid task {chunk!r}, expected period:wcet") from exc
    if not tasks:
        raise AutomationError("no tasks provided")
    for period, wcet in tasks:
        if period <= 0 or wcet <= 0:
            raise AutomationError("periods and execution times must be positive")
    return tasks


def analyze(tasks: list[tuple[float, float]]) -> dict:
    ordered = sorted(tasks, key=lambda t: t[0])
    utilisation = sum(c / p for p, c in ordered)
    n = len(ordered)
    bound = n * (2 ** (1 / n) - 1)

    response_times = []
    schedulable = True
    for i, (period, wcet) in enumerate(ordered):
        r = wcet
        for _ in range(100):
            interference = sum(math.ceil(r / ordered[j][0]) * ordered[j][1]
                               for j in range(i))
            new_r = wcet + interference
            if abs(new_r - r) < 1e-12:
                break
            r = new_r
            if r > period:
                break
        response_times.append(r)
        if r > period + 1e-12:
            schedulable = False
    return {"utilisation": utilisation, "rm_bound": bound,
            "schedulable_by_bound": utilisation <= bound + 1e-12,
            "schedulable": schedulable,
            "response_times": response_times,
            "tasks": len(ordered)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("rms")
    p.add_argument("--tasks", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = analyze(parse_tasks(args.tasks))
    except AutomationError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["schedulable"] else 1
    print(f"utilisation {result['utilisation']:.4f}  "
          f"bound {result['rm_bound']:.4f}")
    print("schedulable" if result["schedulable"] else "NOT schedulable")
    return 0 if result["schedulable"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
