# Fundamentals

## B-tree

A balanced, page-oriented tree. Each node holds up to `f` keys/children, so height
is `ceil(log_f N)` and a lookup reads one page per level:

```
reads ≈ ceil(log_f N) + 1
```

With `f = 100` and `N = 10⁹`, that is 6 reads. High fanout is the whole point:
larger pages buy height, and height is the latency.

Updates happen in place plus a WAL entry; range scans are cheap because leaves are
linked.

## LSM tree

Writes go to a memory table and an append-only log; the table is flushed as an
immutable sorted file (SSTable). Background compaction merges files.

```
read amplification  ≈ levels
write amplification ≈ (size ratio × levels) / 2
```

The trade is structural: fewer levels reduce read cost and raise write cost, and
vice versa. Compaction is the price of sequential writes.

## Bloom filter

A bitset with `k` hash functions answers "definitely not present" without a disk
read:

```
fpr = (1 − e^(−k n / m))^k
k*  = (m/n) ln 2
```

At 10 bits per item the false-positive rate is about 0.8%. For a workload of
mostly misses, that removes almost all the wasted level reads.

## Write-ahead log

Append the change and fsync before acknowledging. Recovery replays the log. An
engine that acknowledges before the log is durable is not durable, regardless of
what the documentation says.

## Row versus column

| Layout | Good at | Bad at |
|---|---|---|
| row | point reads, transactions, narrow writes | wide scans of few columns |
| column | analytics, compression, predicate pushdown | point updates, many columns per row |

Parquet and ORC store column chunks with statistics, so a filter can skip row
groups entirely. That is why analytics engines are columnar.

## Space amplification

Old versions, tombstones and fragmentation consume space until compaction or
vacuum. A store that is fast and full is still broken.

## Choosing

Start from the workload: write rate, read pattern, latency target, retention. The
structure follows; the benchmark confirms.
