# Procedure: choose and size a store

1. Classify the workload: write rate, point reads, range scans, retention.
2. Choose row or column layout from the access pattern.
3. Compute B-tree height or LSM amplification for the data size.
4. Decide the level ratio and level size from the read/write trade.
5. Add a Bloom filter if misses dominate point reads.
6. Specify the durability path: WAL, fsync, replication.
7. Plan compaction or vacuum capacity.
8. Benchmark on the target hardware with the real workload.
9. Record the model, the configuration and the measurement.

**Acceptance:** workload classified, amplification computed, filter and durability
justified, benchmark recorded.

**Stop:** write amplification exceeds device endurance or compaction budget.

**Rollback:** keep the previous configuration and a restore path.
