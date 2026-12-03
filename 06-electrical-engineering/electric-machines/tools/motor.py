#!/usr/bin/env python3
"""Electric machine checks: power balance, torque and drive sizing.

Usage:
  motor.py dc --voltage 48 --current 10 --speed 3000 --torque 0.15
  motor.py torque --power 500 --speed 1500
  motor.py sizing --load-torque 2.0 --load-speed 300 --gear 10 --efficiency 0.8

Units: V, A, rpm, N m, W. Speed is converted to rad/s internally.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class MotorError(ValueError):
    pass


def rpm_to_rad(speed_rpm: float) -> float:
    return speed_rpm * 2 * math.pi / 60


def dc_balance(voltage: float, current: float, speed_rpm: float, torque: float) -> dict:
    if min(voltage, current, speed_rpm) <= 0 or torque < 0:
        raise MotorError("voltage, current and speed must be positive")
    p_in = voltage * current
    p_out = torque * rpm_to_rad(speed_rpm)
    efficiency = p_out / p_in if p_in else 0.0
    return {"p_in": p_in, "p_out": p_out, "losses": p_in - p_out,
            "efficiency": efficiency, "speed_rad_s": rpm_to_rad(speed_rpm)}


def torque_from_power(power_w: float, speed_rpm: float) -> dict:
    if power_w <= 0 or speed_rpm <= 0:
        raise MotorError("power and speed must be positive")
    return {"torque": power_w / rpm_to_rad(speed_rpm),
            "speed_rad_s": rpm_to_rad(speed_rpm)}


def sizing(load_torque: float, load_speed: float, gear: float,
           efficiency: float = 1.0) -> dict:
    if min(load_torque, load_speed) <= 0 or gear <= 0:
        raise MotorError("load torque, speed and gear ratio must be positive")
    if not 0 < efficiency <= 1:
        raise MotorError("efficiency must be in (0, 1]")
    motor_speed = load_speed * gear
    motor_torque = load_torque / (gear * efficiency)
    power = motor_torque * rpm_to_rad(motor_speed)
    return {"motor_speed_rpm": motor_speed, "motor_torque": motor_torque,
            "motor_power": power, "load_power": load_torque * rpm_to_rad(load_speed),
            "efficiency": efficiency}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("dc")
    p.add_argument("--voltage", type=float, required=True)
    p.add_argument("--current", type=float, required=True)
    p.add_argument("--speed", type=float, required=True)
    p.add_argument("--torque", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("torque")
    p.add_argument("--power", type=float, required=True)
    p.add_argument("--speed", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("sizing")
    p.add_argument("--load-torque", dest="load_torque", type=float, required=True)
    p.add_argument("--load-speed", dest="load_speed", type=float, required=True)
    p.add_argument("--gear", type=float, required=True)
    p.add_argument("--efficiency", type=float, default=1.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "dc":
            result = dc_balance(args.voltage, args.current, args.speed, args.torque)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"input     {result['p_in']:.2f} W")
            print(f"output    {result['p_out']:.2f} W")
            print(f"losses    {result['losses']:.2f} W")
            print(f"efficiency {result['efficiency'] * 100:.2f}%")
            return 0
        if args.cmd == "torque":
            result = torque_from_power(args.power, args.speed)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"torque  {result['torque']:.4f} N m")
            return 0
        result = sizing(args.load_torque, args.load_speed, args.gear, args.efficiency)
        if args.json:
            print(json.dumps(result, indent=2))
            return 0
        print(f"motor speed   {result['motor_speed_rpm']:.1f} rpm")
        print(f"motor torque  {result['motor_torque']:.4f} N m")
        print(f"motor power   {result['motor_power']:.2f} W")
        return 0
    except MotorError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
