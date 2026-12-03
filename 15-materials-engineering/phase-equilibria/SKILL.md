---
name: phase-equilibria
description: Read a binary phase diagram and connect it to microstructure - phase rule, tie lines, the lever rule, eutectic classification and TTT/CCT interpretation, with a runnable lever calculator. Use when choosing an alloy composition, predicting phase fractions, explaining a casting microstructure, or planning a heat treatment.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A phase diagram is a map of what exists at equilibrium. This skill reads it
quantitatively and warns where equilibrium is the wrong assumption.

Taxonomy subdomain: `mat.phase-thermodynamics` (prerequisites
`mat.crystal-structure`, `chem.thermodynamics`).

# 2. Prerequisite knowledge

- Gibbs free energy and chemical potential
- Crystal structures and solid solutions
- Reading composition/temperature axes
- Diffusion and nucleation (for non-equilibrium)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify phases and boundaries on a binary diagram |
| 2 Intermediate | Apply the lever rule, classify eutectics, read TTT/CCT |
| 3 Advanced | Model multicomponent equilibria and transformation kinetics |
| 4 Expert | New thermodynamic/kinetic models validated by experiment |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/lever.py    lever rule, eutectic classification
tests/test_lever.py
```

Equilibrium fractions only. Real castings and welds are often far from
equilibrium; the procedure says when to stop trusting the lever rule.

# 5. Engineering methodology

1. **Locate the alloy**: composition and temperature point on the diagram.
2. **Identify the region**: single phase, two-phase, or three-phase line.
3. **Apply the lever rule** only inside a two-phase region.
4. **Check the phase rule**: `F = C − P + 1` at fixed pressure.
5. **Distinguish equilibrium from processing**: TTT/CCT for cooling rates.
6. **Connect fractions to properties**, not just to labels.

# 6. Practical implementation procedures

1. Read the phase boundaries at the temperature of interest.
2. Compute fractions:

   ```sh
   python3 tools/lever.py lever --alloy 30 --alpha 10 --beta 60
   # alpha (10)  60.0%
   # beta  (60)  40.0%
   ```

3. Classify a eutectic alloy:

   ```sh
   python3 tools/lever.py eutectic --alloy 30 --eutectic 40
   # 30 vs eutectic 40: hypoeutectic
   ```

4. If cooling is fast, read the TTT/CCT diagram instead of the equilibrium
   diagram.
5. State the assumption: equilibrium, slow cooling, no segregation.

**Acceptance:** fractions consistent with the tie line, phase rule satisfied,
equilibrium assumption stated.

**Stop condition:** the process is far from equilibrium (fast cooling, welding,
severe segregation) — stop using the lever rule; use TTT/CCT or a kinetic model.
**Rollback:** none; the diagram reading is the artifact.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Fractions don't sum to 1 | arithmetic slip | lever rule is complementary |
| Lever applied in a single-phase region | misread region | only two-phase regions |
| Wrong side of the eutectic | composition vs eutectic | classify first |
| Predicted phases absent | non-equilibrium cooling | check TTT/CCT |
| Fraction used as volume fraction | density differs | convert if needed |
| Diagram for the wrong system | alloying elements ignored | use the actual system |

# 8. Real-world examples

Alloy at 30, phase boundaries at 10 and 60:

```
alpha (10)  60%
beta  (60)  40%
```

The lever rule is the inverse-distance rule: the fraction of a phase is
proportional to the distance from the alloy to the *other* boundary. With a
eutectic at 40, the same alloy is hypoeutectic, so a slow cool gives primary
alpha plus eutectic — a different microstructure from a hypereutectic alloy of
the same phases.

# 9. Safety and reliability considerations

- Equilibrium diagrams do not predict hardness or residual stress after real
  cooling.
- Segregation in castings makes local composition differ from the nominal.
- For pressure-dependent systems, the condensed phase rule (`F = C − P + 1`)
  may not apply.
- Heat-treatment decisions need the TTT/CCT diagram, not just equilibrium.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a diagram and an alloy, the learner identifies regions, computes
  fractions and classifies the eutectic.
- A reviewer can reproduce the fractions from the tie line.

# 11. Sources and attribution

- Porter, Easterling & Sherif, *Phase Transformations in Metals and Alloys* —
  equilibrium, TTT/CCT, transformations.
- Callister & Rethwisch, *Materials Science and Engineering* — phase diagrams and
  the lever rule.
- ASM Handbook, Volume 3 — phase diagram data.

# 12. Competency requirements for progression

- **L1:** read regions and boundaries.
- **L2:** lever rule, eutectic classification, TTT/CCT reading.
- **L3:** multicomponent and kinetic modelling.
- **L4:** new models validated experimentally.
