#!/usr/bin/env python3
"""Storage-engine arithmetic: B-tree height, LSM amplification, Bloom filter.

Usage:
  store.py btree --rows 1000000000 --fanout 100
  store.py lsm --rows 1000000000 --level-size 1000000 --fanout 10
  store.py bloom --items 1000000 --bits-per-item 10
  store.py bloom --items 1000000 --bits 10000000 --hashes 4

B-tree reads = ceil(log_f N) + 1 levels from root to leaf.
LSM with size ratio T: levels L = ceil(log_T(N/level_size)) + 1, worst-case read
amplification L, write amplification about T*L/2.
Bloom false-positive rate = (1 - e^(-k n / m))^k, optimal k = (m/n) ln 2.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class StoreError(ValueError):
    pass


def btree(rows: int, fanout: int) -> dict:
    if rows < 1 or fanout < 2:
        raise StoreError("rows must be >= 1 and fanout >= 2")
    levels = math.ceil(math.log(rows, fanout))
    reads = levels + 1
    return {"rows": rows, "fanout": fanout, "levels": levels, "reads": reads,
            "capacity": fanout ** (reads - 1)}


def lsm(rows: int, level_size: int, fanout: int) -> dict:
    if rows < 1 or level_size < 1 or fanout < 2:
        raise StoreError("rows and level_size must be >= 1, fanout >= 2")
    if rows <= level_size:
        levels = 1
    else:
        levels = math.ceil(math.log(rows / level_size, fanout)) + 1
    read_amp = levels
    write_amp = fanout * levels / 2
    return {"rows": rows, "level_size": level_size, "fanout": fanout,
            "levels": levels, "read_amplification": read_amp,
            "write_amplification": write_amp}


def bloom(items: int, bits: int | None = None, bits_per_item: float = 10.0,
          hashes: int | None = None) -> dict:
    if items < 1:
        raise StoreError("items must be >= 1")
    m = bits if bits is not None else items * bits_per_item
    if m <= 0:
        raise StoreError("bit count must be positive")
    k_opt = (m / items) * math.log(2)
    k = hashes if hashes is not None else k_opt
    if k <= 0:
        raise StoreError("hash count must be positive")
    fpr = (1 - math.exp(-k * items / m)) ** k
    return {"items": items, "bits": m, "bits_per_item": m / items,
            "hashes": k, "optimal_hashes": k_opt, "false_positive_rate": fpr}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("btree")
    p.add_argument("--rows", type=int, required=True)
    p.add_argument("--fanout", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("lsm")
    p.add_argument("--rows", type=int, required=True)
    p.add_argument("--level-size", type=int, required=True)
    p.add_argument("--fanout", type=int, default=10)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("bloom")
    p.add_argument("--items", type=int, required=True)
    p.add_argument("--bits", type=int)
    p.add_argument("--bits-per-item", type=float, default=10.0)
    p.add_argument("--hashes", type=int)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "btree":
            result = btree(args.rows, args.fanout)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"levels {result['levels']}  reads {result['reads']}")
            return 0
        if args.cmd == "lsm":
            result = lsm(args.rows, args.level_size, args.fanout)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"levels {result['levels']}  read amp "
                  f"{result['read_amplification']}  write amp "
                  f"{result['write_amplification']:.1f}")
            return 0
        result = bloom(args.items, args.bits, args.bits_per_item, args.hashes)
    except StoreError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"false positive rate {result['false_positive_rate']:.4%}  "
          f"k {result['hashes']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
