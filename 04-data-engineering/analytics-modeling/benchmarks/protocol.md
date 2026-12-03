# Benchmark protocol — analytics modelling

Baseline: a wide table with a metric column and a dashboard.

## Tasks

- easy: classify metrics as additive/semi/non/ratio
- medium: reconcile a ratio rollup with a hand calculation
- hard: a metric whose definition differs between two teams

## Metrics

| Metric | Definition |
|---|---|
| grain | declared and respected |
| class | metric class correct |
| components | ratios stored as numerator/denominator |
| rollup | illegal aggregation refused |
| time zone | boundary rule documented |

## Procedure

1. Provide three models, one with an average-of-averages.
2. Baseline vs treatment.
3. Score the grain and the rollup guard, not the dashboard.

## Status

Unbenchmarked. The average-of-averages case is the discriminating task.
