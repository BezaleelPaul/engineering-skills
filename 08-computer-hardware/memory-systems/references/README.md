# References

- Hennessy & Patterson, *Computer Architecture* — caches and virtual memory.
- Jacob, Ng & Wang, *Memory Systems* — DRAM and controllers.
- `hw.computer-architecture` — performance equation.
- `ee.circuit-fundamentals` — the interface.
- `hw.motherboard-design` — routing and power.

## Tool limits

`memory.py` computes AMAT for one level and a two-level hierarchy. It does not model
associativity conflicts, prefetching, DRAM scheduling, coherence traffic or
bandwidth contention. It quantifies the latency term; counters and simulators
supply the rest.
