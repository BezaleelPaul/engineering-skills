# Procedure: optimise a GPU kernel

1. Compute arithmetic intensity from the algorithm.
2. Locate the roofline bound.
3. Check occupancy from the achieved active warps.
4. Check coalescing and transaction counts.
5. Profile to confirm the bound.
6. If memory-bound: tile, fuse, improve layout.
7. If latency-bound: raise occupancy or ILP.
8. If compute-bound: reduce work or use specialised units.
9. Re-measure; record GPU, clocks and achieved bandwidth.

**Acceptance:** intensity and bound computed, occupancy checked, profile confirms.

**Stop:** at peak bandwidth on a memory-bound kernel.

**Rollback:** keep the previous kernel and profile.
