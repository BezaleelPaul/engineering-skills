---
name: structures
description: Size an aerospace structure against bending and buckling - bending stress, Euler column stability, effective length, fatigue and aeroelastic limits, with a runnable calculator. Use when a thin member carries compression, when a repair changes the effective length, or when a stiffness-driven design is being sized by stress alone.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Aerospace structures are stiffness- and stability-driven as much as strength-driven.
This skill computes bending stress and buckling load, and names the failure modes
that stress alone misses.

Taxonomy subdomain: `aero.structures` (prerequisites `mech.materials-mechanics`,
`mech.statics-dynamics`).

# 2. Prerequisite knowledge

- Bending and shear stress
- Column stability
- Fatigue and damage tolerance
- Aeroelasticity basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute bending stress and identify buckling |
| 2 Intermediate | Euler buckling, effective length, fatigue and margins |
| 3 Advanced | Composite structures, damage tolerance, flutter |
| 4 Expert | New structural concepts with measured weight or life gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/structures.py    bending stress, Euler buckling
tests/test_structures.py
```

Beam and column formulas. Real structures are thin-walled, stiffened and loaded in
combined modes; the tool checks the first-order sizing.

# 5. Engineering methodology

1. **Find the load path** and the internal loads.
2. **Check bending stress** against allowable.
3. **Check compression members for buckling**, not just yield.
4. **Check fatigue** for cyclic loads and damage tolerance.
5. **Check aeroelastic limits** where stiffness drives the design.

# 6. Practical implementation procedures

1. Bending:

   ```sh
   python3 tools/structures.py beam --moment 1000 --c 0.05 --inertia 1e-6
   # stress 5.000e+07 Pa
   ```

2. Buckling:

   ```sh
   python3 tools/structures.py buckling --e 70e9 --inertia 1e-6 --length 2 --k 0.5
   # Pcr 6.909e+05 N  (Le 1.000 m)
   ```

3. Effective length `K` matters: fixed-fixed is four times pinned-pinned.
4. Add a margin for imperfection and load eccentricity.
5. Check fatigue at the stress concentration, not the nominal stress.
6. Verify with a test or a validated finite element model.

**Acceptance:** load path and internal loads stated, bending and buckling checked,
fatigue and aeroelastic limits addressed.

**Stop condition:** the design is stiffness-driven and the required stiffness makes
it too heavy — stop and change the configuration or the material.
**Rollback:** keep the previous structural layout until tested.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Member buckles below yield | stability not checked | Euler with real K |
| Repair fails | effective length changed | recompute K and Pcr |
| Fatigue crack at a hole | stress concentration | radius, cold working |
| Flutter at high speed | stiffness/mass coupling | stiffness, mass balance |
| Weight grows in design | stiffness-driven sizing | change configuration |
| Test article stronger than analysis | conservative assumptions | update the model |

# 8. Real-world examples

A 2 m column with `E = 70 GPa` and `I = 1e-6 m⁴` buckles at 173 kN pinned-pinned
and 691 kN fixed-fixed — a factor of four from the end condition alone. The
effective length is not a detail; it is the design.

Bending stress `M c / I` for 1 kN·m at 50 mm and `1e-6 m⁴` is 50 MPa. If the
allowable is 300 MPa, the static margin looks comfortable; the fatigue margin at a
hole may not.

# 9. Safety and reliability considerations

- Buckling is sudden and gives no warning; compression members need margin.
- Fatigue and damage tolerance are mandatory for primary structure.
- Flutter is catastrophic; stiffness and mass balance are safety items.
- Inspections must target the failure modes the analysis assumes.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a member, the learner checks bending, buckling and fatigue.
- A test or validated FE model confirms the margins.

# 11. Sources and attribution

- Megson, *Aircraft Structures for Engineering Students*.
- Bruhn, *Analysis and Design of Flight Vehicle Structures*.
- `mech.materials-mechanics` — stress and fatigue.
- `aero.aerodynamics` — the loads.

# 12. Competency requirements for progression

- **L1:** bending and buckling basics.
- **L2:** effective length, fatigue, margins.
- **L3:** composites and aeroelasticity.
- **L4:** concepts with measured gains.
