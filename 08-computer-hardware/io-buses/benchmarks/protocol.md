# Benchmark protocol — I/O buses

Baseline: quote the generation without a lane count.

## Tasks

- easy: encoded bandwidth for lanes and rate
- medium: effective after protocol overhead
- hard: a latency problem solved with more lanes

## Metrics

| Metric | Definition |
|---|---|
| payload | encoded bytes per second |
| overhead | measured, not assumed |
| latency | separate measurement |
| topology | oversubscription considered |
| link | trained width and errors checked |

## Procedure

1. Provide three links, one latency-bound.
2. Baseline vs treatment.
3. Score the raw-versus-payload arithmetic and the latency check.

## Status

Unbenchmarked. The latency-with-wide-link case is the discriminating one.
