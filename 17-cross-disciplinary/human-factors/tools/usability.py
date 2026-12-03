#!/usr/bin/env python3
"""Task success probability from per-step error rates, and design comparison.

Usage:
  usability.py task --step 0.01 --step 0.02 --step 0.005
  usability.py compare --a 0.01,0.02 --b 0.005,0.01
  usability.py task --step 0.01 --step 0.02 --json

Each --step is the probability of error at one step. Steps are treated as
independent: P(success) = product(1 - p_i). Report the weakest step.
"""

from __future__ import annotations

import argparse
import json
import sys


class UsabilityError(ValueError):
    pass


def task_success(step_errors: list[float]) -> dict:
    if not step_errors:
        raise UsabilityError("provide at least one step")
    if any(not 0 <= p < 1 for p in step_errors):
        raise UsabilityError("step error rates must be in [0, 1)")
    success = 1.0
    weakest = 0
    for index, p in enumerate(step_errors):
        success *= 1 - p
        if p > step_errors[weakest]:
            weakest = index
    return {
        "steps": len(step_errors),
        "success": success,
        "failure": 1 - success,
        "failures_per_1000": round(1000 * (1 - success), 1),
        "weakest_step": weakest + 1,
        "weakest_rate": step_errors[weakest],
    }


def compare(a: list[float], b: list[float]) -> dict:
    ra = task_success(a)["success"]
    rb = task_success(b)["success"]
    return {"a_success": ra, "b_success": rb,
            "improvement": rb - ra,
            "better": "b" if rb > ra else "a" if ra > rb else "equal"}


def parse_steps(text: str) -> list[float]:
    try:
        return [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise UsabilityError(f"invalid step list {text!r}") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("task")
    p.add_argument("--step", action="append", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("compare")
    p.add_argument("--a", required=True)
    p.add_argument("--b", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "task":
            result = task_success(args.step)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"success {result['success']:.4f}  "
                  f"({result['failures_per_1000']} failures per 1000)")
            print(f"weakest step {result['weakest_step']} at {result['weakest_rate']:.3f}")
            return 0
        result = compare(parse_steps(args.a), parse_steps(args.b))
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"A {result['a_success']:.4f}  B {result['b_success']:.4f}  "
              f"improvement {result['improvement']:+.4f}")
        return 0
    except UsabilityError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
