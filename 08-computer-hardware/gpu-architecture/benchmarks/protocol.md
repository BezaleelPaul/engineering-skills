# Benchmark protocol — GPU architecture

Baseline: tune until the kernel looks faster.

## Tasks

- easy: roofline bound for an intensity
- medium: occupancy and the latency-hiding question
- hard: a memory-bound kernel optimised for compute

## Metrics

| Metric | Definition |
|---|---|
| intensity | FLOP per byte computed |
| bound | compute or memory, with ridge point |
| occupancy | active versus maximum warps |
| coalescing | transaction efficiency |
| profile | achieved bandwidth and stalls |

## Procedure

1. Provide three kernels, one optimised on the wrong side.
2. Baseline vs treatment.
3. Score the bound diagnosis and the profile evidence.

## Status

Unbenchmarked. The wrong-side optimisation is the discriminating case.
