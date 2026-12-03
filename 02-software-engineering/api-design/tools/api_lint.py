#!/usr/bin/env python3
"""Lint an OpenAPI 3 / Swagger 2 document (JSON) for contract mistakes.

Usage:
  api_lint.py spec.json [--strict] [--json]

Checks versioning, operation responses, error responses, request bodies,
security declarations and duplicate parameters. Exit 1 on errors (or on warnings
with --strict).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

METHODS = {"get", "put", "post", "delete", "patch", "head", "options", "trace"}
BODY_METHODS = {"post", "put", "patch"}


class ApiError(ValueError):
    pass


def lint(spec: dict) -> dict:
    findings: list[dict] = []

    def add(level: str, where: str, message: str) -> None:
        findings.append({"level": level, "where": where, "message": message})

    if not isinstance(spec, dict):
        raise ApiError("document root must be an object")

    if "openapi" not in spec and "swagger" not in spec:
        add("error", "root", "missing openapi/swagger version")
    info = spec.get("info") or {}
    if not info.get("title"):
        add("error", "info", "missing title")
    if not info.get("version"):
        add("error", "info", "missing API version")
    if not spec.get("servers") and "host" not in spec:
        add("warning", "servers", "no servers declared")

    paths = spec.get("paths") or {}
    if not paths:
        add("error", "paths", "no paths defined")
    security_declared = bool(spec.get("security")) or bool(spec.get("securityDefinitions"))
    security_declared = security_declared or bool(spec.get("components", {}).get("securitySchemes"))

    for path, item in sorted(paths.items()):
        if not path.startswith("/"):
            add("error", f"paths.{path}", "path must start with /")
        if not isinstance(item, dict):
            add("error", f"paths.{path}", "path item must be an object")
            continue
        seen_params = set()
        for method, operation in item.items():
            if method not in METHODS:
                continue
            where = f"{method.upper()} {path}"
            if not isinstance(operation, dict):
                add("error", where, "operation must be an object")
                continue
            responses = operation.get("responses") or {}
            if not responses:
                add("error", where, "no responses defined")
            else:
                codes = [str(code) for code in responses]
                if not any(c.startswith("2") for c in codes):
                    add("error", where, "no 2xx success response")
                if not any(c.startswith("4") or c == "default" for c in codes):
                    add("warning", where, "no 4xx/default error response")
            if method in BODY_METHODS and "requestBody" not in operation:
                add("warning", where, "write method without requestBody")
            if not (operation.get("summary") or operation.get("description")):
                add("warning", where, "no summary or description")
            if not operation.get("security") and not security_declared:
                add("warning", where, "no security scheme declared")
            params = operation.get("parameters") or []
            for param in params:
                if not isinstance(param, dict):
                    continue
                key = (param.get("name"), param.get("in"))
                if key in seen_params:
                    add("error", where, f"duplicate parameter {key[0]!r} in {key[1]!r}")
                seen_params.add(key)

    errors = sum(1 for f in findings if f["level"] == "error")
    warnings = sum(1 for f in findings if f["level"] == "warning")
    return {"errors": errors, "warnings": warnings, "findings": findings}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    p = parser.add_argument("spec")
    parser.add_argument("--strict", action="store_true",
                        help="fail on warnings as well as errors")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
        result = lint(spec)
    except (OSError, json.JSONDecodeError, ApiError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"errors={result['errors']} warnings={result['warnings']}")
        for f in result["findings"]:
            print(f"  {f['level']:7} {f['where']:28} {f['message']}")
    failed = result["errors"] or (args.strict and result["warnings"])
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
