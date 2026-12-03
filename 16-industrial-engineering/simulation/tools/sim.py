#!/usr/bin/env python3
"""Discrete-event simulation of a single-server queue, checked against M/M/1.

Usage:
  sim.py queue --arrival 0.8 --service 1.0 --customers 50000 --seed 1
  sim.py queue --arrival 0.8 --service 1.0 --customers 50000 --json

Arrivals and service times are exponential with the given rates. The simulator
reports mean wait, utilisation and peak queue, and the M/M/1 closed form for the
same parameters, so the implementation can be validated against theory before it
is trusted on a model with no closed form.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from collections import deque


class SimError(ValueError):
    pass


def queue(arrival: float, service: float, customers: int = 50000,
          seed: int = 1) -> dict:
    if arrival <= 0 or service <= 0:
        raise SimError("arrival and service rates must be positive")
    if arrival >= service:
        raise SimError("arrival rate must be below service rate (unstable)")
    if customers < 1:
        raise SimError("customers must be at least 1")

    rng = random.Random(seed)
    clock = 0.0
    departure = 0.0
    total_wait = 0.0
    busy = 0.0
    max_in_system = 0
    in_system: deque[float] = deque()

    for _ in range(customers):
        clock += rng.expovariate(arrival)
        while in_system and in_system[0] <= clock:
            in_system.popleft()
        start = max(clock, departure)
        total_wait += start - clock
        service_time = rng.expovariate(service)
        busy += service_time
        departure = start + service_time
        in_system.append(departure)
        max_in_system = max(max_in_system, len(in_system))

    utilisation = busy / departure if departure > 0 else 0.0
    rho = arrival / service
    return {
        "mean_wait": total_wait / customers,
        "utilisation": utilisation,
        "max_in_system": max_in_system,
        "customers": customers,
        "seed": seed,
        "theory_wait": rho / (service - arrival),
        "theory_response": 1 / (service - arrival),
        "theory_queue_length": rho / (1 - rho),
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("queue")
    p.add_argument("--arrival", type=float, required=True)
    p.add_argument("--service", type=float, required=True)
    p.add_argument("--customers", type=int, default=50000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = queue(args.arrival, args.service, args.customers, args.seed)
    except SimError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"sim wait {result['mean_wait']:.4f}  "
          f"theory {result['theory_wait']:.4f}  "
          f"util {result['utilisation']:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
