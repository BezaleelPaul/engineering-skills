# Benchmark protocol — delivery

Baseline: ad-hoc pipeline, manual deploys.

## Tasks

- easy: add a test step and a timeout
- medium: remove plaintext secrets and protect the deploy
- hard: make rollback one command and prove it on a bad release

## Metrics

| Metric | Definition |
|---|---|
| lint clean | strict mode passes |
| lead time | commit to production |
| rollback time | minutes to restore the previous version |
| secret exposure | plaintext findings |

## Procedure

1. Use a workflow with 3 seeded problems (secret, unpinned action, open deploy).
2. Baseline vs treatment.
3. Time a rollback with the previous artifact.

## Status

Unbenchmarked. The rollback task needs a staging environment.
