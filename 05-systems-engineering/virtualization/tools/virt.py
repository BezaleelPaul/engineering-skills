#!/usr/bin/env python3
"""Virtualisation overhead: trap-and-emulate cost and shadow page tables.

Usage:
  virt.py overhead --exits 50000 --cost-us 2 --workload-ms 1000
  virt.py shadow --guest-gb 4 --page-kb 4 --pte-bytes 8 --levels 4
  virt.py shadow --guest-gb 64 --page-kb 4 --pte-bytes 8 --shared

Overhead is (exits/sec × exit cost) ÷ workload time. Shadow page-table memory is
approximate: entries ≈ guest pages × PTE bytes × levels, optionally shared.
"""

from __future__ import annotations

import argparse
import json
import sys


class VirtError(ValueError):
    pass


def overhead(exits: float, cost_us: float, workload_ms: float) -> dict:
    if exits < 0 or cost_us < 0 or workload_ms <= 0:
        raise VirtError("exits and cost must be non-negative; workload positive")
    exit_seconds = exits * cost_us * 1e-6
    workload_seconds = workload_ms * 1e-3
    fraction = exit_seconds / workload_seconds
    return {"overhead_percent": fraction * 100,
            "exit_seconds": exit_seconds,
            "workload_seconds": workload_seconds,
            "saturated": fraction > 1,
            "exits": exits, "cost_us": cost_us}


def shadow(guest_gb: float, page_kb: float = 4.0, pte_bytes: float = 8.0,
           levels: int = 4, shared: bool = False) -> dict:
    if guest_gb <= 0 or page_kb <= 0 or pte_bytes <= 0:
        raise VirtError("guest size, page size and PTE size must be positive")
    if levels < 1:
        raise VirtError("levels must be at least 1")
    guest_bytes = guest_gb * 1024 ** 3
    pages = guest_bytes / (page_kb * 1024)
    factor = 1 if shared else levels
    table_bytes = pages * pte_bytes * factor
    return {"pages": pages, "table_mib": table_bytes / 1024 ** 2,
            "table_gib": table_bytes / 1024 ** 3,
            "levels": levels, "shared": shared,
            "factor": factor, "guest_gb": guest_gb}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("overhead")
    p.add_argument("--exits", type=float, required=True)
    p.add_argument("--cost-us", type=float, required=True)
    p.add_argument("--workload-ms", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("shadow")
    p.add_argument("--guest-gb", type=float, required=True)
    p.add_argument("--page-kb", type=float, default=4.0)
    p.add_argument("--pte-bytes", type=float, default=8.0)
    p.add_argument("--levels", type=int, default=4)
    p.add_argument("--shared", action="store_true")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "overhead":
            result = overhead(args.exits, args.cost_us, args.workload_ms)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"overhead {result['overhead_percent']:.2f}%"
                  + ("  SATURATED" if result["saturated"] else ""))
            return 0
        result = shadow(args.guest_gb, args.page_kb, args.pte_bytes,
                        args.levels, args.shared)
    except VirtError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"shadow tables {result['table_mib']:.1f} MiB for "
          f"{result['guest_gb']:g} GB guest")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
