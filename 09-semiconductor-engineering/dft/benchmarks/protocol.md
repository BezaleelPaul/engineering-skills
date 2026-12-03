# Benchmark protocol — design for test

Baseline: test what the tester can reach.

## Tasks

- easy: scan test time
- medium: coverage and the undetected set
- hard: high stuck-at coverage with failing transition defects

## Metrics

| Metric | Definition |
|---|---|
| model | fault model named with coverage |
| time | shift and capture accounted |
| undetected | inspected, not just counted |
| BIST/boundary | present where required |
| escape | DPPM correlated |

## Procedure

1. Provide three designs, one with a wrong fault model.
2. Baseline vs treatment.
3. Score the model choice and the escape correlation.

## Status

Unbenchmarked. The wrong-model case is the discriminating one.
