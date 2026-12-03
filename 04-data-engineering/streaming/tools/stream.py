#!/usr/bin/env python3
"""Streaming arithmetic: watermarks, lateness, window assignment and consumer lag.

Usage:
  stream.py watermark --max-event-time 100 --allowed-lateness 5
  stream.py late --event-time 90 --watermark 95
  stream.py window --timestamp 17 --size 10 --slide 5
  stream.py lag --produced 10000 --consumed 9500 --rate 100

Watermark = max event time seen − allowed lateness. An event is late when its
event time is below the current watermark. A sliding window [start, start+size)
contains a timestamp when start <= ts < start+size.
"""

from __future__ import annotations

import argparse
import json
import sys


class StreamError(ValueError):
    pass


def watermark(max_event_time: float, allowed_lateness: float) -> dict:
    if allowed_lateness < 0:
        raise StreamError("allowed lateness must be non-negative")
    return {"watermark": max_event_time - allowed_lateness,
            "max_event_time": max_event_time,
            "allowed_lateness": allowed_lateness}


def late(event_time: float, current_watermark: float) -> dict:
    return {"late": event_time < current_watermark,
            "event_time": event_time, "watermark": current_watermark,
            "seconds_late": max(0.0, current_watermark - event_time)}


def windows(timestamp: float, size: float, slide: float) -> dict:
    if size <= 0 or slide <= 0:
        raise StreamError("window size and slide must be positive")
    # Last window start at or before ts, then walk back while start+size > ts.
    last_start = (timestamp // slide) * slide
    starts = []
    start = last_start
    while start + size > timestamp and start >= 0:
        starts.append(start)
        start -= slide
    starts = sorted(s for s in starts if s <= timestamp < s + size)
    if not starts:
        raise StreamError("timestamp does not fall in any window")
    return {"windows": [[s, s + size] for s in starts],
            "count": len(starts), "size": size, "slide": slide}


def lag(produced: float, consumed: float, rate: float | None = None) -> dict:
    if produced < 0 or consumed < 0:
        raise StreamError("counts must be non-negative")
    pending = produced - consumed
    result = {"lag": pending, "produced": produced, "consumed": consumed}
    if rate is not None:
        if rate <= 0:
            raise StreamError("rate must be positive")
        result["drain_seconds"] = max(0.0, pending / rate)
    return result


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("watermark")
    p.add_argument("--max-event-time", type=float, required=True)
    p.add_argument("--allowed-lateness", type=float, default=0.0)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("late")
    p.add_argument("--event-time", type=float, required=True)
    p.add_argument("--watermark", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("window")
    p.add_argument("--timestamp", type=float, required=True)
    p.add_argument("--size", type=float, required=True)
    p.add_argument("--slide", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("lag")
    p.add_argument("--produced", type=float, required=True)
    p.add_argument("--consumed", type=float, required=True)
    p.add_argument("--rate", type=float)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "watermark":
            result = watermark(args.max_event_time, args.allowed_lateness)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"watermark {result['watermark']:g}")
            return 0
        if args.cmd == "late":
            result = late(args.event_time, args.watermark)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print("late" if result["late"] else "on time")
            return 0
        if args.cmd == "lag":
            result = lag(args.produced, args.consumed, args.rate)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"lag {result['lag']:g}" +
                  (f"  drain {result['drain_seconds']:.1f}s"
                   if "drain_seconds" in result else ""))
            return 0
        result = windows(args.timestamp, args.size, args.slide)
    except StreamError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print("windows " + ", ".join(f"[{a:g},{b:g})" for a, b in result["windows"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
