# References

- Kleppmann, *Designing Data-Intensive Applications* — replication and consensus.
- Vogels (2009) — eventual consistency.
- Ongaro & Ousterhout — Raft.
- `de.storage-engines` — the local store under the replication.
- `sys.networking` — partitions, latency and failure detection.

## Tool limits

`quorum.py` computes overlap, strong-consistency and failure tolerance for a
steady-state quorum configuration. It does not model sloppy quorums, hinted
handoff, read-repair timing, leader election or network partitions. Those change
the guarantee; the fundamentals name them and the partition test is the evidence.
