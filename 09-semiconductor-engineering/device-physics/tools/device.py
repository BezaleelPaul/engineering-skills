#!/usr/bin/env python3
"""MOSFET operating point: square-law drain current and transconductance.

Usage:
  device.py mos --vgs 2 --vth 0.5 --k 1e-3 --vds 1
  device.py mos --vgs 1.0 --vth 0.5 --k 1e-3 --vds 0.2
  device.py subthreshold --n 1.3

k is the transconductance parameter (A/V²). Saturation: Id = 0.5 k (Vgs−Vth)²
(1 + λVds). Linear: Id = k((Vov)Vds − Vds²/2). Subthreshold swing at 300 K is
about 60 mV/dec times the ideality factor.
"""

from __future__ import annotations

import argparse
import json
import sys


class DeviceError(ValueError):
    pass


def mos(vgs: float, vth: float, k: float, vds: float,
        lam: float = 0.0) -> dict:
    if k <= 0:
        raise DeviceError("k must be positive")
    if lam < 0:
        raise DeviceError("channel-length modulation must be non-negative")
    vov = vgs - vth
    if vov <= 0:
        return {"id": 0.0, "region": "cutoff", "vov": vov, "gm": 0.0}
    if vds < vov:
        current = k * (vov * vds - vds ** 2 / 2)
        region, gm = "linear", k * vds
    else:
        current = 0.5 * k * vov ** 2 * (1 + lam * vds)
        region, gm = "saturation", k * vov
    return {"id": current, "region": region, "vov": vov,
            "gm": gm, "vds": vds, "vgs": vgs}


def subthreshold(n: float, temp_c: float = 27.0) -> dict:
    if n < 1:
        raise DeviceError("ideality factor must be at least 1")
    t_k = temp_c + 273.15
    if t_k <= 0:
        raise DeviceError("temperature must be above absolute zero")
    thermal = 0.05916 * t_k / 300.0
    swing_mv = n * thermal * 1000
    return {"swing_mv_per_decade": swing_mv, "n": n, "temp_c": temp_c}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("mos")
    p.add_argument("--vgs", type=float, required=True)
    p.add_argument("--vth", type=float, required=True)
    p.add_argument("--k", type=float, required=True)
    p.add_argument("--vds", type=float, required=True)
    p.add_argument("--lambda", dest="lam", type=float, default=0.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("subthreshold")
    p.add_argument("--n", type=float, required=True)
    p.add_argument("--temp-c", type=float, default=27.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "mos":
            result = mos(args.vgs, args.vth, args.k, args.vds, args.lam)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"Id {result['id']:.3e} A  {result['region']}  "
                  f"gm {result['gm']:.3e} S")
            return 0
        result = subthreshold(args.n, args.temp_c)
    except DeviceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"subthreshold swing {result['swing_mv_per_decade']:.1f} mV/dec")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
