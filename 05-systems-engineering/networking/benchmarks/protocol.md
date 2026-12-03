# Benchmark protocol — network planning

Baseline: subnet calculator plus manual bookkeeping.

## Tasks

- easy: compute the host range of a /26
- medium: plan a /24 for 100/50/20 hosts with room to grow
- hard: detect an overlap between a site block, a VPN pool and a container range

## Metrics

| Metric | Definition |
|---|---|
| arithmetic errors | wrong network/broadcast/host counts |
| overlap misses | collisions not detected |
| fit | plan covers requests inside the block |
| diagnosis order | lower layers checked before capture |

## Procedure

1. Provide 3 plans, one with a hidden overlap.
2. Baseline vs treatment on identical inputs.
3. Score arithmetic, overlap detection and plan fit.

## Status

Unbenchmarked. The hidden-overlap case is the discriminating task.
