#!/usr/bin/env python3
"""PID tuning from a first-order-plus-dead-time model.

Usage:
  control.py zn --k 2 --tau 10 --dead 2 --mode pid
  control.py imc --k 2 --tau 10 --dead 2 --lambda 1 --mode pi

Ziegler-Nichols reaction curve:
  P:   Kc = tau/(K dead)
  PI:  Kc = 0.9 tau/(K dead), Ti = 3.3 dead
  PID: Kc = 1.2 tau/(K dead), Ti = 2 dead, Td = 0.5 dead
IMC:  Kc = tau/(K(lambda + dead)), Ti = tau, Td = dead/2 for PID.
"""

from __future__ import annotations

import argparse
import json
import sys


class ControlError(ValueError):
    pass


def zn(k: float, tau: float, dead: float, mode: str = "pid") -> dict:
    if k <= 0 or tau <= 0 or dead <= 0:
        raise ControlError("gain, time constant and dead time must be positive")
    if mode not in {"p", "pi", "pid"}:
        raise ControlError("mode must be p, pi or pid")
    base = tau / (k * dead)
    if mode == "p":
        kc, ti, td = base, None, None
    elif mode == "pi":
        kc, ti, td = 0.9 * base, 3.3 * dead, None
    else:
        kc, ti, td = 1.2 * base, 2 * dead, 0.5 * dead
    return {"kc": kc, "ti": ti, "td": td, "mode": mode,
            "model": {"k": k, "tau": tau, "dead": dead}}


def imc(k: float, tau: float, dead: float, lam: float,
        mode: str = "pi") -> dict:
    if k <= 0 or tau <= 0 or dead <= 0 or lam <= 0:
        raise ControlError("gain, times and lambda must be positive")
    if mode not in {"pi", "pid"}:
        raise ControlError("mode must be pi or pid")
    kc = tau / (k * (lam + dead))
    td = dead / 2 if mode == "pid" else None
    return {"kc": kc, "ti": tau, "td": td, "mode": mode, "lambda": lam,
            "model": {"k": k, "tau": tau, "dead": dead}}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("zn")
    p.add_argument("--k", type=float, required=True)
    p.add_argument("--tau", type=float, required=True)
    p.add_argument("--dead", type=float, required=True)
    p.add_argument("--mode", default="pid")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("imc")
    p.add_argument("--k", type=float, required=True)
    p.add_argument("--tau", type=float, required=True)
    p.add_argument("--dead", type=float, required=True)
    p.add_argument("--lambda", dest="lam", type=float, required=True)
    p.add_argument("--mode", default="pi")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "zn":
            result = zn(args.k, args.tau, args.dead, args.mode)
        else:
            result = imc(args.k, args.tau, args.dead, args.lam, args.mode)
    except ControlError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    ti = "—" if result["ti"] is None else f"{result['ti']:.3g}"
    td = "—" if result["td"] is None else f"{result['td']:.3g}"
    print(f"Kc {result['kc']:.4g}  Ti {ti}  Td {td}  ({result['mode']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
