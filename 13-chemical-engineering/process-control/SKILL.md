---
name: process-control
description: Tune a process loop from measured dynamics - first-order-plus-dead-time models, Ziegler-Nichols and IMC tuning, stability and dead time, cascade and feedforward, with a runnable calculator. Use when a loop oscillates, when tuning is copied from another line, or when dead time makes aggressive tuning unstable.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A process loop is a model plus a tuning decision. This skill turns a step test into
gains and states the trade between speed and robustness.

Taxonomy subdomain: `chem.process-control` (prerequisites `res.statistics`,
`sys.linux-administration`).

# 2. Prerequisite knowledge

- First-order dynamics and dead time
- PID terms and their effects
- Stability and damping
- Sampling and valve characteristics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain P/I/D and identify a dead time |
| 2 Intermediate | Fit FOPDT, tune with ZN or IMC, validate stability |
| 3 Advanced | Cascade, feedforward, model predictive control |
| 4 Expert | Advanced control with measured plant performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/control.py    Ziegler-Nichols and IMC tuning from K, tau, dead time
tests/test_control.py
```

Model-based tuning rules. Real loops have valve nonlinearity, noise and changing
process gain; the rules give a starting point, and the step test decides.

# 5. Engineering methodology

1. **Perform a step test** and fit `K`, `τ` and dead time `θ`.
2. **Check the dead-time ratio** `θ/(θ+τ)`; large means control is hard.
3. **Tune with a rule** (ZN is aggressive, IMC is adjustable).
4. **Test the step response** and the disturbance response.
5. **Detune** until robust to the expected variation.

# 6. Practical implementation procedures

1. Ziegler-Nichols from the reaction curve:

   ```sh
   python3 tools/control.py zn --k 2 --tau 10 --dead 2 --mode pid
   # Kc 3  Ti 4  Td 1  (pid)
   ```

2. IMC with a chosen closed-loop time constant:

   ```sh
   python3 tools/control.py imc --k 2 --tau 10 --dead 2 --lambda 1 --mode pi
   # Kc 1.667  Ti 10
   ```

3. Larger `λ` means slower and more robust; smaller means faster and more sensitive.
4. Check valve saturation and anti-windup.
5. Test a setpoint step and a load disturbance.
6. Record the model, the rule and the response.

**Acceptance:** model fitted, gains computed, stability and robustness tested.

**Stop condition:** the dead time is a large fraction of the time constant and the
loop must be fast — stop and consider feedforward, cascade or a different actuator.
**Rollback:** keep the previous tuning until the new response is verified.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Oscillation at every gain | dead time | detune, feedforward |
| Offset remains | no integral | add I |
| Valve saturates | output limit, windup | anti-windup, limit |
| Noisy output | derivative on noise | filter, reduce D |
| Good on setpoint, poor on load | disturbance path | feedforward |
| Changes with production rate | nonlinear gain | gain scheduling |
| Tuning copied from another line | different dynamics | step test |

# 8. Real-world examples

A process with `K = 2`, `τ = 10 s` and `θ = 2 s` tuned by ZN PID gives
`Kc = 3`, `Ti = 4 s`, `Td = 1 s`. The same loop with IMC and `λ = 1` gives a PI
controller with `Kc ≈ 1.67` and `Ti = 10 s` — slower, and much less sensitive to
the dead time.

The dead-time ratio is `2/12 = 0.17`, moderate. At `θ = 8` the ratio is 0.44 and ZN
would be too aggressive; the honest answer is feedforward or a slower loop.

# 9. Safety and reliability considerations

- A controller is not a safety function; independent trips are required.
- Valve failure position must be defined and tested.
- Anti-windup prevents a saturated controller from overshooting on recovery.
- Loop tuning changes need management of change, like any process change.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a step test, the learner fits the model and computes gains.
- The response is measured on the plant, not only simulated.

# 11. Sources and attribution

- Seborg, Edgar, Mellichamp & Doyle, *Process Dynamics and Control*.
- Åström & Hägglund, *PID Controllers* — tuning and anti-windup.
- `xd.mechatronics` — the loop timing.
- `rob.dynamics-control` — control fundamentals.

# 12. Competency requirements for progression

- **L1:** PID terms and dead time.
- **L2:** FOPDT, ZN/IMC, validation.
- **L3:** cascade, feedforward, MPC.
- **L4:** advanced control with measured results.
