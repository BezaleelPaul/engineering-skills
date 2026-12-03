#!/usr/bin/env python3
"""Audit a systemd service unit for common and security mistakes.

Usage:
  systemd_unit.py audit path/to/unit.service [--json]

Checks required keys, restart behaviour, privilege and hardening directives.
Exit 1 if any error-level finding is present.

This is a static audit of the unit file, not a substitute for `systemd-analyze
verify` or testing the service.
"""

from __future__ import annotations

import argparse
import configparser
import json
import sys
from pathlib import Path

HARDENING = (
    "NoNewPrivileges", "ProtectSystem", "ProtectHome", "PrivateTmp",
    "PrivateDevices", "ReadOnlyPaths", "ProtectKernelTunables",
    "RestrictAddressFamilies", "CapabilityBoundingSet", "MemoryDenyWriteExecute",
)


class UnitError(ValueError):
    pass


def parse(path: Path) -> configparser.ConfigParser:
    parser = configparser.ConfigParser(strict=False, interpolation=None)
    try:
        parser.read_string(path.read_text(encoding="utf-8"), source=str(path))
    except (OSError, configparser.Error) as exc:
        raise UnitError(f"cannot parse {path}: {exc}") from exc
    return parser


def audit(path: Path) -> dict:
    parser = parse(path)
    findings: list[dict] = []

    def add(level: str, key: str, message: str) -> None:
        findings.append({"level": level, "key": key, "message": message})

    if not parser.has_section("Service"):
        add("error", "[Service]", "missing [Service] section")
    service = dict(parser.items("Service")) if parser.has_section("Service") else {}
    unit = dict(parser.items("Unit")) if parser.has_section("Unit") else {}

    service_type = service.get("type", "simple")
    if service_type in {"simple", "exec", "forking", "notify", "idle"}:
        if not service.get("execstart"):
            add("error", "ExecStart", f"required for Type={service_type}")
    if service.get("execstart", "").strip() in {"", "/bin/true"}:
        add("warning", "ExecStart", "service does nothing")

    restart = service.get("restart", "").lower()
    if restart in {"always", "on-failure"} and not service.get("restartsec"):
        add("warning", "RestartSec", f"Restart={restart} without RestartSec can spin")
    if restart in {"always", "on-failure"} and not service.get("startlimitburst"):
        add("info", "StartLimitBurst", "consider a start rate limit for restart loops")

    if "user" not in service:
        add("warning", "User", "no User= set: runs as root")
    elif service.get("user") == "root":
        add("warning", "User", "explicitly runs as root")

    if unit.get("description", "").strip() == "":
        add("info", "Description", "missing Description")

    present = [key for key in HARDENING if key.lower() in service]
    for key in HARDENING:
        if key.lower() not in service:
            add("info", key, "hardening directive not set")

    score = len(present)
    errors = sum(1 for f in findings if f["level"] == "error")
    warnings = sum(1 for f in findings if f["level"] == "warning")
    return {
        "file": str(path),
        "type": service_type,
        "hardening_present": present,
        "hardening_score": f"{score}/{len(HARDENING)}",
        "errors": errors,
        "warnings": warnings,
        "findings": findings,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("audit")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    p.add_argument("--strict", action="store_true",
                   help="fail on warnings as well as errors")
    args = parser.parse_args(argv)

    try:
        result = audit(Path(args.path))
    except UnitError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['file']}: Type={result['type']}  "
              f"hardening={result['hardening_score']}  "
              f"errors={result['errors']} warnings={result['warnings']}")
        for f in result["findings"]:
            print(f"  {f['level']:7} {f['key']:24} {f['message']}")
    failed = result["errors"] or (args.strict and result["warnings"])
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
