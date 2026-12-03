# Benchmark protocol — thermodynamic feasibility

Baseline: check the sign of ΔH and call it favourable.

## Tasks

- easy: compute ΔG at 298 K
- medium: compute K and the direction at 600 K
- hard: a reaction whose favourable direction reverses inside the process window

## Metrics

| Metric | Definition |
|---|---|
| formula use | ΔG = ΔH − TΔS, K = exp(−ΔG/RT) |
| temperature | computed at the operating T |
| assumptions | standard state and ideality stated |
| overclaim avoided | no rate or safety claim from ΔG |

## Procedure

1. Provide three reactions with data at two temperatures.
2. Baseline vs treatment.
3. Score correctness and whether the reversal was identified.

## Status

Unbenchmarked. The reversal case is the discriminating task.
