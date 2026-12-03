# References

- Hennessy & Patterson, *Computer Architecture: A Quantitative Approach*.
- Patterson & Hennessy, *Computer Organization and Design*.
- `el.digital-logic` — logic and registers.
- `hw.cpu-microarchitecture` — the pipeline.
- `hw.memory-systems` — the hierarchy.

## Tool limits

`arch.py` computes the performance equation and a simple stall model. It does not
model superscalar issue, out-of-order execution, branch speculation or cache
behaviour. It makes the first-order terms explicit; the benchmark decides.
