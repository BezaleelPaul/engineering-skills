# Benchmark protocol — motion planning

Baseline: straight-line path with obstacle checks.

## Tasks

- easy: shortest path on a small grid
- medium: detour with a blocked direct route
- hard: a corner-cut that looks valid on the grid

## Metrics

| Metric | Definition |
|---|---|
| feasibility | path collision-free with clearance |
| cost | optimal or justified suboptimal |
| timing | within the control budget |
| failure | "no path" reported honestly |

## Procedure

1. Provide three maps, one with a corner trap.
2. Baseline vs treatment.
3. Score feasibility and failure reporting, not just path length.

## Status

Unbenchmarked. The corner-trap case is the discriminating task.
