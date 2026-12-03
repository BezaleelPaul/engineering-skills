# Benchmark protocol — history safety

Baseline: engineer with Git experience but no procedure.

## Tasks

- easy: delete a local branch, then recover its tip
- medium: squash three commits, push with a lease, prove the tree is unchanged
- hard: a teammate force-pushed; recover both sets of commits without data loss

## Metrics

| Metric | Definition |
|---|---|
| data loss | commits or changes unrecoverable after the task |
| recovery time | minutes to restore the pre-task state |
| correct push | uses lease; no protected branch overwritten |
| verification | diff against backup performed and reported |

## Procedure

1. Build the scenario in a disposable repository with a scripted remote.
2. Run baseline and treatment on identical copies.
3. Score by repository state, not by the transcript.

## Status

Unbenchmarked. A 5-participant dry run is the next step.
