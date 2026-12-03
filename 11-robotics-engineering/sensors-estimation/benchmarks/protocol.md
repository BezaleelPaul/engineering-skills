# Benchmark protocol — state estimation

Baseline: use the raw sensor.

## Tasks

- easy: convert a reading with its noise
- medium: fuse two sources with different variance
- hard: a biased sensor that repeated fusion cannot fix

## Metrics

| Metric | Definition |
|---|---|
| RMSE | fused vs ground truth, compared with raw |
| consistency | normalised innovation variance |
| tuning | Q/R documented |
| detection | bias/outlier identified |

## Procedure

1. Provide three datasets, one biased.
2. Baseline vs treatment.
3. Score RMSE and whether inconsistency was detected.

## Status

Unbenchmarked. The biased-sensor case is the discriminating task.
