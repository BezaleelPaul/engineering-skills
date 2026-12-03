# Benchmark protocol — streaming

Baseline: process events as they arrive and aggregate by processing time.

## Tasks

- easy: watermark and lateness for a delay distribution
- medium: window assignment and an idempotent sink
- hard: a job whose windows never fire because one partition is idle

## Metrics

| Metric | Definition |
|---|---|
| time domain | event or processing chosen with a reason |
| lateness | policy stated and measured |
| windows | semantics documented, boundary consistent |
| sink | idempotent and replay-safe |
| lag | monitored with a drain estimate |

## Procedure

1. Provide three jobs, one with late events.
2. Baseline vs treatment.
3. Score the lateness policy and replay safety, not throughput.

## Status

Unbenchmarked. The idle-partition watermark stall is the discriminating task.
