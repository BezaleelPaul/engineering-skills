# Benchmark protocol — kinematics

Baseline: use a simulator without checking reach.

## Tasks

- easy: FK for a 2-link arm
- medium: IK with a choice of solutions
- hard: an unreachable or singular target

## Metrics

| Metric | Definition |
|---|---|
| FK accuracy | matches reference |
| IK round trip | returns a pose that reproduces the target |
| workspace | invalid targets rejected |
| choice | solution selection justified |

## Procedure

1. Provide three targets, one unreachable.
2. Baseline vs treatment.
3. Score rejection behaviour, not just solutions found.

## Status

Unbenchmarked. The unreachable case is the discriminating task.
