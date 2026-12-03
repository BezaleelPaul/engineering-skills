# Benchmark protocol — polymers

Baseline: choose a plastic by family name.

## Tasks

- easy: Tg of a copolymer from its components
- medium: crystallinity and its effect on shrinkage
- hard: a part used below Tg where impact strength collapses

## Metrics

| Metric | Definition |
|---|---|
| temperature | service range compared with Tg/Tm |
| chain | DP or MW checked |
| crystallinity | computed and linked to properties |
| creep | time and temperature addressed |
| test | at temperature, not just room temperature |

## Procedure

1. Provide three selections, one below Tg.
2. Baseline vs treatment.
3. Score the temperature and creep reasoning, not the family name.

## Status

Unbenchmarked. The sub-Tg case is the discriminating task.
