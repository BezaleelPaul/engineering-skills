# Benchmark protocol — virtualisation

Baseline: run the workload in a VM with default devices.

## Tasks

- easy: exit overhead for a given rate and cost
- medium: memory overhead and the huge-page effect
- hard: migration that never converges because of the dirty rate

## Metrics

| Metric | Definition |
|---|---|
| workload | classified by exit behaviour |
| overhead | exits × cost / time computed |
| memory | page-table cost estimated |
| device | virtio or passthrough justified |
| migration | dirty rate vs bandwidth |

## Procedure

1. Provide three workloads, one exit-dominated.
2. Baseline vs treatment.
3. Score the overhead model and the device choice.

## Status

Unbenchmarked. The non-converging migration is the discriminating task.
