---
name: dynamics-control
description: Tune and verify a feedback controller - PID on a first-order plant, steady-state error, overshoot, settling time, saturation and anti-windup, with a runnable simulator. Use when a loop oscillates, a motor never reaches setpoint, or before tuning gains on real hardware.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Control is a model plus a tuning decision plus a safety limit. This skill
simulates first, so the hardware tuning starts from a plausible point.

Taxonomy subdomain: `rob.dynamics-control` (prerequisites `rob.kinematics`,
`ee.electric-machines`).

# 2. Prerequisite knowledge

- First- and second-order systems
- PID terms and their effects
- Stability, damping, steady-state error
- Sampling and discretisation

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain P/I/D effects; tune a simple loop on hardware |
| 2 Intermediate | Model the plant, simulate gains, measure overshoot/settling |
| 3 Advanced | MPC, adaptive/robust control, stability margins |
| 4 Expert | New control methods with proven stability and measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/pid.py    discrete PID on a first-order plant with step metrics
tests/test_pid.py
```

Ideal actuator and sensor. Saturation is modelled with `--limit`; latency and
noise are not.

# 5. Engineering methodology

1. **Identify the plant** (`K`, `τ`) from a step response, not from a guess.
2. **Start with P**, add I to remove offset, D only if needed.
3. **Simulate the gains** and read overshoot/settling.
4. **Respect actuator limits**; add anti-windup.
5. **Tune on hardware with a safe setpoint** and a stop condition.

# 6. Practical implementation procedures

1. Estimate `K` and `τ` from a step test.
2. Simulate P-only:

   ```sh
   python3 tools/pid.py sim --k 2 --tau 0.5 --kp 4 --ki 0 --kd 0
   # steady-state error 0.111 (P alone leaves offset)
   ```

3. Add integral to remove it:

   ```sh
   python3 tools/pid.py sim --k 2 --tau 0.5 --kp 4 --ki 2 --kd 0
   # steady-state error ~0
   ```

4. Check overshoot and settling; reduce gain or add D if oscillatory.
5. Apply the limit and confirm the output stays within actuator range.
6. Move to hardware, starting below the simulated gains.

**Acceptance:** simulated offset/overshoot/settling match the requirement, actuator
limit respected, hardware step test within tolerance.

**Stop condition:** the loop oscillates or saturates at the required gains — stop
and change the plant/actuator, not just the gains. **Rollback:** revert to the
last stable gains; keep the step data.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Never reaches setpoint | P-only offset | add integral |
| Oscillates at every gain | delay or too-high gain | reduce gain, measure delay |
| Winds up after saturation | integral accumulates | anti-windup/clamp |
| Derivative noise | differentiating raw signal | filter or use setpoint weighting |
| Works in sim, not hardware | unmodelled delay/noise | identify delay, add filtering |
| Different behaviour at load | plant gain changes | gain scheduling or robust tuning |

# 8. Real-world examples

Plant `K=2, τ=0.5`, P=4:

```
final 0.889, steady-state error 0.111, no overshoot
```

PI with `ki=2` drives the error to ~0. If `kp` is raised to 20 the response is
faster but overshoots; the limit (`--limit 10`) then becomes the binding constraint
and anti-windup matters.

# 9. Safety and reliability considerations

- Always have a hardware stop independent of the controller.
- Actuator saturation is normal; the controller must handle it explicitly.
- Sampling delay reduces phase margin; measure it.
- A controller tuned at no load may be unstable at full load.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a plant, the learner simulates gains, predicts overshoot/offset, and
  verifies on hardware.
- The step response is recorded with gains and load.

# 11. Sources and attribution

- Ogata, *Modern Control Engineering* — PID and stability.
- Siciliano et al., *Robotics: Modelling, Planning and Control* — robot control.
- Åström & Murray, *Feedback Systems* — practical loop shaping.

# 12. Competency requirements for progression

- **L1:** explain and tune a simple loop.
- **L2:** model, simulate and verify with metrics.
- **L3:** MPC/adaptive control with margins.
- **L4:** new methods with proven stability.
