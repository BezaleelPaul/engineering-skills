# Benchmark protocol — containers

Baseline: run the image with default limits.

## Tasks

- easy: CPU quota in cores and percent of host
- medium: memory limit and the OOM path
- hard: a PID leak that fails before memory does

## Metrics

| Metric | Definition |
|---|---|
| limits | quota, memory and PIDs stated and checked |
| behaviour | throttling and OOM tested |
| privilege | non-root, capabilities dropped, seccomp |
| image | minimal, multi-stage, digest pinned |
| probes | health reflects real availability |

## Procedure

1. Provide three specs, one with a 0.5-CPU quota called "one CPU".
2. Baseline vs treatment.
3. Score the limit understanding and the privilege posture.

## Status

Unbenchmarked. The quota-vs-OOM confusion is the discriminating task.
