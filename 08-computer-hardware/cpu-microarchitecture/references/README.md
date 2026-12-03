# References

- Hennessy & Patterson, *Computer Architecture* — pipelines and ILP.
- Shen & Lipasti, *Modern Processor Design* — superscalar and OoO.
- `hw.computer-architecture` — the performance equation.
- `hw.gpu-architecture` — throughput machines.
- `cs.concurrency` — memory model and ordering.

## Tool limits

`cpu.py` uses a scalar CPI model with aggregate stall rates. It does not model
issue width, reorder windows, memory-level parallelism or speculation. It makes the
dominant terms visible; hardware counters are the evidence.
