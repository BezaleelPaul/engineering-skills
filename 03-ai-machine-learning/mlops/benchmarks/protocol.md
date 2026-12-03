# Benchmark protocol — model operations

Baseline: train, deploy, and watch dashboards.

## Tasks

- easy: package and serve a model reproducibly
- medium: gate and canary a candidate against production
- hard: a silent drift that accuracy has not caught yet

## Metrics

| Metric | Definition |
|---|---|
| reproducibility | data/code/weights pinned |
| gate | held-out metric and latency |
| rollout | shadow/canary with triggers |
| drift | PSI monitored with a baseline |
| rollback | tested, by tag |

## Procedure

1. Provide three deploys, one with a drifted input.
2. Baseline vs treatment.
3. Score the gate and the rollback test, not uptime.

## Status

Unbenchmarked. The silent-drift case is the discriminating task.
