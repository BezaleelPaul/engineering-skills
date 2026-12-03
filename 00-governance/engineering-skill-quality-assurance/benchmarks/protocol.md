# Benchmark protocol — QA of the QA

The rubric itself must be tested. A scorer that accepts everything is worse than
no scorer.

## Calibration set

Keep a fixture set of 10 skills: 3 clearly good, 4 borderline, 3 defective
(missing check, inflated level, no sources). The scorer must rank them in the
expected order and reject every defective one.

## Procedure

1. Run `score_skill.py` on each fixture; record scores.
2. Confirm defective fixtures score < 70.
3. Have two reviewers score the borderline set independently.
4. Report inter-rater agreement (Cohen's κ). Below 0.6 means the rubric wording
   is ambiguous and must be fixed.

## Thresholds

- No defective fixture above 50.
- No good fixture below 85.
- Inter-rater κ ≥ 0.6 on the borderline set.

## Drift

Re-run calibration after any rubric change and publish the before/after table in
`docs/`. Rubric changes without calibration are rejected.
