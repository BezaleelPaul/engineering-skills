# Benchmark protocol — ROS 2 integration

Baseline: run the nodes and debug by print statements.

## Tasks

- easy: publish and subscribe to one topic at a stated rate
- medium: a QoS mismatch that connects but delivers nothing
- hard: executor starvation that looks like a dead node

## Metrics

| Metric | Definition |
|---|---|
| compatibility | QoS pair valid and justified from the contract |
| measured rate | matches the contract on the live graph |
| concurrency | blocking work does not starve the critical loop |
| diagnosis | failure mode named from evidence |

## Procedure

1. Provide three packages, one with a seeded QoS mismatch.
2. Baseline vs treatment.
3. Score the diagnosis and the graph evidence, not "it works on my machine".

## Status

Unbenchmarked. The silent-topic case is the discriminating task.
