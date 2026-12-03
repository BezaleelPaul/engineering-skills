# Benchmark protocol — debugging

Baseline: read the log top-to-bottom and guess.

## Tasks

- easy: find the most frequent error signature
- medium: group 30 noisy lines into signatures and identify the systemic one
- hard: an intermittent bug where the first hypothesis is wrong

## Metrics

| Metric | Definition |
|---|---|
| time to cause | minutes to a stated, tested cause |
| hypothesis discipline | one falsifiable hypothesis at a time |
| regression test | fails on the old code |
| reoccurrence | same bug returning within 30 days |

## Procedure

1. Use 3 scenarios with seeded causes.
2. Baseline vs treatment on the same logs.
3. Score time-to-cause and whether the fix is backed by a failing-first test.

## Status

Unbenchmarked. The intermittent scenario needs a scripted reproducer.
