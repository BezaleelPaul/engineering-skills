# Benchmark protocol — memory systems

Baseline: "more cache is better".

## Tasks

- easy: AMAT for one cache level
- medium: two-level AMAT versus a single level
- hard: a streaming kernel that is bandwidth-bound, not latency-bound

## Metrics

| Metric | Definition |
|---|---|
| AMAT | computed for the hierarchy |
| miss class | compulsory/capacity/conflict/coherence |
| bandwidth | bytes per second versus peak |
| counters | measured before and after |
| change | one variable, re-measured |

## Procedure

1. Provide three workloads, one streaming.
2. Baseline vs treatment.
3. Score the miss classification and the bandwidth check.

## Status

Unbenchmarked. The streaming case is the discriminating one.
