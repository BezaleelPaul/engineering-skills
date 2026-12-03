#!/usr/bin/env python3
"""Lint a CI pipeline definition (GitHub Actions YAML) for delivery mistakes.

Usage:
  pipeline_lint.py workflow.yml [--strict] [--json]

Checks: triggers, timeouts, test execution, unpinned actions, plaintext secrets
and unprotected deploys. Requires PyYAML.

Note: YAML 1.1 parsers read the key `on:` as boolean True; the linter handles both.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

TEST_RE = re.compile(r"\b(pytest|npm (run )?test|yarn test|go test|cargo test|"
                     r"mvn (test|verify)|gradle test|make test|tox|nox)\b", re.I)
DEPLOY_RE = re.compile(r"\b(deploy|kubectl apply|helm upgrade|terraform apply|"
                       r"aws s3 sync|gh release)\b", re.I)
SECRET_RE = re.compile(r"(?i)(secret|token|password|api[_-]?key)")
PINNED_RE = re.compile(r"@[0-9a-f]{40}$")


class PipelineError(ValueError):
    pass


def _triggers(doc: dict):
    return doc.get("on", doc.get(True))


def lint(doc: dict) -> dict:
    findings: list[dict] = []

    def add(level: str, where: str, message: str) -> None:
        findings.append({"level": level, "where": where, "message": message})

    if not isinstance(doc, dict):
        raise PipelineError("workflow root must be a mapping")
    if _triggers(doc) is None:
        add("error", "on", "workflow has no triggers")
    if _triggers(doc) in ("pull_request_target", ["pull_request_target"]):
        add("warning", "on", "pull_request_target runs with repository secrets on PR code")

    jobs = doc.get("jobs")
    if not isinstance(jobs, dict) or not jobs:
        add("error", "jobs", "no jobs defined")
        jobs = {}

    any_tests = False
    for name, job in jobs.items():
        where = f"jobs.{name}"
        if not isinstance(job, dict):
            add("error", where, "job must be a mapping")
            continue
        if "timeout-minutes" not in job:
            add("warning", where, "no timeout-minutes: a hung job can block the queue")
        steps = job.get("steps") or []
        if not steps:
            add("error", where, "job has no steps")

        job_runs_tests = False
        for index, step in enumerate(steps):
            if not isinstance(step, dict):
                continue
            label = f"{where}.steps[{index}]"
            uses = step.get("uses")
            if isinstance(uses, str):
                if not PINNED_RE.search(uses):
                    add("warning", label, f"action not pinned to a SHA: {uses}")
            run = step.get("run") or ""
            if TEST_RE.search(run):
                job_runs_tests = True
            if DEPLOY_RE.search(run) and "environment" not in job:
                add("warning", label, "deploy step without a protected environment")
            env = step.get("env") or {}
            for key, value in env.items():
                if SECRET_RE.search(str(key)) and isinstance(value, str) \
                        and "${{" not in value and len(value) >= 8:
                    add("error", f"{label}.env.{key}", "plaintext secret in workflow env")

        if job.get("env"):
            for key, value in job["env"].items():
                if SECRET_RE.search(str(key)) and isinstance(value, str) \
                        and "${{" not in value and len(value) >= 8:
                    add("error", f"{where}.env.{key}", "plaintext secret in job env")
        any_tests = any_tests or job_runs_tests

    if not any_tests:
        add("error", "jobs", "no job appears to run tests")

    errors = sum(1 for f in findings if f["level"] == "error")
    warnings = sum(1 for f in findings if f["level"] == "warning")
    return {"errors": errors, "warnings": warnings, "findings": findings}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("workflow")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        doc = yaml.safe_load(Path(args.workflow).read_text(encoding="utf-8"))
        result = lint(doc)
    except (OSError, yaml.YAMLError, PipelineError) as exc:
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
