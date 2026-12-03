#!/usr/bin/env python3
"""GPU and accelerator arithmetic: roofline and occupancy.

Usage:
  gpu.py roofline --peak-tflops 20 --bandwidth-gbs 900 --intensity 5
  gpu.py roofline --peak-tflops 20 --bandwidth-gbs 900 --intensity 100
  gpu.py occupancy --active-warps 48 --max-warps 64

Achievable throughput = min(peak, bandwidth × intensity / 1000) in TFLOP/s, where
intensity is FLOP per byte and bandwidth is GB/s (÷1000 converts GFLOP to TFLOP).
Arithmetic intensity is FLOPs divided by bytes moved.
"""

from __future__ import annotations

import argparse
import json
import sys


class GpuError(ValueError):
    pass


def roofline(peak_tflops: float, bandwidth_gbs: float,
             intensity: float) -> dict:
    if peak_tflops <= 0 or bandwidth_gbs <= 0 or intensity < 0:
        raise GpuError("peak and bandwidth must be positive; intensity non-negative")
    memory_bound = bandwidth_gbs * intensity / 1000
    achievable = min(peak_tflops, memory_bound)
    return {"achievable_tflops": achievable,
            "peak_tflops": peak_tflops,
            "memory_tflops": memory_bound,
            "bound": "compute" if peak_tflops <= memory_bound else "memory",
            "intensity": intensity,
            "ridge_intensity": peak_tflops / (bandwidth_gbs / 1000)}


def occupancy(active_warps: int, max_warps: int) -> dict:
    if max_warps <= 0 or active_warps < 0:
        raise GpuError("max warps positive and active warps non-negative")
    if active_warps > max_warps:
        raise GpuError("active warps cannot exceed the maximum")
    return {"occupancy": active_warps / max_warps,
            "active_warps": active_warps, "max_warps": max_warps}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("roofline")
    p.add_argument("--peak-tflops", type=float, required=True)
    p.add_argument("--bandwidth-gbs", type=float, required=True)
    p.add_argument("--intensity", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("occupancy")
    p.add_argument("--active-warps", type=int, required=True)
    p.add_argument("--max-warps", type=int, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "roofline":
            result = roofline(args.peak_tflops, args.bandwidth_gbs, args.intensity)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['achievable_tflops']:.2f} TFLOP/s  "
                  f"({result['bound']}-bound)")
            return 0
        result = occupancy(args.active_warps, args.max_warps)
    except GpuError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"occupancy {result['occupancy']:.1%}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
