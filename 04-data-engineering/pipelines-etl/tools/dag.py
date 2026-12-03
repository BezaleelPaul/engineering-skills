#!/usr/bin/env python3
"""Batch DAG planning: topological order, critical path and makespan.

Usage:
  dag.py plan --jobs "extract:5,transform:3,load:2" \
    --deps "transform<-extract,load<-transform"
  dag.py plan --jobs "a:5,b:3,c:4,d:2" \
    --deps "b<-a,c<-a,d<-b,d<-c" --json

Durations are in any consistent unit. The makespan assumes unlimited parallelism
and no resource contention, so it is a lower bound for a real scheduler.
"""

from __future__ import annotations

import argparse
import json
import sys


class DagError(ValueError):
    pass


def parse_jobs(text: str) -> dict[str, float]:
    jobs: dict[str, float] = {}
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        if ":" not in chunk:
            raise DagError(f"job {chunk!r} is missing a duration")
        name, duration = chunk.split(":")
        name = name.strip()
        try:
            value = float(duration)
        except ValueError as exc:
            raise DagError(f"invalid duration in {chunk!r}") from exc
        if not name or value < 0:
            raise DagError(f"invalid job {chunk!r}")
        if name in jobs:
            raise DagError(f"duplicate job {name!r}")
        jobs[name] = value
    if not jobs:
        raise DagError("no jobs provided")
    return jobs


def parse_deps(text: str, jobs: dict[str, float]) -> list[tuple[str, str]]:
    deps: list[tuple[str, str]] = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        if "<-" not in chunk:
            raise DagError(f"dependency {chunk!r} is missing '<-'")
        job, dep = (s.strip() for s in chunk.split("<-"))
        for name in (job, dep):
            if name not in jobs:
                raise DagError(f"unknown job {name!r}")
        deps.append((dep, job))
    return deps


def plan(jobs: dict[str, float], deps: list[tuple[str, str]]) -> dict:
    successors: dict[str, list[str]] = {name: [] for name in jobs}
    indegree = {name: 0 for name in jobs}
    for dep, job in deps:
        successors[dep].append(job)
        indegree[job] += 1

    ready = sorted(name for name, degree in indegree.items() if degree == 0)
    order: list[str] = []
    while ready:
        name = ready.pop(0)
        order.append(name)
        for nxt in sorted(successors[name]):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)
                ready.sort()
    if len(order) != len(jobs):
        raise DagError("dependency graph has a cycle")

    earliest_start = {name: 0.0 for name in jobs}
    finish: dict[str, float] = {}
    for name in order:
        finish[name] = earliest_start[name] + jobs[name]
        for nxt in successors[name]:
            earliest_start[nxt] = max(earliest_start[nxt], finish[name])

    makespan = max(finish.values())
    end = max(finish, key=lambda n: (finish[n], n))
    path = [end]
    while True:
        preds = [dep for dep, job in deps if job == path[-1]]
        if not preds:
            break
        bound = [p for p in preds if finish[p] == earliest_start[path[-1]]]
        if not bound:
            break
        path.append(sorted(bound)[0])
    path.reverse()

    return {
        "order": order,
        "makespan": makespan,
        "critical_path": path,
        "starts": {name: earliest_start[name] for name in order},
        "finish": {name: finish[name] for name in order},
        "jobs": len(jobs),
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--jobs", required=True)
    p.add_argument("--deps", default="")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        jobs = parse_jobs(args.jobs)
        result = plan(jobs, parse_deps(args.deps, jobs))
    except DagError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"order {' -> '.join(result['order'])}")
    print(f"makespan {result['makespan']:g}  critical path "
          f"{' -> '.join(result['critical_path'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
