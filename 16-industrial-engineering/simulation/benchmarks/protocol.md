# Benchmark protocol — simulation

Baseline: one run, one seed, a plot.

## Tasks

- easy: simulate a single-server queue and compare with M/M/1
- medium: several seeds with an interval
- hard: a 1% effect compared on different seeds

## Metrics

| Metric | Definition |
|---|---|
| validation | reproduces a known case |
| reproducibility | seeds recorded |
| interval | reported with the mean |
| comparison | common random numbers |
| scope | assumptions stated |

## Procedure

1. Provide three studies, one confounded by seeds.
2. Baseline vs treatment.
3. Score validation and the interval, not the run time.

## Status

Unbenchmarked. The confounded comparison is the discriminating case.
