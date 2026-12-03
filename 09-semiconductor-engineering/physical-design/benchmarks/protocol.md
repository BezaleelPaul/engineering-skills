# Benchmark protocol — physical design

Baseline: route it and fix timing later.

## Tasks

- easy: core area from gate count
- medium: wire delay and its length-squared growth
- hard: a long net that cannot close without a pipeline

## Metrics

| Metric | Definition |
|---|---|
| area | gates, area and utilisation |
| wire | RC and Elmore delay |
| timing | setup and hold at corners |
| power | IR drop and EM checked |
| signoff | DRC, LVS, ERC clean |

## Procedure

1. Provide three blocks, one wire-limited.
2. Baseline vs treatment.
3. Score the wire-delay reasoning and the signoff completeness.

## Status

Unbenchmarked. The wire-limited block is the discriminating case.
