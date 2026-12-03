---
name: geotechnical
description: Size a foundation on real soil - Terzaghi bearing capacity, allowable pressure with a factor, settlement and groundwater, with a runnable calculator. Use when a footing is sized by rule of thumb, when settlement rather than strength governs, or when the water table changes the answer.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Geotechnical design has two limits: the soil must not fail and must not settle too
much. This skill computes the bearing capacity and frames the settlement check.

Taxonomy subdomain: `civ.geotechnical` (prerequisites `civ.structural-analysis`,
`mech.fluid-mechanics`).

# 2. Prerequisite knowledge

- Soil classification and strength
- Effective stress and pore pressure
- Bearing capacity theory
- Consolidation and settlement

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain bearing capacity and a factor of safety |
| 2 Intermediate | Terzaghi capacity, allowable pressure, settlement estimate |
| 3 Advanced | Piles, retaining walls, slope stability, numerical analysis |
| 4 Expert | New foundations or ground improvement with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/geo.py    Terzaghi bearing capacity for a strip footing
tests/test_geo.py
```

A strip-footing formula. Real design needs site investigation, shape/depth factors,
settlement analysis and groundwater; the tool gives the first-order capacity.

# 5. Engineering methodology

1. **Investigate the ground**: boreholes, SPT/CPT, groundwater.
2. **Choose the strength parameters** for the design case.
3. **Compute bearing capacity** with a factor of safety.
4. **Check settlement**; it often governs for granular soils.
5. **Check groundwater and uplift**; the water table changes effective stress.

# 6. Practical implementation procedures

1. Bearing capacity:

   ```sh
   python3 tools/geo.py bearing --c 10 --phi 30 --gamma 18 --b 1.5 --df 1
   # qu 935 kPa  qa 312 kPa  (Nc 30.1, Nq 18.4)
   ```

2. Allowable pressure is `qu / factor`, with the factor from the code and the
   consequence.
3. Check settlement at the working load; 25 mm is a common limit for framed
   structures.
4. Check the water table and the construction case (excavation, uplift).
5. Record the investigation, parameters and assumptions.

**Acceptance:** investigation and parameters stated, capacity with a factor,
settlement and groundwater checked.

**Stop condition:** settlement exceeds the limit at the allowable pressure — stop
and change the foundation type or improve the ground. **Rollback:** keep the previous
foundation until verified.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Footing settles | settlement not checked | consolidation analysis |
| Bearing failure | factor too low | increase size or factor |
| Uplift | water table ignored | buoyancy and anchorage |
| Differential settlement | varying soil | raft/piles, uniform pressure |
| Slope fails | groundwater and strength | drainage, stability analysis |
| Parameters from a table | no site investigation | test the ground |

# 8. Real-world examples

A strip footing 1.5 m wide at 1 m depth on soil with `c = 10 kPa`, `φ = 30°` and
`γ = 18 kN/m³` has an ultimate capacity of about 935 kPa. With a factor of 3 the
allowable is 312 kPa.

That is a strength number. A 300 kPa pressure on a compressible clay would still
settle far more than 25 mm — and settlement, not bearing, would govern the design.

# 9. Safety and reliability considerations

- Ground conditions vary between boreholes; investigate enough.
- Excavations need support and dewatering; they are temporary works with hazards.
- Groundwater changes effective stress and buoyancy.
- Settlement damages services and finishes before it endangers structure.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given soil parameters, the learner computes capacity and checks settlement.
- A plate load test or monitoring confirms the design.

# 11. Sources and attribution

- Das, *Principles of Foundation Engineering*.
- Terzaghi, Peck & Mesri, *Soil Mechanics in Engineering Practice*.
- `mech.fluid-mechanics` — seepage and effective stress.

# 12. Competency requirements for progression

- **L1:** capacity and factor.
- **L2:** Terzaghi, allowable, settlement.
- **L3:** piles, walls and slopes.
- **L4:** new foundations with measured performance.
