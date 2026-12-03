#!/usr/bin/env python3
"""One-dimensional Kalman filter: predict/update with uncertainty.

Usage:
  kalman.py update --mean 0 --var 1 --z 1 --r 1
  kalman.py run --mean 0 --var 1 --z 1,1.2,0.8 --r 0.5 --q 0.01
  kalman.py run --mean 0 --var 1 --z 1,1.2 --r 0.5 --json

State and measurement are scalars; this is the 1D case that makes the arithmetic
visible before moving to matrices.
"""

from __future__ import annotations

import argparse
import json
import sys


class KalmanError(ValueError):
    pass


def step(mean: float, var: float, z: float, r: float, q: float = 0.0) -> dict:
    if var < 0 or r <= 0 or q < 0:
        raise KalmanError("var must be >= 0, r > 0, q >= 0")
    predicted_var = var + q
    gain = predicted_var / (predicted_var + r)
    updated_mean = mean + gain * (z - mean)
    updated_var = (1 - gain) * predicted_var
    return {"gain": gain, "mean": updated_mean, "var": updated_var}


def run(mean: float, var: float, measurements: list[float], r: float,
        q: float = 0.0) -> dict:
    if not measurements:
        raise KalmanError("provide at least one measurement")
    history = []
    for z in measurements:
        result = step(mean, var, z, r, q)
        mean, var = result["mean"], result["var"]
        history.append({"z": z, **result})
    return {"mean": mean, "var": var, "history": history}


def parse_list(text: str) -> list[float]:
    try:
        return [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise KalmanError(f"invalid measurement list {text!r}") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("update")
    p.add_argument("--mean", type=float, required=True)
    p.add_argument("--var", type=float, required=True)
    p.add_argument("--z", type=float, required=True)
    p.add_argument("--r", type=float, required=True)
    p.add_argument("--q", type=float, default=0.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("run")
    p.add_argument("--mean", type=float, required=True)
    p.add_argument("--var", type=float, required=True)
    p.add_argument("--z", required=True)
    p.add_argument("--r", type=float, required=True)
    p.add_argument("--q", type=float, default=0.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "update":
            result = step(args.mean, args.var, args.z, args.r, args.q)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"gain  {result['gain']:.4f}")
            print(f"mean  {result['mean']:.4f}")
            print(f"var   {result['var']:.4f}")
            return 0
        result = run(args.mean, args.var, parse_list(args.z), args.r, args.q)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"final mean  {result['mean']:.4f}")
        print(f"final var   {result['var']:.4f}")
        return 0
    except KalmanError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
