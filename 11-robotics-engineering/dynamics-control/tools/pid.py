#!/usr/bin/env python3
"""Discrete PID simulation on a first-order plant, with step metrics.

Usage:
  pid.py sim --k 2 --tau 0.5 --kp 4 --ki 2 --kd 0 --dt 0.01 --steps 2000
  pid.py sim --k 2 --tau 0.5 --kp 20 --ki 0 --kd 0.1 --limit 10

Plant: tau * dx/dt = -x + k*u. Reports overshoot, settling time (2% band),
steady-state error and peak input.
"""

from __future__ import annotations

import argparse
import json
import sys


class PidError(ValueError):
    pass


def simulate(k: float, tau: float, kp: float, ki: float, kd: float,
             dt: float, steps: int, setpoint: float = 1.0,
             limit: float | None = None) -> dict:
    if tau <= 0 or dt <= 0 or steps < 10:
        raise PidError("tau, dt must be positive and steps >= 10")
    x = 0.0
    integral = 0.0
    prev_error = setpoint - x
    peak_input = 0.0
    peak = 0.0
    settle_index = None
    for i in range(steps):
        error = setpoint - x
        integral += error * dt
        derivative = (error - prev_error) / dt
        u = kp * error + ki * integral + kd * derivative
        if limit is not None:
            u = max(-limit, min(limit, u))
        peak_input = max(peak_input, abs(u))
        x += dt * (-x + k * u) / tau
        prev_error = error
        peak = max(peak, x)
        if abs(error) > 0.02 * setpoint:
            settle_index = None
        elif settle_index is None:
            settle_index = i
    final = x
    overshoot = max(0.0, (peak - setpoint) / setpoint * 100)
    return {
        "final": final,
        "steady_state_error": setpoint - final,
        "overshoot_percent": overshoot,
        "settle_time": (settle_index * dt) if settle_index is not None else None,
        "peak_input": peak_input,
        "samples": steps,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("sim")
    p.add_argument("--k", type=float, required=True)
    p.add_argument("--tau", type=float, required=True)
    p.add_argument("--kp", type=float, default=0.0)
    p.add_argument("--ki", type=float, default=0.0)
    p.add_argument("--kd", type=float, default=0.0)
    p.add_argument("--dt", type=float, default=0.01)
    p.add_argument("--steps", type=int, default=2000)
    p.add_argument("--setpoint", type=float, default=1.0)
    p.add_argument("--limit", type=float)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = simulate(args.k, args.tau, args.kp, args.ki, args.kd,
                          args.dt, args.steps, args.setpoint, args.limit)
    except PidError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"final              {result['final']:.6f}")
    print(f"steady-state error {result['steady_state_error']:.6f}")
    print(f"overshoot          {result['overshoot_percent']:.2f}%")
    print(f"settle time        {result['settle_time']}")
    print(f"peak input         {result['peak_input']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
