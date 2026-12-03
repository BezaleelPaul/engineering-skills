# Benchmark protocol — API design

Baseline: implement first, document later.

## Tasks

- easy: add an endpoint with correct method and status codes
- medium: design an error envelope and pagination for a collection
- hard: evolve a contract without breaking an existing client

## Metrics

| Metric | Definition |
|---|---|
| lint clean | `--strict` passes |
| consistency | one error envelope, uniform pagination |
| compatibility | old client still works after the change |
| contract test | implementation verified against the spec |

## Procedure

1. Use 3 specs: one incomplete, one inconsistent, one that must evolve safely.
2. Baseline vs treatment.
3. Score lint cleanliness and a simulated old-client request.

## Status

Unbenchmarked. The compatibility task is the discriminating one.
