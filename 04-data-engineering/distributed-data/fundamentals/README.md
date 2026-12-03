# Fundamentals

## Quorum

With `N` replicas, a write acknowledged by `W` and a read served by `R`:

```
strong consistency (intersection)  ⇔  R + W > N
overlap margin                     =  R + W − N
tolerated node failures            =  N − max(R, W)
```

`R+W = N+1` is the minimum strong configuration; larger gives more read or write
headroom at the cost of the other.

## Consistency models

| Model | Guarantee |
|---|---|
| linearizable | every operation appears atomic, in real-time order |
| sequential | a total order consistent with each process |
| causal | causally related operations seen in order |
| read-your-writes | a client sees its own writes |
| eventual | replicas converge, order unspecified |

"Eventually consistent" is a promise about the limit, not about any particular
read. Name the model the user experiences, not the one the brochure claims.

## CAP and PACELC

During a partition, choose consistency or availability. When there is no
partition, choose latency or consistency. PACELC is the useful version because
most of the time there is no partition and latency still matters.

## Replication

- **Single leader**: simple, strong reads from the leader, failover needed.
- **Multi-leader**: write locally, resolve conflicts.
- **Leaderless quorum**: no failover, read repair, tunable R/W.

## Partitioning

Keys map to partitions; a hot key makes one partition the bottleneck. Rebalancing
moves data and must not lose it. Consistent hashing reduces movement but does not
fix a hot key.

## Consensus

Raft/Paxos need a majority to make progress: `floor(N/2) + 1`. Two of five is not
a majority and cannot elect a leader. Consensus gives a linearizable log at the
cost of a round trip to the majority.

## Clocks

Wall clocks drift and jump. Use logical clocks or version vectors for ordering
causally related events; use bounded clock skew (TrueTime-style) if you need
real-time ordering.

## Failure detection

A timeout is a guess. A slow node looks failed, and a partitioned node looks dead
to one side and alive to the other. Design for both, and test them.
