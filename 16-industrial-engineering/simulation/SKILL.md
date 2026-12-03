---
name: simulation
description: Build a simulation you can trust - discrete-event models, random seeds and reproducibility, validation against a closed-form case, warm-up and confidence intervals, with a runnable queue simulator checked against M/M/1. Use when a system has no formula, when a simulation "proves" a change, or when the numbers move every run.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A simulation is an experiment on a model. Its output is evidence only if the model
is valid, the randomness is controlled and the result has an interval. This skill
builds the smallest complete example and validates it against theory.

Taxonomy subdomain: `ind.simulation` (prerequisites `res.statistics`,
`ind.operations-research`).

# 2. Prerequisite knowledge

- Probability distributions
- Discrete-event mechanics
- Confidence intervals
- Queueing theory (M/M/1 as a reference)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain entities, events and a run |
| 2 Intermediate | Build a validated DES; seeds, warm-up, intervals |
| 3 Advanced | Complex systems, variance reduction, optimisation |
| 4 Expert | Simulation methods or studies with measured decision value |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/sim.py    single-server DES with M/M/1 comparison
tests/test_sim.py
```

A queue simulator. The model is deliberately simple because the point is the
method: validate against theory, then extend.

# 5. Engineering methodology

1. **State the question** and the output measure.
2. **Build the simplest model** that answers it.
3. **Validate against a case with a known answer.**
4. **Control randomness**: seed, warm-up, multiple replications.
5. **Report an interval**, not a single run.
6. **Change one thing** and compare with the same seeds.

# 6. Practical implementation procedures

1. Run the simulator and compare with theory:

   ```sh
   python3 tools/sim.py queue --arrival 0.8 --service 1.0 --customers 50000 --seed 1
   # sim wait 3.6940  theory 4.0000  util 0.795
   ```

2. A 7% gap at 80% utilisation is expected sampling noise; a 50% gap is a bug.
3. Increase customers and re-check; the estimate should converge.
4. Run several seeds and report the mean and interval.
5. Discard warm-up if the initial state is empty and the measure is a steady state.
6. Compare scenarios with common random numbers to reduce noise.
7. Record model, seed set, run length and assumptions.

**Acceptance:** question stated, model validated against theory, seeds and run
length recorded, interval reported.

**Stop condition:** the model cannot reproduce a known case — stop; a simulation
that fails validation is a random-number generator with a plot. **Rollback:** keep
the previous model and results until the new one validates.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Every run gives a different answer | one seed, no interval | replications + CI |
| Simulation "proves" a 1% gain | noise larger than effect | common random numbers |
| Steady state measured from empty | no warm-up | discard warm-up |
| Result never matches theory | model bug | validate a known case |
| Runtime too long | unnecessary detail | simplify the model |
| Distribution assumed, not fitted | convenience | fit and test the input |
| Scenario compared on different seeds | confounded variance | same seeds |

# 8. Real-world examples

At `ρ = 0.8`, M/M/1 predicts a mean wait of 4.0. A 50,000-customer run gives 3.69
with utilisation 0.795. Both are consistent: the finite run has sampling error, and
the utilisation estimate itself is below 0.8.

Run the same model at 90% utilisation and the wait rises to 9; the interval widens
too, because the system is closer to instability. That widening is information, not
noise to be hidden.

# 9. Safety and reliability considerations

- Simulations of safety systems must include the failure modes, not just the
  normal flow.
- Random seeds are part of the record; an unreproducible result is an anecdote.
- Validate against reality where possible, not only against theory.
- Report the model's assumptions alongside the number.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a queue, the learner validates the simulator against M/M/1.
- A scenario comparison reports an interval and uses common seeds.

# 11. Sources and attribution

- Law, *Simulation Modeling and Analysis* — DES, validation, intervals.
- Banks et al., *Discrete-Event System Simulation*.
- `res.statistics` — sampling and confidence.
- `ind.operations-research` — optimisation over simulation.

# 12. Competency requirements for progression

- **L1:** entities, events, runs.
- **L2:** validated DES, seeds, warm-up, intervals.
- **L3:** complex systems and variance reduction.
- **L4:** methods or studies with measured decision value.
