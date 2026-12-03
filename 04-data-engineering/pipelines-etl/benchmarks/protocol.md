# Benchmark protocol — batch pipelines

Baseline: a script that runs nightly and is fixed when it breaks.

## Tasks

- easy: topological order for a small DAG
- medium: critical path and a capacity change that helps
- hard: a rerun that duplicates rows

## Metrics

| Metric | Definition |
|---|---|
| DAG | acyclic, dependencies explicit |
| critical path | identified and optimised |
| idempotency | rerun leaves the same result |
| retries | transient vs permanent classified |
| backfill | same code path, tested |
| monitoring | freshness and row counts |

## Procedure

1. Provide three pipelines, one non-idempotent.
2. Baseline vs treatment.
3. Score the rerun test and the critical-path reasoning.

## Status

Unbenchmarked. The duplicate-on-rerun case is the discriminating task.
