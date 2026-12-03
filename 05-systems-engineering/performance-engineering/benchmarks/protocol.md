# Benchmark protocol — performance

Baseline: a benchmark that reports the mean.

## Tasks

- easy: scaling ceiling for a parallel fraction
- medium: response time at 80% and 95% utilisation
- hard: a benchmark that improves 10x but production does not

## Metrics

| Metric | Definition |
|---|---|
| SLO | percentile and workload stated |
| baseline | measured and kept |
| model | Amdahl/USL/queueing applied |
| profile | bottleneck identified, not guessed |
| hygiene | warmup, repeats, noise reported |

## Procedure

1. Provide three systems, one with coordinated omission.
2. Baseline vs treatment.
3. Score the model and the measurement hygiene.

## Status

Unbenchmarked. The coordinated-omission case is the discriminating task.
