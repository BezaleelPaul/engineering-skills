---
name: hydraulics
description: Size drains, channels and pipes - Manning open-channel flow, the rational runoff method, velocity limits and culverts, with a runnable calculator. Use when a drain is sized by roof area alone, when a channel erodes, or when a storm return period needs a flow.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Civil hydraulics is flow in channels and pipes under gravity, plus the rainfall that
feeds them. This skill computes the capacity and the design flow.

Taxonomy subdomain: `civ.hydraulics` (prerequisite `mech.fluid-mechanics`).

# 2. Prerequisite knowledge

- Continuity and energy
- Open-channel flow
- Rainfall intensity and return period
- Pipe and channel materials

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute channel velocity and flow with Manning |
| 2 Intermediate | Rational method, velocity limits, culvert sizing |
| 3 Advanced | Routing, detention, network models with backwater |
| 4 Expert | New drainage systems with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/hydraulics.py    Manning flow, rational runoff
tests/test_hydraulics.py
```

Steady, uniform flow and a lumped runoff method. Real drainage needs a hydrograph,
routing and backwater analysis; the tool gives the capacity and the peak flow.

# 5. Engineering methodology

1. **Choose the design storm** from the return period and the consequence.
2. **Compute the peak flow** with the rational method for small catchments.
3. **Size the channel or pipe** with Manning or the pipe capacity.
4. **Check velocity limits** for erosion and sediment.
5. **Check the hydraulic grade line**, not only capacity.

# 6. Practical implementation procedures

1. Manning:

   ```sh
   python3 tools/hydraulics.py manning --n 0.013 --area 2 --radius 0.5 --slope 0.001
   # Q 3.065 m3/s  V 1.53 m/s
   ```

2. Rational:

   ```sh
   python3 tools/hydraulics.py rational --c 0.6 --intensity 50 --area 2
   # Q ... m3/s
   ```

3. Keep velocity above the self-cleansing minimum and below the erosion limit.
4. Check the tailwater and the outlet condition.
5. Record the storm, coefficients and assumptions.

**Acceptance:** design storm, peak flow, capacity and velocity limits documented.

**Stop condition:** the required capacity needs a velocity that erodes the channel —
stop and change the lining or the slope. **Rollback:** keep the previous design until
modelled and reviewed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Drain surcharges | peak flow underestimated | design storm and C |
| Channel erodes | velocity above limit | lining, drop structure |
| Sediment settles | velocity too low | steeper or self-cleansing |
| Outlet floods | tailwater ignored | backwater analysis |
| Rational method on a large catchment | method limits | hydrograph model |
| Climate factor ignored | historical intensity | update rainfall data |

# 8. Real-world examples

A 2 m² channel with `n = 0.013`, `R = 0.5 m` and `S = 0.001` carries 3.07 m³/s at
1.53 m/s. That is within the erosion limit for a lined channel and above the
self-cleansing minimum for the sediment.

The rational method with `C = 0.6`, 50 mm/h and 2 ha gives 0.167 m³/s. For a small
car park that is a sensible estimate; for a 200 ha catchment it is outside the
method's validity and a hydrograph model is required.

# 9. Safety and reliability considerations

- Design storms are probabilistic; the consequence sets the return period.
- Blockage and debris are common failure modes; design for them.
- Flooding paths and safe exceedance are part of the design.
- Confined-space entry for maintenance needs a procedure.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a catchment, the learner computes peak flow and sizes the channel.
- A hydraulic model or a flow measurement confirms the capacity.

# 11. Sources and attribution

- Chow, *Open-Channel Hydraulics* — Manning and channel design.
- `mech.fluid-mechanics` — pipe flow and losses.
- `civ.transportation` — road drainage.
- `res.statistics` — return periods.

# 12. Competency requirements for progression

- **L1:** Manning flow.
- **L2:** rational method, velocity limits, culverts.
- **L3:** routing and backwater.
- **L4:** new systems with measured performance.
