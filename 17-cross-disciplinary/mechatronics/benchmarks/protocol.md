# Benchmark protocol — mechatronic integration

Baseline: integrate and fix timing problems empirically.

## Tasks

- easy: budget a simple sense-compute-actuate loop
- medium: add a slow subsystem and re-budget
- hard: jitter that average timing hides

## Metrics

| Metric | Definition |
|---|---|
| budget | latency within the planning fraction |
| jitter | worst case measured |
| safe state | watchdog and limits defined |
| integration test | device works under load |

## Procedure

1. Provide three subsystem lists, one over budget.
2. Baseline vs treatment.
3. Score the architecture decision and the jitter measurement.

## Status

Unbenchmarked. The jitter case is the discriminating task.
