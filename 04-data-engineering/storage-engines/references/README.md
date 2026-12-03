# References

- Kleppmann, *Designing Data-Intensive Applications* — B-trees, LSM, WAL.
- O'Neil et al. (1996) — the LSM-tree paper.
- Bloom (1970) — Bloom filters.
- `de.relational-modeling` — the schema and access keys.
- `sys.linux-administration` — filesystems, I/O and durability.

## Tool limits

`store.py` computes closed-form height, amplification and Bloom false positives. It
does not model caching, compression, concurrency, compaction scheduling or device
behaviour. Real measurements on the target hardware remain the evidence; the model
tells you which number to watch before you benchmark.
