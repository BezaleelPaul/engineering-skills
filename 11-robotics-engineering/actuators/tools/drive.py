#!/usr/bin/env python3
"""Drive sizing: joint torque, reflected inertia, RMS torque and power.

Usage:
  drive.py torque --force 200 --radius 0.05 --gear 10 --efficiency 0.9
  drive.py reflect --inertia 0.02 --gear 10
  drive.py rms --torque 4,2,1 --time 1,3,2
  drive.py power --torque 12 --speed 150

Torque in N·m, force in N, radius in m, inertia in kg·m², speed in rad/s.
RMS torque uses a duty cycle of (torque, duration) pairs; it is the thermal
equivalent and is what the motor is actually sized for.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class DriveError(ValueError):
    pass


def torque(force: float, radius: float, gear: float = 1.0,
           efficiency: float = 1.0) -> dict:
    if force < 0 or radius <= 0:
        raise DriveError("force must be non-negative and radius positive")
    if gear <= 0 or not 0 < efficiency <= 1:
        raise DriveError("gear must be positive and efficiency in (0, 1]")
    joint = force * radius
    motor = joint / (gear * efficiency)
    return {"joint_torque": joint, "motor_torque": motor, "gear": gear,
            "efficiency": efficiency}


def reflect(inertia: float, gear: float) -> dict:
    if inertia < 0 or gear <= 0:
        raise DriveError("inertia must be non-negative and gear positive")
    return {"reflected_inertia": inertia / gear ** 2, "gear": gear,
            "load_inertia": inertia}


def rms(torques: list[float], times: list[float]) -> dict:
    if not torques or len(torques) != len(times):
        raise DriveError("torque and time lists must be non-empty and equal length")
    if any(t <= 0 for t in times):
        raise DriveError("durations must be positive")
    total_time = sum(times)
    mean_square = sum(t * t * dt for t, dt in zip(torques, times)) / total_time
    return {"rms_torque": math.sqrt(mean_square), "total_time": total_time,
            "peak_torque": max(abs(t) for t in torques)}


def power(torque_nm: float, speed: float) -> dict:
    if torque_nm < 0 or speed < 0:
        raise DriveError("torque and speed must be non-negative")
    return {"power": torque_nm * speed, "torque": torque_nm, "speed": speed}


def parse_floats(text: str) -> list[float]:
    try:
        return [float(x) for x in text.split(",") if x.strip()]
    except ValueError as exc:
        raise DriveError(f"invalid list {text!r}") from exc


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("torque")
    p.add_argument("--force", type=float, required=True)
    p.add_argument("--radius", type=float, required=True)
    p.add_argument("--gear", type=float, default=1.0)
    p.add_argument("--efficiency", type=float, default=1.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("reflect")
    p.add_argument("--inertia", type=float, required=True)
    p.add_argument("--gear", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("rms")
    p.add_argument("--torque", required=True)
    p.add_argument("--time", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("power")
    p.add_argument("--torque", type=float, required=True)
    p.add_argument("--speed", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "torque":
            result = torque(args.force, args.radius, args.gear, args.efficiency)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"joint torque {result['joint_torque']:.3f} N·m")
            print(f"motor torque {result['motor_torque']:.3f} N·m")
            return 0
        if args.cmd == "reflect":
            result = reflect(args.inertia, args.gear)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"reflected inertia {result['reflected_inertia']:.6f} kg·m²")
            return 0
        if args.cmd == "power":
            result = power(args.torque, args.speed)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"power {result['power']:.1f} W")
            return 0
        result = rms(parse_floats(args.torque), parse_floats(args.time))
    except DriveError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"RMS torque {result['rms_torque']:.3f} N·m  "
          f"peak {result['peak_torque']:.3f} N·m  "
          f"cycle {result['total_time']:.2f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
