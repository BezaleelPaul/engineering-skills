#!/usr/bin/env python3
"""Scalability and queueing: Amdahl, the Universal Scalability Law, M/M/1.

Usage:
  perf.py amdahl --parallel 0.9 --workers 8
  perf.py usl --serial 0.05 --contention 0.001 --workers 16
  perf.py queue --arrival 800 --service 1000

Amdahl: S(n) = 1 / ((1-p) + p/n).
USL:    C(n) = n / (1 + sigma(n-1) + kappa n(n-1)).
M/M/1:  rho = lambda/mu; W = 1/(mu-lambda); Lq = rho/(1-rho).
"""

from __future__ import annotations

import argparse
import json
import sys


class PerfError(ValueError):
    pass


def amdahl(parallel: float, workers: int) -> dict:
    if not 0 <= parallel <= 1:
        raise PerfError("parallel fraction must be in [0, 1]")
    if workers < 1:
        raise PerfError("workers must be at least 1")
    speedup = 1 / ((1 - parallel) + parallel / workers)
    return {"speedup": speedup, "parallel": parallel, "workers": workers,
            "limit": 1 / (1 - parallel) if parallel < 1 else float("inf")}


def usl(serial: float, contention: float, workers: int) -> dict:
    if serial < 0 or contention < 0:
        raise PerfError("serial and contention coefficients must be non-negative")
    if workers < 1:
        raise PerfError("workers must be at least 1")
    n = workers
    capacity = n / (1 + serial * (n - 1) + contention * n * (n - 1))
    return {"capacity": capacity, "workers": workers,
            "serial": serial, "contention": contention,
            "peak_workers": (int((1 - serial) / contention) + 1
                             if contention > 0 and contention < 1 else None)}


def queue(arrival: float, service: float) -> dict:
    if arrival < 0 or service <= 0:
        raise PerfError("arrival must be non-negative and service positive")
    if arrival >= service:
        raise PerfError("arrival rate must be below service rate (unstable queue)")
    rho = arrival / service
    wait = 1 / (service - arrival)
    return {"utilization": rho, "response_seconds": wait,
            "response_ms": wait * 1000, "queue_length": rho / (1 - rho),
            "arrival": arrival, "service": service}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("amdahl")
    p.add_argument("--parallel", type=float, required=True)
    p.add_argument("--workers", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("usl")
    p.add_argument("--serial", type=float, required=True)
    p.add_argument("--contention", type=float, required=True)
    p.add_argument("--workers", type=int, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("queue")
    p.add_argument("--arrival", type=float, required=True)
    p.add_argument("--service", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "amdahl":
            result = amdahl(args.parallel, args.workers)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"speedup {result['speedup']:.3f}x  "
                  f"(limit {result['limit']:.2f}x)")
            return 0
        if args.cmd == "usl":
            result = usl(args.serial, args.contention, args.workers)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"capacity {result['capacity']:.3f}x at n={result['workers']}")
            return 0
        result = queue(args.arrival, args.service)
    except PerfError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"utilization {result['utilization']:.2%}  "
          f"response {result['response_ms']:.3f} ms  "
          f"queue {result['queue_length']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
