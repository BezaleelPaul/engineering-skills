# Benchmark protocol — beam check

Baseline: hand calculation without a checklist.

## Tasks

- easy: reactions for a central point load
- medium: size a section for a deflection limit
- hard: a case where deflection governs and strength misleads

## Metrics

| Metric | Definition |
|---|---|
| equilibrium | reactions sum correctly |
| formula choice | correct case and units |
| limit check | deflection compared with a stated limit |
| decision | section choice satisfies both checks |

## Procedure

1. Provide three beams with seeded unit and formula errors.
2. Baseline vs treatment.
3. Score correctness and whether the deflection limit was checked.

## Status

Unbenchmarked. The deflection-governs case is the discriminating task.
