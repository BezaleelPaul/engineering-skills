# References

- Gunther, *Guerrilla Capacity Planning* — USL and capacity.
- Gregg, *Systems Performance* — measurement, profiling, tools.
- Little's law and M/M/1 — queueing foundations.
- `cs.algorithms` — the complexity of the hot path.
- `sys.linux-administration` — the platform under measurement.

## Tool limits

`perf.py` computes Amdahl, USL and M/M/1 closed forms. It does not profile, does
not model multi-class or networked queues, and assumes exponential service for
M/M/1. The models bound the problem and expose the non-linearity; the measurement
is still the evidence.
