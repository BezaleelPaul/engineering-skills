# References

- Law, *Simulation Modeling and Analysis* — DES, validation, output analysis.
- Banks et al., *Discrete-Event System Simulation*.
- `res.statistics` — intervals and sampling.
- `ind.operations-research` — optimisation over simulation.
- `performance-engineering` — queueing models as a reference.

## Tool limits

`sim.py` is a single-server FIFO queue with exponential arrivals and service, run
once per invocation from one seed. It does not implement warm-up, replications,
confidence intervals, common random numbers or multi-server models. It is the
validation scaffold: extend it with the method from the procedures, not just with
more detail.
