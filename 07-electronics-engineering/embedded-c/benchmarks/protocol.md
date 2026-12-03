# Benchmark protocol — embedded C

Baseline: firmware that works on the bench.

## Tasks

- easy: convert a signal to a fixed-point format within range
- medium: an addition that overflows only at the peak
- hard: a shared flag that the optimiser removes at -O2

## Metrics

| Metric | Definition |
|---|---|
| format | range and resolution justified |
| overflow | worst case checked, behaviour chosen |
| concurrency | `volatile` and critical sections |
| memory | bounded, no control-path allocation |
| testing | host logic + on-target timing |

## Procedure

1. Provide three modules, one with an overflow at the extreme.
2. Baseline vs treatment.
3. Score the overflow and concurrency reasoning, not style.

## Status

Unbenchmarked. The optimiser-removed flag is the discriminating task.
