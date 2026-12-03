---
name: gpu-architecture
description: Know why a kernel is fast or slow - SIMT execution and warps, occupancy and latency hiding, memory coalescing, and the roofline bound, with a runnable calculator. Use when a GPU kernel underperforms, when adding threads does not help, or when choosing between compute and bandwidth investment.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A GPU trades latency for throughput: many simple lanes hide memory and dependency
delay. This skill computes whether a kernel is limited by compute or bandwidth and
whether occupancy is high enough to hide latency.

Taxonomy subdomain: `hw.gpu-architecture` (prerequisites
`hw.computer-architecture`, `cs.concurrency`).

# 2. Prerequisite knowledge

- Threads, blocks and scheduling
- Memory hierarchy and caches
- Arithmetic intensity
- Concurrency and synchronisation

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain SIMT, a warp and a block |
| 2 Intermediate | Compute occupancy and roofline bound; fix coalescing |
| 3 Advanced | Design kernels and pipelines under power and memory limits |
| 4 Expert | New accelerator architectures with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/gpu.py    roofline bound and occupancy
tests/test_gpu.py
```

Two first-order models. Real performance needs profiling (Nsight/ROCm), because
stalls, divergence and cache behaviour are not in the formulas.

# 5. Engineering methodology

1. **Compute arithmetic intensity**: FLOPs per byte moved.
2. **Locate the roofline bound**: compute or memory.
3. **Check occupancy**: enough warps to hide latency.
4. **Check coalescing**: adjacent threads should touch adjacent addresses.
5. **Profile** to confirm; optimise the bound you are actually in.

# 6. Practical implementation procedures

1. Roofline:

   ```sh
   python3 tools/gpu.py roofline --peak-tflops 20 --bandwidth-gbs 900 --intensity 5
   # 4.50 TFLOP/s  (memory-bound)
   ```

2. Compute the ridge point: below it, bandwidth is the limit; above it, compute.

   ```sh
   python3 tools/gpu.py roofline --peak-tflops 20 --bandwidth-gbs 900 --intensity 100
   # 20.00 TFLOP/s  (compute-bound)
   ```

3. Occupancy:

   ```sh
   python3 tools/gpu.py occupancy --active-warps 48 --max-warps 64
   # occupancy 75.0%
   ```

4. Increase intensity (tiling, fusion) if memory-bound; increase parallelism if
   latency-bound.
5. Profile; confirm the bound before rewriting.
6. Record the GPU, clocks and achieved versus theoretical bandwidth.

**Acceptance:** intensity and bound computed, occupancy checked, profile confirms.

**Stop condition:** the kernel is memory-bound at peak bandwidth — stop; more
compute will not help. **Rollback:** keep the previous kernel and profile.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| More threads, no speedup | already at peak bandwidth | raise intensity |
| Low achieved bandwidth | uncoalesced access | restructure layout |
| Low occupancy | too many registers/shared memory | reduce per-thread state |
| Divergence | warp lanes take different paths | restructure, predication |
| Occupancy high, still slow | dependency stalls | more ILP |
| Tuned compute, bound is memory | wrong roofline side | measure intensity first |
| Thermal throttling | sustained power | cap clocks, improve cooling |

# 8. Real-world examples

A GPU with 20 TFLOP/s peak and 900 GB/s can move 0.9 TFLOP per 1 GB. At intensity
5 FLOP/byte the roof is 4.5 TFLOP/s: memory-bound. At intensity 100 the roof is the
20 TFLOP/s compute peak.

The ridge point, `20/0.9 ≈ 22` FLOP/byte, is the boundary. Kernels below it should
optimise memory (tiling, fusion, layout); above it, arithmetic. Optimising the wrong
side produces effort without speed.

# 9. Safety and reliability considerations

- GPU memory is finite; check allocations and OOM behaviour.
- Long kernels can trip watchdogs on display GPUs.
- Power and thermal limits throttle sustained throughput.
- Numerical differences between GPU and CPU affect reproducibility.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a kernel, the learner computes intensity, bound and occupancy.
- A profiler shows achieved bandwidth and occupancy on the target.

# 11. Sources and attribution

- Hennessy & Patterson, *Computer Architecture* — GPUs and accelerators.
- Kirk & Hwu, *Programming Massively Parallel Processors*.
- Williams, Waterman & Patterson, *Roofline*.
- `cs.concurrency` — memory models and atomics.

# 12. Competency requirements for progression

- **L1:** SIMT, warp, block.
- **L2:** roofline, occupancy, coalescing.
- **L3:** kernel and pipeline design.
- **L4:** new accelerator architectures.
