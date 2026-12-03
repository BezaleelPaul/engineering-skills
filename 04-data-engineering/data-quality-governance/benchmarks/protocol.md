# Benchmark protocol — data quality and governance

Baseline: monitor the job's exit code.

## Tasks

- easy: schema compatibility for a change
- medium: freshness and volume checks with an owner
- hard: a breaking change that passes CI and fails a consumer

## Metrics

| Metric | Definition |
|---|---|
| contract | schema, semantics, SLA, owner stated |
| compatibility | change classified and gated |
| checks | freshness, volume, null, uniqueness |
| ownership | alert reaches a named human |
| lineage | downstream consumers known |

## Procedure

1. Provide three datasets, one with a silent breaking change.
2. Baseline vs treatment.
3. Score the gating and the ownership, not the dashboard.

## Status

Unbenchmarked. The silent breaking change is the discriminating task.
