---
name: distributed-data
description: Reason about replicated data - quorum intersection, consistency models, failure tolerance, partitioning and consensus, with a runnable quorum calculator. Use when deciding R and W, when a read returns stale data, or when explaining what a cluster survives and what it does not.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Replication trades consistency, availability and latency. This skill computes the
quorum arithmetic and names the consistency model, so the trade is a decision
rather than a surprise during an incident.

Taxonomy subdomain: `de.distributed-data` (prerequisites `de.storage-engines`,
`sys.networking`).

# 2. Prerequisite knowledge

- Replication and partitioning
- Consistency models
- Network partitions and failure detection
- Consensus basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain replication and primary/replica reads |
| 2 Intermediate | Choose R/W/N; state consistency and failure tolerance |
| 3 Advanced | Consensus, reconfiguration, multi-region trade-offs |
| 4 Expert | New protocols or systems with measured guarantees |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/quorum.py    overlap, strong consistency and tolerated failures
tests/test_quorum.py
```

Steady-state arithmetic. It does not model sloppy quorums, hinted handoff,
read-repair timing or network partitions; those change the guarantee in ways the
fundamentals describe.

# 5. Engineering methodology

1. **State the requirement**: strong or eventual, read or write heavy.
2. **Choose N, R, W** and check `R + W > N`.
3. **Compute the failures tolerated** for each operation.
4. **Name the consistency model** the user actually gets.
5. **Test a partition**, not just a node failure.

# 6. Practical implementation procedures

1. Check a majority configuration:

   ```sh
   python3 tools/quorum.py check --replicas 3 --read 2 --write 2
   # R+W-N +1  strong yes
   # tolerated failures 1  (read 1, write 1)
   ```

2. Check a low-latency configuration:

   ```sh
   python3 tools/quorum.py check --replicas 5 --read 2 --write 2
   # R+W-N -1  strong no
   ```

3. Use `R + W > N` for read-your-writes-style strong quorums.
4. Account for the write availability: `W = N` tolerates no write failure.
5. State the model: linearizable, sequential, causal, read-your-writes, eventual.
6. Test: kill a node, partition a minority, partition the leader.

**Acceptance:** N/R/W stated with the overlap, failure tolerance computed, the
consistency model named, a partition test performed.

**Stop condition:** the requirement is strong consistency and the configuration
does not intersect — stop and raise W/R or change the protocol. **Rollback:** keep
the previous replication configuration and its test evidence.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Stale read after write | R+W ≤ N | raise R or W, or read from leader |
| Writes fail on one node | W = N | lower W or add replicas |
| Split brain | two leaders, no quorum | quorum-based election |
| Lost update | read-modify-write race | CAS/version or consensus |
| Clock-based ordering wrong | unsynchronised clocks | logical clocks/version vectors |
| Data loss on failover | async replication | sync or quorum acknowledgment |
| "It's consistent" | no model named | state the guarantee precisely |

# 8. Real-world examples

`N=3, R=2, W=2`: the overlap is 1, every read quorum intersects every write
quorum, and one node can fail for both reads and writes. That is the common
majority configuration.

`N=5, R=2, W=2`: overlap is −1. Reads and writes are cheaper and more available,
and a read can miss the latest write entirely. That is a legitimate choice for a
timeline feed and a data-loss bug for a bank balance. The arithmetic does not
choose; the requirement does.

# 9. Safety and reliability considerations

- Test partitions, not just crashes; they are different failures.
- Async replication means acknowledged data can disappear on failover.
- Consensus needs a majority; two of five is not a majority.
- Clock assumptions are a common source of silent corruption.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a requirement, the learner chooses N/R/W and states the guarantee.
- A partition test confirms the behaviour under a minority split.

# 11. Sources and attribution

- Kleppmann, *Designing Data-Intensive Applications* — replication and consensus.
- Vogels (2009), *Eventually Consistent*.
- Ongaro & Ousterhout, *In Search of an Understandable Consensus Algorithm* (Raft).
- `de.storage-engines` — the local store under the replication.

# 12. Competency requirements for progression

- **L1:** replication and replica reads.
- **L2:** quorums, consistency models, failure tolerance.
- **L3:** consensus and multi-region trade-offs.
- **L4:** new protocols with measured guarantees.
