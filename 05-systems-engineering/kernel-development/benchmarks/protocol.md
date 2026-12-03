# Benchmark protocol — kernel module

Baseline: a driver that works on a successful probe.

## Tasks

- easy: build, load and remove a module
- medium: a probe with three resources and a failure at the last
- hard: a sleeping call under a spinlock

## Metrics

| Metric | Definition |
|---|---|
| unwind | every failure path releases in reverse |
| context | sleeping calls outside atomic context |
| boundary | user input copied and validated |
| ABI | no unversioned break |
| evidence | lockdep/KASAN run recorded |

## Procedure

1. Provide three modules, one with a missing unlock.
2. Baseline vs treatment.
3. Score the error-path unwind and the context audit.

## Status

Unbenchmarked. The partial-probe failure is the discriminating task.
