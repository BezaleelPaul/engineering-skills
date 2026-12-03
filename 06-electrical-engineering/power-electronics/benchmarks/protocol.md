# Benchmark protocol — converter design

Baseline: compute duty and pick parts by current rating.

## Tasks

- easy: duty and input current for a buck
- medium: close a loss budget against a target efficiency
- hard: a converter hot at light load where conduction loss is not the cause

## Metrics

| Metric | Definition |
|---|---|
| duty/currents | correct operating point |
| loss budget | closes within a few percent |
| thermal | Tj estimated at worst-case ambient |
| measurement | efficiency at three loads |

## Procedure

1. Provide three specifications with one light-load trap.
2. Baseline vs treatment.
3. Score the loss budget and whether the dominant loss was identified.

## Status

Unbenchmarked. The light-load case is the discriminating task.
