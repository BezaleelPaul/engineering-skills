#!/usr/bin/env python3
"""Container resource arithmetic: CPU quota, memory headroom and PID limits.

Usage:
  cgroup.py cpu --quota 50000 --period 100000 --host-cpus 4
  cgroup.py memory --limit-mb 512 --usage-mb 600
  cgroup.py pids --limit 100 --current 87

Quota and period are microseconds: cpus = quota/period. A container at 100% of
one CPU with quota 50000 and period 100000 is throttled at half a core.
"""

from __future__ import annotations

import argparse
import json
import sys


class CgroupError(ValueError):
    pass


def cpu(quota: int, period: int, host_cpus: int = 1) -> dict:
    if quota <= 0 or period <= 0:
        raise CgroupError("quota and period must be positive")
    if host_cpus < 1:
        raise CgroupError("host CPUs must be at least 1")
    cpus = quota / period
    percent_one = 100 * cpus
    return {"cpus": cpus, "percent_of_one_cpu": percent_one,
            "percent_of_host": percent_one / host_cpus,
            "quota": quota, "period": period,
            "throttled": cpus < 1}


def memory(limit_mb: float, usage_mb: float) -> dict:
    if limit_mb <= 0 or usage_mb < 0:
        raise CgroupError("limit must be positive and usage non-negative")
    used = usage_mb / limit_mb
    return {"usage_percent": used * 100, "headroom_mb": limit_mb - usage_mb,
            "over_limit": usage_mb >= limit_mb,
            "near_limit": used >= 0.9, "limit_mb": limit_mb,
            "usage_mb": usage_mb}


def pids(limit: int, current: int) -> dict:
    if limit < 1 or current < 0:
        raise CgroupError("limit must be positive and current non-negative")
    return {"usage_percent": 100 * current / limit,
            "headroom": limit - current,
            "exhausted": current >= limit,
            "near_limit": current >= 0.9 * limit,
            "limit": limit, "current": current}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("cpu")
    p.add_argument("--quota", type=int, required=True)
    p.add_argument("--period", type=int, required=True)
    p.add_argument("--host-cpus", type=int, default=1)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("memory")
    p.add_argument("--limit-mb", type=float, required=True)
    p.add_argument("--usage-mb", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("pids")
    p.add_argument("--limit", type=int, required=True)
    p.add_argument("--current", type=int, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "cpu":
            result = cpu(args.quota, args.period, args.host_cpus)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"{result['cpus']:.3f} CPU  "
                  f"({result['percent_of_host']:.2f}% of host)"
                  + ("  THROTTLED" if result["throttled"] else ""))
            return 0
        if args.cmd == "pids":
            result = pids(args.limit, args.current)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"pids {result['current']}/{result['limit']}  "
                  f"headroom {result['headroom']}"
                  + ("  EXHAUSTED" if result["exhausted"] else ""))
            return 0
        result = memory(args.limit_mb, args.usage_mb)
    except CgroupError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"memory {result['usage_percent']:.1f}%  "
          f"headroom {result['headroom_mb']:.0f} MB"
          + ("  OOM" if result["over_limit"] else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
