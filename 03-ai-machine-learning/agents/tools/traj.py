#!/usr/bin/env python3
"""Evaluate an agent trajectory: exact match, step F1, loops and budget.

Usage:
  traj.py eval --expected "search,calc,answer" --actual "search,calc,calc,answer"
  traj.py eval --expected "search,calc,answer" --actual "search,answer" --budget 3
  traj.py eval --expected ... --actual ... --json

Steps are compared as a multiset for precision/recall, so a duplicate call is
visible as lost precision even when the answer is right. A repeated consecutive
step is counted as a loop; exceeding --budget is reported separately.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter


class TrajError(ValueError):
    pass


def evaluate(expected: list[str], actual: list[str],
             budget: int | None = None) -> dict:
    if not expected:
        raise TrajError("expected trajectory is empty")
    if not actual:
        raise TrajError("actual trajectory is empty")
    if budget is not None and budget < 0:
        raise TrajError("budget must be non-negative")

    expected_counts = Counter(expected)
    actual_counts = Counter(actual)
    matched = sum((expected_counts & actual_counts).values())
    precision = matched / len(actual)
    recall = matched / len(expected)
    f1 = 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)

    loops = sum(1 for i in range(1, len(actual)) if actual[i] == actual[i - 1])
    unknown = sorted(set(actual) - set(expected))

    result = {
        "exact_match": actual == expected,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "steps_expected": len(expected),
        "steps_actual": len(actual),
        "extra_steps": max(0, len(actual) - len(expected)),
        "missing_steps": max(0, len(expected) - len(actual)),
        "loops": loops,
        "unexpected_steps": unknown,
    }
    if budget is not None:
        result["budget"] = budget
        result["over_budget"] = len(actual) > budget
    result["clean"] = (result["exact_match"] and loops == 0
                       and not result.get("over_budget", False))
    return result


def parse_steps(text: str) -> list[str]:
    steps = [s.strip() for s in text.split(",") if s.strip()]
    if not steps:
        raise TrajError("trajectory is empty")
    return steps


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("eval")
    p.add_argument("--expected", required=True)
    p.add_argument("--actual", required=True)
    p.add_argument("--budget", type=int)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = evaluate(parse_steps(args.expected), parse_steps(args.actual),
                          args.budget)
    except TrajError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["clean"] else 1
    print(f"exact {result['exact_match']}  "
          f"P {result['precision']:.2f}  R {result['recall']:.2f}  "
          f"F1 {result['f1']:.2f}")
    print(f"steps {result['steps_actual']}/{result['steps_expected']}  "
          f"loops {result['loops']}  extra {result['extra_steps']}")
    if result["unexpected_steps"]:
        print(f"unexpected: {', '.join(result['unexpected_steps'])}")
    if result.get("over_budget"):
        print(f"over budget ({result['steps_actual']} > {result['budget']})")
    return 0 if result["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
