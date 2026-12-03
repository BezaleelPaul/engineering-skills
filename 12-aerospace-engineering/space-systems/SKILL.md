---
name: space-systems
description: Budget a mission in velocity and mass - rocket equation, orbital velocity and period, Hohmann transfers and staging, with a runnable calculator. Use when a delta-v budget is asserted, when a payload fraction looks impossible, or when comparing a direct injection with a transfer.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A space mission is a mass budget constrained by the rocket equation. This skill
computes the velocity a manoeuvre costs and the mass ratio it implies.

Taxonomy subdomain: `aero.space-systems` (prerequisites `aero.propulsion`,
`aero.structures`).

# 2. Prerequisite knowledge

- Momentum and the rocket equation
- Orbital mechanics basics
- Staging and mass fractions
- Thermal and power in vacuum

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain an orbit and compute circular velocity |
| 2 Intermediate | Delta-v budget, rocket equation, Hohmann transfer |
| 3 Advanced | Staging optimisation, launch and re-entry, system budgets |
| 4 Expert | Mission architectures with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/space.py    rocket equation, circular orbit, Hohmann transfer
tests/test_space.py
```

Impulsive, two-body arithmetic. Real missions add losses, plane changes, finite
burns and perturbations; the tool gives the budget and its structure.

# 5. Engineering methodology

1. **Write the delta-v budget** for each manoeuvre.
2. **Apply the rocket equation** with the stage's `Isp` and mass fraction.
3. **Stage** when the mass ratio becomes unreasonable.
4. **Check the orbit**: velocity, period and plane.
5. **Budget power, thermal and comms** alongside mass.

# 6. Practical implementation procedures

1. Rocket equation:

   ```sh
   python3 tools/space.py rocket --isp 300 --m0 1000 --mf 100
   # delta-v 6775 m/s  (mass ratio 10.0)
   ```

2. Orbit:

   ```sh
   python3 tools/space.py orbit --altitude 400
   # 7.673 km/s  period 92.4 min
   ```

3. Transfer:

   ```sh
   python3 tools/space.py hohmann --r1 6771 --r2 42164
   # dv1 ...  dv2 ...  total ...
   ```

4. Sum the budget; add margin for losses and reserve.
5. If the mass ratio exceeds what the stage can build, split the mission.
6. Record the assumptions and the margins.

**Acceptance:** delta-v budget, mass ratios and staging stated, orbit and margins
checked.

**Stop condition:** the required mass ratio exceeds the structural capability — stop
and restage or change the mission. **Rollback:** keep the previous budget until
reviewed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Payload fraction impossible | losses ignored | add gravity/drag losses |
| Stage too heavy | no staging | split the budget |
| Wrong transfer time | straight-line assumption | Hohmann/patched conics |
| Plane change free | inclination ignored | budget the plane change |
| Power/thermal late | mass-only design | budget all subsystems |

# 8. Real-world examples

`Isp = 300 s`, mass ratio 10 gives a delta-v of 6,775 m/s. Low Earth orbit needs
about 9,400 m/s including losses, so a single stage at that mass ratio cannot do it —
which is why rockets stage.

A 400 km circular orbit has a velocity of 7.67 km/s and a period of 92.4 minutes.
Those two numbers anchor every low-orbit mission design.

# 9. Safety and reliability considerations

- Range safety and termination are mandatory for launch.
- Staging and separation are single-point failure risks.
- Thermal and power margins drive the mission life.
- Debris and disposal are part of the design, not an afterthought.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a mission, the learner builds the delta-v and mass budget.
- A trajectory simulation confirms the impulsive estimate.

# 11. Sources and attribution

- Wertz & Larson, *Space Mission Analysis and Design* — budgets.
- Sutton & Biblarz, *Rocket Propulsion Elements*.
- `aero.propulsion` — the engine.
- `aero.structures` — the vehicle.

# 12. Competency requirements for progression

- **L1:** orbit and velocity.
- **L2:** delta-v, rocket equation, transfer.
- **L3:** staging and system budgets.
- **L4:** architectures with measured performance.
