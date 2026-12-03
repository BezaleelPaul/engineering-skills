#!/usr/bin/env python3
"""Kernel module unwind check: releases must mirror acquires in reverse order.

Usage:
  module.py check --init "alloc,lock,register" --exit "deregister,unlock,free"
  module.py check --init "alloc,lock" --exit "free,unlock"
  module.py check --init "alloc,map,register" --exit "deregister,unmap,free" --json

Each acquire has a matching release (alloc/free, lock/unlock, register/deregister,
get/put, open/close, map/unmap). The exit path must release in reverse order of
acquisition, so a failure at any step can unwind the prefix.
"""

from __future__ import annotations

import argparse
import json
import sys

PAIRS = {
    "alloc": "free",
    "lock": "unlock",
    "register": "deregister",
    "get": "put",
    "open": "close",
    "map": "unmap",
    "enable": "disable",
    "start": "stop",
}
REVERSE = {v: k for k, v in PAIRS.items()}


class ModuleError(ValueError):
    pass


def parse_steps(text: str) -> list[str]:
    return [s.strip().lower() for s in text.split(",") if s.strip()]


def check(init: list[str], exit_steps: list[str]) -> dict:
    if not init:
        raise ModuleError("init list is empty")
    if not exit_steps:
        raise ModuleError("exit list is empty")

    errors = []
    seen = set()
    for step in init:
        if step in seen:
            errors.append(f"duplicate acquire {step!r}")
        seen.add(step)
        if step not in PAIRS:
            errors.append(f"unknown acquire {step!r}; known: {sorted(PAIRS)}")

    expected = [PAIRS.get(step, f"release({step})") for step in reversed(init)]
    for i, want in enumerate(expected):
        if i >= len(exit_steps):
            errors.append(f"missing release {want!r} for {init[-1 - i]!r}")
        elif exit_steps[i] != want:
            errors.append(
                f"position {i + 1}: expected {want!r}, found {exit_steps[i]!r}")
    for extra in exit_steps[len(expected):]:
        errors.append(f"unexpected release {extra!r}")

    return {"valid": not errors, "expected_exit": expected,
            "actual_exit": exit_steps, "errors": errors,
            "acquires": len(init)}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("--init", required=True)
    p.add_argument("--exit", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = check(parse_steps(args.init), parse_steps(args.exit))
    except ModuleError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["valid"] else 1
    if result["valid"]:
        print(f"valid unwind  {' <- '.join(result['expected_exit'])}")
        return 0
    print("INVALID unwind")
    for error in result["errors"]:
        print(f"  - {error}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
