# References

- Hennessy & Patterson, *Computer Architecture* — GPUs and accelerators.
- Kirk & Hwu, *Programming Massively Parallel Processors*.
- Williams et al., *Roofline* — the model.
- `cs.concurrency` — memory models and atomics.
- `hw.thermal-mechanical` — why sustained clocks fall.

## Tool limits

`gpu.py` computes the roofline bound and occupancy from supplied counts. It does not
profile, model divergence, cache hit rates or instruction mix, and ignores
multi-kernel overlap. It tells you which roof you are under; the profiler tells you
how close you are to it.
