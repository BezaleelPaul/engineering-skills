# Benchmark protocol — avionics

Baseline: a DAL assigned by the supplier.

## Tasks

- easy: DAL for a failure effect
- medium: bus load at the worst-case rate
- hard: two functions sharing a module without partitioning

## Metrics

| Metric | Definition |
|---|---|
| effect | analysed, not assumed |
| DAL | allocated to software and hardware |
| load | worst-case, with headroom |
| partitioning | enforced and verified |
| evidence | planned with the design |

## Procedure

1. Provide three functions, one catastrophic and one sharing a module.
2. Baseline vs treatment.
3. Score the DAL analysis and the partitioning reasoning.

## Status

Unbenchmarked. The shared-module case is the discriminating one.
