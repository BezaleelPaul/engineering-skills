---
name: mechanical-cad
description: Produce CAD models and drawings a shop can build from - parametric parts, datum and GD&T, tolerance stack-ups, fits and design-for-manufacture checks, with a runnable stack analyser. Use when creating or reviewing a drawing, choosing a fit, checking a clearance, or converting a concept into a manufacturable part.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A drawing is a contract. This skill makes the contract complete: datums,
tolerances, fits and a stack-up that proves the assembly closes.

Taxonomy subdomain: `mech.cad` (prerequisite `mech.statics-dynamics`).

# 2. Prerequisite knowledge

- Orthographic views and section views
- Dimensions and datums
- GD&T symbols and modifiers (MMC, LMC)
- Tolerance stack-ups and fits (clearance, transition, interference)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Model a part and produce a dimensioned drawing |
| 2 Intermediate | Apply datum scheme and GD&T; prove a stack-up; choose a fit |
| 3 Advanced | Complex assemblies, tolerance allocation, DFM/DFA optimisation |
| 4 Expert | CAD methodology or automation adopted across a team |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/stack.py    worst-case and RSS tolerance stack-up against a target
tests/test_stack.py
```

The stack tool assumes independent, symmetric tolerances. GD&T bonus tolerance
and correlated dimensions need a more detailed analysis.

# 5. Engineering methodology

1. **Design from function**: datums are the surfaces that locate and function.
2. **Model parametrically** so a dimension change propagates.
3. **Dimension for manufacture**, not for CAD convenience.
4. **Prove the stack**: worst case first, statistical only when production
   volume justifies it.
5. **Specify a fit from the function** (sliding, locating, press) and verify it
   with the stack.

# 6. Practical implementation procedures

1. Choose datums A/B/C from the assembly's locating scheme.
2. Apply GD&T to features that affect function; leave cosmetic features loose.
3. Build the tolerance chain and analyse:

   ```sh
   python3 tools/stack.py analyse --dim 10:0.1 --dim -5:0.05 --target 0.2
   # nominal 5
   # worst case 4.85 .. 5.15 (PASS)
   # statistical 4.8882 .. 5.1118 (PASS)
   ```

4. If worst case fails, tighten the dominant contributor or change the fit.
5. Check the drawing set: every feature dimensioned once, no double-dimensioning,
   units and material stated.
6. Review for manufacture: tool access, minimum wall, standard stock.

**Acceptance:** functional datums, complete drawing, stack-up passes worst case,
fit justified by function.

**Stop condition:** the assembly depends on statistical tolerancing at low volume
— stop and tighten the design. **Rollback:** drawings are versioned; supersede,
never overwrite.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Part fits in CAD, not in metal | nominal-only model | model with tolerances / stack-up |
| Double-dimensioned feature | redundant dimensions | dimension from datums once |
| Datum chosen from a non-functional face | convenience | use the locating surface |
| Press fit works once | interference too large | specify fit by ISO/ANSI table |
| Drawing rejected by shop | missing material/finish | complete the title block |
| Tight tolerances everywhere | no allocation | spend tolerance only where function needs it |

# 8. Real-world examples

A clearance chain of `10 ± 0.1` and `−5 ± 0.05` with a 0.2 minimum target:

```
nominal 5
worst case 4.85 .. 5.15 (PASS)
statistical 4.8882 .. 5.1118 (PASS)
```

Increasing the first tolerance to ±0.3 gives worst case `4.65 .. 5.35` — still
above 0.2, but the statistical range tightens less. If the target were 0.35, worst
case would fail while RSS passed; at low volume, the worst case is the one to
believe.

# 9. Safety and reliability considerations

- Tolerance stack-ups assume independence; correlated dimensions need a
  covariance term.
- GD&T must reflect function, not inspection convenience.
- For safety-related parts, require worst-case analysis and independent review.
- Keep revision control on drawings; a superseded drawing on the floor is a
  defect source.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a simple assembly, the learner produces a datum scheme, a drawing and a
  passing worst-case stack.
- A reviewer can trace every dimension to a function and a datum.

# 11. Sources and attribution

- ASME Y14.5 — dimensioning and tolerancing.
- FreeCAD documentation — parametric modelling and drawing workflow.
- Shigley, *Mechanical Engineering Design* — fits and tolerance practice.

# 12. Competency requirements for progression

- **L1:** model and dimension a simple part.
- **L2:** datum scheme, GD&T, stack-up, fit selection.
- **L3:** assembly-level allocation and DFM optimisation.
- **L4:** CAD methodology or automation adopted by a team.
