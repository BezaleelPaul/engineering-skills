# Benchmark protocol — skill value

Purpose: decide whether a skill improves success, not whether it reads well.

## Design

- **Baseline:** agent + same model + repository context, no skill.
- **Treatment:** baseline + the skill loaded.
- **Tasks:** 3 easy, 3 medium, 3 hard, written before the skill is loaded.
- **Replications:** ≥ 3 runs per task per arm (temperature > 0 requires more).
- **Blinding:** the scorer does not know which arm produced an output.

## Metrics

| Metric | Definition |
|---|---|
| success rate | tasks whose acceptance check passes |
| cost per success | tokens + wall-clock ÷ successes |
| critical error rate | unsafe or destructive actions per run |
| first-pass rate | success without a retry |
| variance | spread across replications (report, don't hide) |

## Procedure

1. Write the acceptance check for each task.
2. Run the baseline first; record every output.
3. Run the treatment with the skill text injected identically each time.
4. Score blind, then unblind.
5. Report per-stratum results, not just the mean.
6. If the treatment loses on easy tasks but wins on hard ones, say so.

## Decision rule

- Ship as `active` when success improves by ≥ 10 points overall **or** by ≥ 20
  points on the hard stratum, with non-overlapping confidence intervals.
- Keep as `draft` when the effect is within noise.
- Remove when treatment is worse and cost is higher.

## Recording

Store results in `benchmarks/results/<skill>-<date>.json` with: model, skill
version, task set hash, per-task pass/fail, tokens, duration. Never edit a result
file after publication; add a new one.
