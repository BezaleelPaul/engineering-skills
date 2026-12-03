# Benchmark protocol — CPU microarchitecture

Baseline: compare cores by clock speed.

## Tasks

- easy: pipeline speedup with a stall rate
- medium: branch cost on a control-heavy workload
- hard: a deeper pipeline that loses on mispredictions

## Metrics

| Metric | Definition |
|---|---|
| stall model | sources and rates stated |
| CPI | effective, not ideal |
| prediction | miss rate and penalty |
| counters | measured on target |
| power | thermal cost considered |

## Procedure

1. Provide three workloads, one branch-heavy.
2. Baseline vs treatment.
3. Score the CPI model and the counter evidence.

## Status

Unbenchmarked. The deeper-pipeline regression is the discriminating case.
