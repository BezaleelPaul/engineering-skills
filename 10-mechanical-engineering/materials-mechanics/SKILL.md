---
name: materials-mechanics
description: Size a part under combined loading - axial, bending and torsion stress, principal stresses, von Mises/Tresca failure theories and a yield safety factor, with a runnable calculator. Use when a member carries more than one load type, when choosing a failure criterion, or when checking a hand calculation before release.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Real parts rarely carry one load. This skill combines them correctly, chooses a
failure theory that matches the material, and reports a margin rather than a
verdict.

Taxonomy subdomain: `mech.materials-mechanics` (prerequisites
`mech.statics-dynamics`, `mat.mechanical-behavior`).

# 2. Prerequisite knowledge

- Normal and shear stress, strain
- Section properties (`I`, `J`, `c`)
- Principal stresses and Mohr's circle
- Yield criteria (von Mises, Tresca)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute axial, bending and torsional stress separately |
| 2 Intermediate | Combine into principal/von Mises, apply a safety factor |
| 3 Advanced | Fatigue, creep, buckling and fracture under combined loading |
| 4 Expert | New constitutive or failure models validated by test |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/combined.py    plane-stress principal, max shear, von Mises, safety factor
tests/test_combined.py
```

Linear elastic, plane stress, isotropic material. Stress concentrations and
residual stresses must be applied before the calculation.

# 5. Engineering methodology

1. **Resolve the loads** at the critical section: axial, bending, torsion, shear.
2. **Compute each stress** with the correct section property.
3. **Combine signs correctly** before finding principals.
4. **Choose the failure theory**: von Mises for ductile metals, maximum principal
   stress for brittle materials.
5. **Apply a safety factor** that reflects consequence and uncertainty.
6. **Check the other modes**: fatigue, buckling, deflection.

# 6. Practical implementation procedures

1. Identify the critical section and its properties.
2. Compute `σ_x = axial + bending` and `τ_xy = torsion`.
3. Analyse:

   ```sh
   python3 tools/combined.py analyse --axial 10e6 --bending 50e6 \
       --torsion 40e6 --yield 250e6
   # principal 1 80 MPa, principal 2 -20 MPa
   # von Mises 91.65 MPa, safety factor 2.73
   ```

4. Apply stress-concentration factors for notches.
5. Check fatigue if the load is cyclic (`mat.mechanical-behavior`).
6. Record the criterion, the yield strength source and the safety factor.

**Acceptance:** correct combination, stated failure criterion, safety factor with
justification.

**Stop condition:** the margin is below the required factor, or a non-ductile
material is being judged by von Mises — stop and re-evaluate. **Rollback:** none;
the calculation is the artifact.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Principal stresses swapped | sign convention | tension positive; check ordering |
| von Mises lower than max principal | formula error | σvm ≥ |σ1| for plane stress |
| Safety factor 10 on a ductile part | used yield/σ1 only | use von Mises |
| Brittle part passed | von Mises applied | use max principal stress |
| Notch ignored | nominal stress used | multiply by Kt |
| Units mixed | MPa and Pa | convert before combining |

# 8. Real-world examples

A shaft section with 10 MPa axial tension, 50 MPa bending and 40 MPa torsion,
yield 250 MPa:

```
sigma_x     60 MPa
principal 1 80 MPa, principal 2 −20 MPa
max shear   50 MPa
von Mises   91.65 MPa
safety      2.73
```

von Mises (91.65) is above the largest principal stress (80) and below yield with
a 2.7× margin. If the same section were cast iron, the maximum principal stress
criterion would be the appropriate check, and a tensile principal of 80 MPa would
be compared directly with the tensile strength.

# 9. Safety and reliability considerations

- Stress concentrations and residual stresses are not optional corrections.
- A static margin does not cover fatigue; cyclic loading needs its own check.
- Thin-walled members may buckle before yielding.
- For safety-critical parts, require independent verification and test evidence.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a combined loading case, the learner computes principals and von Mises,
  chooses the criterion and reports the margin.
- A reviewer can reproduce the numbers from the loads and section properties.

# 11. Sources and attribution

- Hibbeler, *Mechanics of Materials* — combined loading and principal stresses.
- Shigley, *Mechanical Engineering Design* — failure theories and factors.
- Callister & Rethwisch, *Materials Science and Engineering* — yield criteria and
  material behaviour.

# 12. Competency requirements for progression

- **L1:** compute individual stresses.
- **L2:** combine, apply a criterion and a factor.
- **L3:** fatigue, buckling and fracture under combined load.
- **L4:** new models validated by experiment.
