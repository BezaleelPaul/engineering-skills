---
name: memory-systems
description: Design and diagnose the memory hierarchy - AMAT across cache levels, associativity and replacement, DRAM and HBM bandwidth, coherence and prefetching, with a runnable model. Use when a core is fast but the system is not, when another cache level will not help, or when bandwidth and latency are being confused.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Memory is a hierarchy of trade-offs: small and fast near the core, large and slow
far away. This skill computes the average access time and shows where a change
pays.

Taxonomy subdomain: `hw.memory-systems` (prerequisites `hw.computer-architecture`,
`ee.circuit-fundamentals`).

# 2. Prerequisite knowledge

- Cache organisation: sets, ways, lines
- DRAM organisation and refresh
- Latency versus bandwidth
- Coherence basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain cache hits, misses and AMAT |
| 2 Intermediate | Size caches, compute hierarchy AMAT, reason about bandwidth |
| 3 Advanced | Coherence protocols, memory controllers, HBM integration |
| 4 Expert | New memory architectures with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/memory.py    AMAT for one level and a two-level hierarchy
tests/test_memory.py
```

First-order latency model. It does not model associativity conflicts, prefetch
accuracy, DRAM scheduling or coherence traffic; counters and simulators do.

# 5. Engineering methodology

1. **Separate latency from bandwidth**: they need different fixes.
2. **Compute AMAT**; identify which term dominates.
3. **Reduce misses** (capacity, conflict, compulsory) before adding levels.
4. **Check the working set** against cache size.
5. **Measure with counters**: MPKI, stall cycles, achieved bandwidth.

# 6. Practical implementation procedures

1. Single level:

   ```sh
   python3 tools/memory.py amat --hit 4 --miss-rate 0.05 --miss-penalty 100
   # AMAT 9.00 cycles
   ```

2. Two levels:

   ```sh
   python3 tools/memory.py hierarchy --l1-hit 4 --l1-miss 0.05 \
     --l2-hit 12 --l2-miss 0.2 --memory 200
   # AMAT 6.60 cycles  global miss 0.0100
   ```

3. Compare with a single level at the same global miss rate; the L2 is worth it
   only if it lowers AMAT.
4. If misses dominate, improve locality before adding capacity.
5. For bandwidth-bound work, compute bytes per second and compare with the DRAM
   peak.
6. Record the configuration and counters.

**Acceptance:** latency and bandwidth separated, AMAT computed, dominant term
identified.

**Stop condition:** the workload is bandwidth-bound at peak — stop; a larger cache
will not add bandwidth. **Rollback:** keep the previous configuration and counters.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Bigger cache, no gain | working set already fits | profile misses |
| Fast core, slow system | memory latency | prefetch, more MLP |
| Bandwidth-bound claimed | latency measured | compute bytes/s |
| Another level hurts | added latency | check AMAT, not hit rate |
| Coherence traffic overloads | false sharing | pad, partition |
| TLB misses ignored | large working set | huge pages |

# 8. Real-world examples

L1 at 4 cycles with a 5% miss rate and a 100-cycle penalty gives AMAT 9 cycles. Add
an L2 at 12 cycles with a 20% local miss rate:

```
AMAT = 4 + 0.05 × (12 + 0.2 × 200) = 6.6 cycles
```

The L2 cuts AMAT by 27% even though every L2 access costs more than an L1 hit. The
hit rate alone would not show that.

# 9. Safety and reliability considerations

- ECC and scrubbers protect against DRAM errors; check the policy.
- Rowhammer-class effects need refresh and mitigation.
- Memory ordering affects correctness in concurrent code.
- Thermal throttling of memory lowers bandwidth under sustained load.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a hierarchy, the learner computes AMAT and predicts a change.
- Counters show MPKI and stall cycles before and after.

# 11. Sources and attribution

- Hennessy & Patterson, *Computer Architecture* — caches and memory.
- Jacob, Ng & Wang, *Memory Systems: Cache, DRAM, Disk*.
- `ee.circuit-fundamentals` — the electrical interface.
- `hw.computer-architecture` — the performance equation.

# 12. Competency requirements for progression

- **L1:** hits, misses, AMAT.
- **L2:** hierarchy sizing and bandwidth reasoning.
- **L3:** coherence and memory controllers.
- **L4:** new memory architectures.
