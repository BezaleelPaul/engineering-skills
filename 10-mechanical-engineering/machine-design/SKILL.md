---
name: machine-design
description: Size machine elements so they survive - bearing L10 life and required rating, shaft and fastener loads, fits and tolerance stack-ups, with a runnable bearing calculator. Use when selecting a bearing for a load and life, checking a shaft, or explaining why a cheaper bearing fails early.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Machine design is the selection and proportioning of standard elements — bearings,
shafts, fasteners, seals — so the assembly meets a life and a load with a stated
margin. This skill makes the life calculation explicit.

Taxonomy subdomain: `mech.machine-design` (prerequisites `mech.materials-mechanics`,
`mech.statics-dynamics`).

# 2. Prerequisite knowledge

- Stress and deflection under combined loads
- Fatigue and safety factors
- Fits, tolerances and standard parts
- Lubrication and wear

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Select a bearing or fastener for a load; explain fits |
| 2 Intermediate | Size a shaft/gearbox to a life target; check strength and deflection |
| 3 Advanced | Fatigue, wear, vibration and manufacturability; tolerance stack-ups |
| 4 Expert | New elements or methods with measured reliability gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/bearing.py    L10 rating life and required dynamic load rating
tests/test_bearing.py
```

Basic rating life only. It does not include the life modification factor for
lubrication and contamination (ISO 281 `a_ISO`), nor the equivalent load for
combined radial and axial loads — those are inputs you compute or look up.

# 5. Engineering methodology

1. **State the duty**: load, speed, hours, environment.
2. **Compute the equivalent load** `P` for the actual radial/axial combination.
3. **Choose a target life** from the application, not from habit.
4. **Select the bearing** whose `C` meets the required life.
5. **Check the shaft** for strength and deflection, and the fit for the load.
6. **Record the assumption set**; a bearing life is only as good as `P` and the
   duty cycle.

# 6. Practical implementation procedures

1. Build the load spectrum; compute `P` for each condition.
2. Compute life for a candidate bearing:

   ```sh
   python3 tools/bearing.py life --c 30000 --p 5000 --speed 1500
   # C/P 6.000, L10 216.0 million revolutions, L10h 2400 hours
   ```

3. Or solve for the rating needed:

   ```sh
   python3 tools/bearing.py required --life 20000 --p 5000 --speed 1500
   # required C 60822 N for 20000 h
   ```

4. Use exponent 3 for ball bearings and 10/3 for roller bearings.
5. Check the static rating for shock loads and the fit for the rotating ring.
6. Verify deflection and stress on the shaft separately.

**Acceptance:** duty stated, `P` justified, life or required `C` computed, shaft and
fit checked.

**Stop condition:** the required `C` exceeds what fits in the envelope — stop and
change the layout or the duty, not the exponent. **Rollback:** keep the previous
element until the new selection is verified on the duty cycle.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Bearing fails early | load underestimated | measure or compute `P`, include shock |
| Life far off catalogue | speed or duty wrong | use the real cycle, not the peak |
| Ball formula on roller | exponent mismatch | 10/3 for roller |
| Fit spins on the shaft | wrong fit for rotating load | tighter fit on the rotating ring |
| Shaft breaks at a step | stress concentration | radius, undercut, material |
| Life fine, noise high | lubrication or misalignment | check lubricant and alignment |
| Cheapest bearing chosen | purchase price only | compare life per cost |

# 8. Real-world examples

A 30 kN dynamic rating under a 5 kN equivalent load at 1500 rpm:

```
C/P = 6, L10 = 6³ = 216 million revolutions = 2400 hours
```

For a 20 000-hour target the required rating is:

```
C = 5000 × (20000 × 60 × 1500 / 10⁶)^(1/3) ≈ 60.8 kN
```

Doubling the load to 10 kN cuts life by 2³ = 8×, to 300 hours. That cubic
sensitivity is why an underestimated load is the most common cause of early
bearing failure.

# 9. Safety and reliability considerations

- A bearing seizure can destroy a shaft or a gearbox; specify a life with margin.
- Static rating matters for shock, even when the fatigue life looks fine.
- Fits and lubrication decide real life more than the catalogue number.
- Verify with a run-in and a temperature check before production.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a duty, the learner computes `P`, selects a bearing and states the life.
- The shaft and fit are checked independently.

# 11. Sources and attribution

- Shigley, *Mechanical Engineering Design* — bearings, shafts, fits.
- Norton, *Machine Design: An Integrated Approach* — selection practice.
- ISO 281 — rolling bearing dynamic load ratings and rating life.
- `mech.materials-mechanics` — stress and fatigue behind the checks.

# 12. Competency requirements for progression

- **L1:** select a standard element for a load.
- **L2:** life calculation, shaft check, fits and tolerances.
- **L3:** fatigue, wear, vibration and stack-ups.
- **L4:** new elements or methods with measured gains.
