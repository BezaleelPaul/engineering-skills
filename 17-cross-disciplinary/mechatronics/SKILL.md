---
name: mechatronics
description: Integrate sensing, actuation, compute and control into one working device - loop latency budgets, sampling and actuation timing, noise and grounding, and safety interlocks, with a runnable budget checker. Use when assembling a mechatronic prototype, when a loop misses deadlines, or before integrating subsystems into a product.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A mechatronic system fails at the seams: a sensor sampled too slowly, an actuator
that lags, a compute task that overruns. This skill budgets the loop and makes the
seams explicit.

Taxonomy subdomain: `xd.mechatronics` (prerequisites `el.microcontrollers`,
`rob.dynamics-control`).

# 2. Prerequisite knowledge

- Sensors, actuators and drivers
- Sampling theory and latency
- PID control and stability
- Electrical noise, grounding and shielding

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Wire a sensor and actuator to an MCU and read/command them |
| 2 Intermediate | Budget loop latency, integrate subsystems, test the whole device |
| 3 Advanced | Real-time architecture, fault handling and productisation |
| 4 Expert | Integrated product architectures with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/budget.py    loop latency budget versus period
tests/test_budget.py
```

Steady-state timing budget. Jitter, worst-case execution time and interrupt
latency must be measured; use the tool for planning, then verify.

# 5. Engineering methodology

1. **Start from the control period** required by the dynamics.
2. **Budget the chain**: sense → compute → actuate, including driver delays.
3. **Leave margin** (≤50% of the period is a common planning rule).
4. **Measure jitter**, not just average latency.
5. **Design for failure**: watchdog, limits, safe state.

# 6. Practical implementation procedures

1. Compute the required period from the control bandwidth (≥10× the closed-loop
   bandwidth as a starting rule).
2. Sum the latency chain:

   ```sh
   python3 tools/budget.py check --period 10 --sensor 1 --compute 2 --actuation 1
   # latency 4.00 ms of 10.00 ms (40.0%), margin 1.00 ms, OK
   ```

3. If over budget, reduce compute (algorithm/DMA) or move the loop.
4. Measure actual jitter with a GPIO toggle and a scope.
5. Add watchdog, current limits and a safe state.

**Acceptance:** total latency within the budget with margin, jitter measured, safe
state defined.

**Stop condition:** worst-case latency exceeds the period — stop; a faster CPU is
not a substitute for a real-time architecture. **Rollback:** revert to the last
known-good integration.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Loop misses deadlines occasionally | jitter, not average | measure worst case |
| Oscillation only at load | actuator delay/saturation | include in the model |
| Sensor noise everywhere | grounding/return paths | single-point ground, shielding |
| Missed steps | blocking I/O in the loop | DMA/interrupt-driven |
| Works alone, fails integrated | shared resources/timing | budget the whole chain |
| Random resets | supply droop from motors | separate rails, bulk capacitance |

# 8. Real-world examples

10 ms loop, 1 ms sensor, 2 ms compute, 1 ms actuation:

```
4.0 ms of 10 ms (40%), margin 1 ms against a 50% budget
```

There is room, but not much. Adding a 2 ms vision step pushes it to 6 ms (60%) —
over the planning budget, so the design must move vision off the critical loop or
accept a slower control period.

# 9. Safety and reliability considerations

- A watchdog must reset to a safe state, not resume motion.
- Motor supply droop can reset the controller; separate rails.
- Emergency stop is hardware, independent of software.
- Validate the integrated device, not just each subsystem.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a subsystem list, the learner produces a timing budget and a measurement.
- The integrated device meets the loop period under worst-case load.

# 11. Sources and attribution

- Bolton, *Mechatronics* — integration and system view.
- Horowitz & Hill, *The Art of Electronics* — noise and grounding.
- White, *Making Embedded Systems* — real-time practice.

# 12. Competency requirements for progression

- **L1:** wire and read/command one subsystem.
- **L2:** budget and integrate a complete loop.
- **L3:** real-time architecture and fault handling.
- **L4:** product architecture with measured gains.
