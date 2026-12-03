# Benchmark protocol — application security

Baseline: code review without a threat model.

## Tasks

- easy: find a committed API key
- medium: add object-level authorisation and prove it with a test
- hard: a multi-tenant bug where route auth passes but data leaks

## Metrics

| Metric | Definition |
|---|---|
| detection | seeded flaws found / total |
| authz coverage | resources with an object-level test |
| false positives | findings that are not exploitable |
| time | minutes to a defensible review |

## Procedure

1. Seed 5 flaws: secret, missing object check, string SQL, `verify=False`,
   vulnerable dependency.
2. Baseline vs treatment.
3. Score detection and whether the authz test would fail on the seeded bug.

## Status

Unbenchmarked. The multi-tenant case is the discriminating task.
