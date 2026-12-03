#!/usr/bin/env python3
"""IPv4 subnet arithmetic and VLSM planning.

Usage:
  subnet.py info 192.168.1.10/24
  subnet.py overlap 10.0.0.0/24 10.0.1.0/24
  subnet.py split 192.168.0.0/24 --parts 4
  subnet.py plan 10.0.0.0/24 --hosts 100,50,20

Uses the standard library's `ipaddress`; the value added here is the reporting
and the size-first allocation, not a re-implementation of bit math.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import math
import sys


class SubnetError(ValueError):
    pass


def _net(cidr: str) -> ipaddress.IPv4Network:
    try:
        return ipaddress.ip_network(cidr, strict=False)
    except ValueError as exc:
        raise SubnetError(f"invalid IPv4 network {cidr!r}: {exc}") from exc


def info(cidr: str) -> dict:
    net = _net(cidr)
    hosts = list(net.hosts())
    return {
        "cidr": str(net),
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "netmask": str(net.netmask),
        "prefix": net.prefixlen,
        "usable": len(hosts),
        "first": str(hosts[0]) if hosts else None,
        "last": str(hosts[-1]) if hosts else None,
        "private": net.is_private,
        "total_addresses": net.num_addresses,
    }


def overlap(a: str, b: str) -> bool:
    return _net(a).overlaps(_net(b))


def split(cidr: str, parts: int) -> list[str]:
    net = _net(cidr)
    if parts < 1:
        raise SubnetError("parts must be at least 1")
    if parts & (parts - 1):
        raise SubnetError("parts must be a power of two")
    new_prefix = net.prefixlen + int(math.log2(parts))
    if new_prefix > 32:
        raise SubnetError(f"cannot split {net} into {parts} parts")
    return [str(sub) for sub in net.subnets(new_prefix=new_prefix)]


def _prefix_for_hosts(hosts: int) -> int:
    if hosts < 1:
        raise SubnetError("host count must be at least 1")
    # network + broadcast + hosts
    bits = (hosts + 2 - 1).bit_length()
    return 32 - bits


def plan(base: str, host_counts: list[int]) -> dict:
    root = _net(base)
    allocated = []
    cursor = int(root.network_address)
    remaining = sorted(host_counts, reverse=True)
    for hosts in remaining:
        prefix = _prefix_for_hosts(hosts)
        if prefix < root.prefixlen:
            raise SubnetError(f"/{prefix} for {hosts} hosts does not fit in {root}")
        candidate = ipaddress.ip_network(f"{ipaddress.IPv4Address(cursor)}/{prefix}")
        if not candidate.subnet_of(root):
            raise SubnetError(
                f"out of space in {root}: cannot fit {hosts} hosts "
                f"(needed /{prefix} at {candidate})")
        allocated.append({
            "hosts_requested": hosts,
            "cidr": str(candidate),
            "usable": len(list(candidate.hosts())),
        })
        cursor = int(candidate.broadcast_address) + 1
    for i, left in enumerate(allocated):
        for right in allocated[i + 1:]:
            if ipaddress.ip_network(left["cidr"]).overlaps(ipaddress.ip_network(right["cidr"])):
                raise SubnetError("internal error: overlapping allocation")
    return {"base": str(root), "allocations": allocated}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("info")
    p.add_argument("cidr")

    p = sub.add_parser("overlap")
    p.add_argument("a")
    p.add_argument("b")

    p = sub.add_parser("split")
    p.add_argument("cidr")
    p.add_argument("--parts", type=int, required=True)

    p = sub.add_parser("plan")
    p.add_argument("base")
    p.add_argument("--hosts", required=True, help="comma-separated host counts")

    p = sub.add_parser("json")
    p.add_argument("cidr")

    args = parser.parse_args(argv)
    try:
        if args.cmd == "info":
            data = info(args.cidr)
            for key, value in data.items():
                print(f"{key:16} {value}")
            return 0
        if args.cmd == "json":
            print(json.dumps(info(args.cidr), indent=2))
            return 0
        if args.cmd == "overlap":
            result = overlap(args.a, args.b)
            print("OVERLAP" if result else "DISJOINT")
            return 0 if not result else 1
        if args.cmd == "split":
            for cidr in split(args.cidr, args.parts):
                print(cidr)
            return 0
        counts = [int(x) for x in args.hosts.split(",") if x.strip()]
        data = plan(args.base, counts)
        for row in data["allocations"]:
            print(f"{row['cidr']:20} requested {row['hosts_requested']:4} "
                  f"usable {row['usable']}")
        return 0
    except (SubnetError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
