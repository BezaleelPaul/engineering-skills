# Benchmark protocol — measurement reporting

Baseline: report the display value only.

## Tasks

- easy: combine three independent uncertainty terms
- medium: decide pass/fail when U and tolerance are close
- hard: a correlated budget where RSS is wrong

## Metrics

| Metric | Definition |
|---|---|
| budget completeness | all significant terms listed |
| combination | RSS with correct divisors |
| verdict | pass/fail/inconclusive matches U vs tolerance |
| reproducibility | raw data and components kept |

## Procedure

1. Provide three scenarios, including one where U > tolerance.
2. Baseline vs treatment.
3. Score budget completeness and the verdict, especially "inconclusive".

## Status

Unbenchmarked. The correlated case needs an expert reference answer.
