# Benchmark protocol — storage engine

Baseline: pick the default engine and benchmark later.

## Tasks

- easy: B-tree height for a row count and page fanout
- medium: LSM tuning that trades read and write amplification
- hard: an SSD endurance limit that rules out a level ratio

## Metrics

| Metric | Definition |
|---|---|
| workload | reads, writes, scans, retention classified |
| amplification | read/write/space computed |
| filter | Bloom justified for the miss rate |
| durability | WAL/fsync/replication stated |
| benchmark | measured on target hardware |

## Procedure

1. Provide three workloads, one write-heavy with endurance limits.
2. Baseline vs treatment.
3. Score the amplification arithmetic and the durability claim.

## Status

Unbenchmarked. The endurance case is the discriminating task.
