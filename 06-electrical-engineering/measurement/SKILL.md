---
name: measurement
description: Report a measurement with an uncertainty instead of a bare number - type A/B components, root-sum-square combination, coverage factors and an error budget built from instrument specs. Use when reporting a measured value, comparing a measurement to a tolerance, calibrating a setup, or deciding whether a difference is real.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A measurement without an uncertainty is incomplete. This skill builds the budget,
combines the components correctly, and states what the number means.

Taxonomy subdomain: `ee.measurement` (prerequisite `ee.circuit-fundamentals`).

# 2. Prerequisite knowledge

- Accuracy vs precision, resolution, repeatability
- Standard deviation and standard error
- Rectangular and triangular distributions
- Calibration and traceability

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Record a value with units and resolution |
| 2 Intermediate | Build an uncertainty budget, combine components, report expanded uncertainty |
| 3 Advanced | Design calibration chains and uncertainty budgets for a lab |
| 4 Expert | Metrology methods or standards adopted as a reference |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/uncertainty.py    combine type A/B components, coverage factor
tests/test_uncertainty.py
```

Type A components are standard uncertainties from repeated observations. Type B
bounds are converted with the distribution divisor (√3 rectangular, √6
triangular). Components combine in root-sum-square.

# 5. Engineering methodology

1. **List every component**: repeatability, instrument accuracy, resolution,
   temperature, loading, reference standard.
2. **Classify** each as type A (statistical) or type B (specification/assumption).
3. **Convert to standard uncertainty** before combining.
4. **Combine by RSS** (independent components).
5. **Expand** by the coverage factor and state it (k=2 ≈ 95%).
6. **Compare with tolerance** using the expanded value, not the bare reading.

# 6. Practical implementation procedures

1. Take at least 10 repeated readings; compute the standard error for type A.
2. Read the instrument accuracy as `% of reading + counts`.
3. Combine:

   ```sh
   python3 tools/uncertainty.py combine --value 5 --u 0.1,0.2,0.05
   # standard uncertainty 0.229129
   # expanded (k=2)       0.458258
   # relative             4.5826% of 5
   ```

4. Decide: is the tolerance larger than the expanded uncertainty? If not, the
   measurement cannot judge the tolerance.
5. Report `value ± U (k=2)`, with the components listed.

**Acceptance:** every component named and classified, U stated with k, tolerance
larger than U (or the limitation stated).

**Stop condition:** the tolerance is smaller than U — stop and improve the
measurement, do not report pass/fail. **Rollback:** keep raw readings; a
recomputed budget without them is not reproducible.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "5.00 V" with no uncertainty | incomplete report | add U and k |
| Adding uncertainties linearly | wrong combination | RSS for independent |
| Using expanded U as a divisor | unit error | compare like with like |
| Resolution ignored | small term but real | include half-LSB |
| Difference declared real | U larger than the difference | state inconclusive |
| Budget changes every run | components not recorded | keep the list |

# 8. Real-world examples

Three independent components of 0.10, 0.20 and 0.05:

```
standard uncertainty 0.2291
expanded (k=2)       0.4583
relative             4.58% of 5
```

If the tolerance is ±1%, this measurement cannot decide it: 4.58% > 1%. The
correct action is a better instrument or more averaging, not a confident verdict.

# 9. Safety and reliability considerations

- Never imply more precision than the budget supports.
- Calibration traceability is part of the uncertainty, not an optional extra.
- Loading effects (meter impedance, probe capacitance) belong in the budget.
- For safety-critical limits, use guard bands: compare against tolerance minus U.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given repeated readings and a datasheet, the learner produces a full budget and
  a correct pass/fail/inconclusive verdict.
- A reviewer can recompute U from the listed components.

# 11. Sources and attribution

- JCGM 100:2008 (GUM) — the uncertainty framework.
- NIST SP 811 / GUM guidance — practical conversion and reporting.
- Horowitz & Hill, *The Art of Electronics* — measurement practice.

# 12. Competency requirements for progression

- **L1:** record values with units and resolution.
- **L2:** build and combine a budget; report U with k.
- **L3:** design calibration chains and lab budgets.
- **L4:** metrology methods adopted as reference.
