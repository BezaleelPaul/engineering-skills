# Benchmark protocol — taxonomy quality

A taxonomy is good if it predicts what a team actually needs to learn.

## Metrics

| Metric | Definition | Target |
|---|---|---|
| coverage | real project tasks mapped to ≥1 subdomain | ≥ 90% |
| precision | mapped subdomain was the one actually used | ≥ 80% |
| prerequisite accuracy | missing prerequisite caused a failure | < 10% of attempts |
| over-claim rate | level 3/4 skills whose evidence does not support the level | < 5% |

## Procedure

1. Take 20 completed project tasks (from issue trackers or retrospectives).
2. Blindly map each to a subdomain using only the taxonomy.
3. Compare with what the team actually used; record mismatches.
4. For failures in step 3, check whether a prerequisite was missing from the map.
5. Update the YAML, regenerate, and re-run after the next quarter.

## Interpretation

- High coverage + low precision → taxonomy too coarse; split subdomains.
- Low coverage → missing division or naming that does not match practitioners'
  vocabulary; fix titles before adding content.
- Prerequisite errors → the graph is decorative; tighten edges in the same
  division first.

## Recording

`benchmarks/results/taxonomy-<date>.json` with the task list, mappings, and
verdicts. Results are append-only.
