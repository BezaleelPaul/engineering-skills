# Benchmark protocol — computer architecture

Baseline: quoted clock speed or MIPS.

## Tasks

- easy: execution time for instructions, CPI and clock
- medium: the effect of stalls on pipeline speedup
- hard: a clock bump that does not improve a memory-bound workload

## Metrics

| Metric | Definition |
|---|---|
| workload | stated with the metric |
| decomposition | instructions, CPI, clock explicit |
| measurement | repeated, spread reported |
| bound | compute vs memory identified |
| configuration | ISA, clock, memory recorded |

## Procedure

1. Provide three claims, one memory-bound.
2. Baseline vs treatment.
3. Score the decomposition and the measurement, not the headline number.

## Status

Unbenchmarked. The memory-bound clock bump is the discriminating case.
