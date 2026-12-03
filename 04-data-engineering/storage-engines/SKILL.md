---
name: storage-engines
description: Choose and reason about how data is stored - B-tree height and page fanout, LSM compaction and read/write amplification, Bloom filters, WAL and columnar formats, with a runnable calculator. Use when a write-heavy store degrades, when a point lookup is slower than expected, or when choosing between a row store and a columnar format.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A storage engine trades read amplification, write amplification and space. This
skill computes those trades from fanout and level size so the choice is explicit.

Taxonomy subdomain: `de.storage-engines` (prerequisites `de.relational-modeling`,
`sys.linux-administration`).

# 2. Prerequisite knowledge

- Pages, blocks and B-trees
- Sequential versus random I/O
- Write-ahead logging
- Compression basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain row vs column layout and the role of an index |
| 2 Intermediate | Size a B-tree/LSM store; reason about amplification; choose a format |
| 3 Advanced | Engine tuning, compaction policy, tiered storage |
| 4 Expert | New engines or formats with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/store.py    B-tree height, LSM amplification, Bloom false-positive rate
tests/test_store.py
```

Closed-form models. Real engines add caching, compression, concurrency and
compaction scheduling; the tool gives the order of magnitude and the trade.

# 5. Engineering methodology

1. **Classify the workload**: point reads, range scans, writes, space.
2. **Choose the structure**: B-tree for read-mostly and in-place updates; LSM for
   write-heavy and sequential writes.
3. **Compute amplification** before benchmarking.
4. **Reduce reads with a filter** (Bloom) where misses dominate.
5. **Choose the format** by access pattern: row for transactions, column for scans.

# 6. Practical implementation procedures

1. B-tree height for a row count and fanout:

   ```sh
   python3 tools/store.py btree --rows 1000000000 --fanout 100
   # levels 5  reads 6
   ```

2. LSM amplification:

   ```sh
   python3 tools/store.py lsm --rows 1000000000 --level-size 1000000 --fanout 10
   # levels 4  read amp 4  write amp 20.0
   ```

3. Bloom filter for a point-lookup workload:

   ```sh
   python3 tools/store.py bloom --items 1000000 --bits-per-item 10
   # false positive rate 0.8193%  k 6.93
   ```

4. Choose the level size to trade write amplification against read amplification.
5. Use a WAL for durability before acknowledging a write.
6. For analytics, prefer a columnar format with predicate pushdown.

**Acceptance:** workload classified, structure chosen with amplification numbers,
filter and format justified, durability mechanism stated.

**Stop condition:** write amplification exceeds the device's endurance or the
compaction budget — stop and change the level ratio or the engine. **Rollback:**
keep the previous store configuration and a restore path.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Writes slow under load | compaction backlog | more compaction threads, larger levels |
| Point reads slow | too many levels / no filter | Bloom filter, tune level ratio |
| Space amplification grows | tombstones not compacted | compaction policy |
| Range scan slow in column store | tiny row groups | larger groups, sort order |
| Index not used | low selectivity | scan is cheaper; accept it |
| Data lost on crash | no WAL / fsync policy | durable write path |
| SSD wears out | write amplification | larger memtable, fewer levels |

# 8. Real-world examples

A B-tree over 10⁹ rows with 100-way pages is 5 levels deep and needs 6 page reads
per lookup, only the first of which is likely cached. That is the entire argument
for a high fanout: page size buys height.

An LSM with a 10:1 size ratio over the same data has 4 levels, 4 worst-case reads
and write amplification of about 20. The read cost is paid per lookup; the write
cost is paid per byte written, forever. A Bloom filter at 10 bits per item cuts the
false-positive rate to 0.8% for about 1.25 bytes per key, which is why almost every
LSM store ships one by default.

# 9. Safety and reliability considerations

- Durability is a write-path property; check fsync and replication before claiming
  it.
- Compaction competes for I/O with serving; bound it.
- Backups and restores are part of the engine choice, not an afterthought.
- Encryption at rest and key rotation are storage concerns.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a workload, the learner computes amplification and justifies the structure.
- A benchmark confirms the predicted read/write trade.

# 11. Sources and attribution

- Kleppmann, *Designing Data-Intensive Applications* — B-trees, LSM, WAL.
- O'Neil et al., *The Log-Structured Merge-Tree* — the LSM paper.
- Bloom (1970), *Space/time trade-offs in hash coding*.
- `de.relational-modeling` — the schema being stored.

# 12. Competency requirements for progression

- **L1:** row vs column, index role.
- **L2:** amplification, filters, format choice, durability.
- **L3:** compaction policy and engine tuning.
- **L4:** new engines or formats with measured gains.
