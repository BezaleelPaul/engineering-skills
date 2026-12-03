---
name: applied-physics
description: Check engineering quantities before trusting them - dimensional analysis, unit conversion and order-of-magnitude estimation for mechanics, electricity and thermodynamics. Use when a calculation's units look wrong, when converting eV/kWh/hp/psi, when sanity-checking a design number, or before escalating a result into a specification.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Every engineering number carries a dimension. This skill makes dimensional
consistency a mechanical check rather than a habit, and gives a small tool for
conversions that are usually done wrong by hand.

Taxonomy subdomain: `xd.applied-physics` (foundation for `ee.*`, `mech.*`,
`mat.*`). This skill is the prerequisite the competency graph flagged as missing.

# 2. Prerequisite knowledge

- SI base units and prefixes (k, m, µ, n, G)
- Algebra: rearranging equations, powers
- The three quantities that dominate design checks: force, energy, power
- `tool.measurement` for the experimental side

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Name SI units, convert within a dimension, check homogeneity |
| 2 Intermediate | Estimate magnitudes, verify a design calculation dimensionally, spot a wrong unit before building |
| 3 Advanced | Derive coupled multi-physics models and identify dominant error terms |
| 4 Expert | Establish new models or measurement methods |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/quantities.py    dim / check / convert, 7 SI base dimensions
tests/test_quantities.py
```

No third-party packages. The unit table is deliberately small and explicit;
extend it rather than guessing a factor.

# 5. Engineering methodology

1. **Write the quantity with its unit.** A number without a unit is not a result.
2. **Check homogeneity first.** If the dimensions do not match, the algebra is
   wrong and no amount of arithmetic will fix it.
3. **Estimate the magnitude before the precise calculation.** A 3-order error is
   a design error, not a rounding error.
4. **Convert at the boundary, once.** Keep one unit system inside a calculation.
5. **Record the assumption** that makes the estimate valid (efficiency, load
   factor, temperature).

# 6. Practical implementation procedures

1. Write each input as `value unit`.
2. Verify each derived expression dimensionally:

   ```sh
   python3 tools/quantities.py check "V*A" "W"
   # V*A -> kg*m^2*s^-3
   # W   -> kg*m^2*s^-3
   # MATCH
   ```

3. Convert only when the dimension is identical:

   ```sh
   python3 tools/quantities.py convert 1 kWh J
   # 1 kWh = 3600000 J
   ```

4. Estimate the result to one significant figure and compare with the computed
   value; a factor > 3 difference needs an explanation.
5. State the dominant uncertainty and whether the conclusion survives it.

**Acceptance:** every equation used is dimensionally consistent, conversions are
explicit, and the computed value is within one order of magnitude of the
estimate.

**Stop condition:** dimension mismatch or a 10× disagreement with the estimate —
stop and re-derive. **Rollback:** none; the artifact is a calculation, and a
rejected calculation is a valid outcome.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Energy result 3600× too large | used W where Wh was meant | `kWh` is energy; `kW` is power |
| Pressure off by 14.7× | used psi as Pa | convert explicitly |
| "12 V × 20 A = 240 kWh" | unit written from memory | run `check "V*A" "W"` |
| Efficiency assumed 100% | ideal calculation | apply η and state it |
| Temperature math wrong | treated °C as absolute | convert to K before ratios |
| Tiny result | mm used where m expected | check the factor, not just the number |

# 8. Real-world examples

A rack at 12 V drawing 20 A:

```sh
python3 tools/quantities.py check "12*V*20*A" "W"
# 12*V*20*A -> kg*m^2*s^-3
# W         -> kg*m^2*s^-3
# MATCH
```

240 W per rack, 10 racks = 2.4 kW; over 24 h that is 57.6 kWh, and essentially
all of it becomes heat inside the room. The dimensional check catches the
classic `kW`/`kWh` confusion before it reaches a cooling specification.

# 9. Safety and reliability considerations

- A dimensional match does not make a design safe: 240 W at 12 V is 20 A, which
  may exceed a connector rating even though the arithmetic is right.
- Convert to base SI before mixing units from datasheets (mils, hp, BTU).
- Temperature: use kelvin for ratios and gas laws; °C for absolute levels only.
- State efficiency and load factor assumptions; they dominate real systems.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a design calculation, the learner finds a seeded unit error and shows
  the corrected dimension.
- A conversion chain (eV → J → kWh) round-trips within 0.1%.

# 11. Sources and attribution

- *The Feynman Lectures on Physics*, Vol. I–II — physical reasoning and
  magnitudes.
- NIST SI Brochure (9th ed.) — base units, derived units and prefixes.
- ESR taxonomy: `xd.applied-physics`, prerequisite for `ee.circuit-fundamentals`
  and `mech.statics-dynamics`.

# 12. Competency requirements for progression

- **L1:** name units and convert within a dimension.
- **L2:** verify a design calculation and defend an order-of-magnitude estimate.
- **L3:** build and validate a coupled multi-physics model.
- **L4:** establish a new model or measurement method.
