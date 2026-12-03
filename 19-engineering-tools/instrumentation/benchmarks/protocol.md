# Benchmark protocol — instrument selection

Baseline: pick the meter with the most digits.

## Tasks

- easy: compute error for a given reading and range
- medium: choose a range to meet a 0.1% tolerance
- hard: two meters disagree; decide which is within spec and why

## Metrics

| Metric | Definition |
|---|---|
| budget correctness | formula and counts applied at the right range |
| verdict | pass/fail matches U vs tolerance |
| range choice | lowest usable range selected |
| loading considered | impedance/burden addressed |

## Procedure

1. Provide three datasheets and tolerances.
2. Baseline vs treatment.
3. Score budget correctness and the verdict, including "insufficient".

## Status

Unbenchmarked. The disagreement case is the discriminating task.
