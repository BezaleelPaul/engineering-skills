# Benchmark protocol — phase diagram reading

Baseline: name the phases without quantities.

## Tasks

- easy: lever rule at one temperature
- medium: classify a eutectic alloy and predict its microstructure
- hard: a fast-cooled alloy where equilibrium phases do not form

## Metrics

| Metric | Definition |
|---|---|
| fraction accuracy | matches the tie line |
| phase rule | consistency check passes |
| classification | hypo/hyper/eutectic correct |
| equilibrium caveat | TTT/CCT used when appropriate |

## Procedure

1. Provide three diagrams and cooling conditions.
2. Baseline vs treatment.
3. Score fractions and whether the non-equilibrium case was flagged.

## Status

Unbenchmarked. The fast-cooling case is the discriminating task.
