---
name: mechanical-behavior
description: Predict how a material fails before it does - S-N fatigue life, endurance limits, Miner's cumulative damage, creep and fracture toughness, with a runnable calculator. Use when sizing a cyclically loaded part, interpreting a fatigue test, deciding between static and fatigue limits, or checking a life claim.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Strength is not one number. A part can survive a static load and fail after a
million cycles at a third of it. This skill separates the failure modes and
computes the one that governs.

Taxonomy subdomain: `mat.mechanical-behavior` (prerequisite
`mat.phase-thermodynamics`).

# 2. Prerequisite knowledge

- Stress and strain, elastic/plastic behaviour
- Yield, ultimate strength, ductility
- S-N curves and endurance limits
- Creep, fracture toughness, fatigue

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a stress-strain curve; distinguish static from fatigue failure |
| 2 Intermediate | Compute fatigue life, apply Miner's rule, check a life margin |
| 3 Advanced | Damage tolerance, crack growth, creep-fatigue interaction |
| 4 Expert | New failure-prediction models with validated data |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/fatigue.py    Basquin S-N life, Miner cumulative damage
tests/test_fatigue.py
```

Basquin + Palmgren–Miner only. Mean stress, notch effects, surface finish and
variable-amplitude spectra need correction factors and real test data.

# 5. Engineering methodology

1. **Identify the failure mode**: static, fatigue, creep, buckling, corrosion.
2. **Get the right curve**: monotonic for static, S-N for fatigue, creep data for
   high temperature.
3. **Apply corrections** for mean stress, notch, surface and size before using
   handbook values.
4. **Use Miner for spectra**, and treat the result as an estimate, not a proof.
5. **Keep a margin**: fatigue scatter is large; a calculated life of 1.0× is a
   design failure.

# 6. Practical implementation procedures

1. Compute the alternating stress at the critical location.
2. Estimate life from the material's Basquin constants:

   ```sh
   python3 tools/fatigue.py sn --amplitude 200 --sigma-f 900 --b -0.1
   # cycles to failure 1.70253e+06
   ```

3. For a load spectrum, sum damage block by block:

   ```sh
   python3 tools/fatigue.py miner --block 10000:200000 --block 5000:50000
   # total damage 0.15 (limit 1)
   # safe
   ```

4. Apply a design factor (commonly 2–10 on life, depending on consequence).
5. If temperature is high, check creep before fatigue.
6. Record the curve source and corrections.

**Acceptance:** failure mode identified, corrected stress used, damage/margin
stated with a factor.

**Stop condition:** the computed life is within the design factor of the target —
stop and redesign; do not tune constants to pass. **Rollback:** none; the
calculation is the evidence.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Infinite life claimed from one test | endurance limit assumed | verify the material has one |
| Miner sum just under 1.0 | no design factor | apply a life factor |
| Static check passes, part breaks | fatigue ignored | compute cyclic life |
| Mean stress ignored | Goodman/Soderberg needed | apply a mean-stress correction |
| Handbook constants used directly | no notch/surface correction | correct before use |
| Creep ignored at 0.4 Tm | temperature too high for fatigue-only | add creep check |

# 8. Real-world examples

Amplitude 200 MPa, `σ_f' = 900 MPa`, `b = −0.1`:

```
N = 0.5 · (200/900)^(1/−0.1) ≈ 1.70 × 10⁶ cycles
```

Two blocks: 10 000 cycles at 200 000 life and 5 000 at 50 000:

```
D = 0.05 + 0.10 = 0.15
```

That is a safe margin of ~6.7× on damage. A third block of 90 000 at 50 000 life
would push D to 1.95 and predict failure — the spectrum, not the peak load, is
what matters.

# 9. Safety and reliability considerations

- Fatigue scatter is large; a life margin is mandatory, especially for safety
  parts.
- Miner's rule ignores load order and interaction; it is an estimate.
- Surface finish and notches can cut life by an order of magnitude.
- Elevated temperature brings creep and oxidation into the same part.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given an amplitude and constants, the learner computes life and applies a
  design factor.
- Given a spectrum, the learner computes damage and states the margin.

# 11. Sources and attribution

- Shigley, *Mechanical Engineering Design* — fatigue, endurance and Miner.
- Callister & Rethwisch, *Materials Science and Engineering* — mechanical
  behaviour and failure.
- ASTM E466 / E739 — fatigue testing and data analysis practice.

# 12. Competency requirements for progression

- **L1:** read stress-strain and identify failure modes.
- **L2:** compute S-N life and Miner damage with corrections.
- **L3:** damage tolerance and creep-fatigue.
- **L4:** new models validated against test data.
