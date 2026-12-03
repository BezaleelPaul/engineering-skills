#!/usr/bin/env python3
"""Device-driver arithmetic: register bitfields and ring-buffer occupancy.

Usage:
  driver.py field --value 0x1234 --offset 4 --width 3
  driver.py set --value 0x1234 --offset 4 --width 3 --field-value 5
  driver.py ring --capacity 1024 --head 1100 --tail 100

Bitfields: extract (value >> offset) & ((1 << width) - 1); set replaces the field
without touching its neighbours. The ring uses monotonic head/tail counters, so
occupancy is head − tail with wraparound avoided by the driver.
"""

from __future__ import annotations

import argparse
import json
import sys


class DriverError(ValueError):
    pass


def parse_int(text: str) -> int:
    try:
        return int(text, 0)
    except ValueError as exc:
        raise DriverError(f"invalid integer {text!r}") from exc


def field(value: int, offset: int, width: int) -> dict:
    if offset < 0 or width < 1:
        raise DriverError("offset must be non-negative and width at least 1")
    if value < 0:
        raise DriverError("value must be non-negative")
    if offset + width > 64:
        raise DriverError("field exceeds a 64-bit register")
    mask = ((1 << width) - 1) << offset
    extracted = (value & mask) >> offset
    return {"field": extracted, "mask": mask, "value": value,
            "offset": offset, "width": width}


def set_field(value: int, offset: int, width: int, field_value: int) -> dict:
    if field_value < 0 or field_value >= (1 << width):
        raise DriverError(f"field value must fit in {width} bit(s)")
    info = field(value, offset, width)
    result = (value & ~info["mask"]) | (field_value << offset)
    return {"value": result, "previous": value, "field": field_value,
            "offset": offset, "width": width}


def ring(capacity: int, head: int, tail: int) -> dict:
    if capacity <= 0:
        raise DriverError("capacity must be positive")
    if head < 0 or tail < 0:
        raise DriverError("counters must be non-negative")
    if head < tail:
        raise DriverError("head must be >= tail for monotonic counters")
    occupancy = head - tail
    if occupancy > capacity:
        raise DriverError("occupancy exceeds capacity; counters are inconsistent")
    return {"occupancy": occupancy, "free": capacity - occupancy,
            "full": occupancy == capacity, "empty": occupancy == 0,
            "capacity": capacity}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("field")
    p.add_argument("--value", required=True)
    p.add_argument("--offset", type=int, required=True)
    p.add_argument("--width", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("set")
    p.add_argument("--value", required=True)
    p.add_argument("--offset", type=int, required=True)
    p.add_argument("--width", type=int, required=True)
    p.add_argument("--field-value", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("ring")
    p.add_argument("--capacity", type=int, required=True)
    p.add_argument("--head", type=int, required=True)
    p.add_argument("--tail", type=int, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "field":
            result = field(parse_int(args.value), args.offset, args.width)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"field {result['field']}  mask 0x{result['mask']:x}")
            return 0
        if args.cmd == "set":
            result = set_field(parse_int(args.value), args.offset, args.width,
                               args.field_value)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"0x{result['previous']:x} -> 0x{result['value']:x}")
            return 0
        result = ring(args.capacity, args.head, args.tail)
    except DriverError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"occupancy {result['occupancy']}/{result['capacity']}  "
          f"free {result['free']}"
          + ("  FULL" if result["full"] else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
