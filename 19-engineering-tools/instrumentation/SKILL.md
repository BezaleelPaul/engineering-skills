---
name: instrumentation
description: Choose and read a measurement instrument correctly - resolution versus accuracy, percent-of-reading plus counts, range selection, loading and four-wire sensing, with an error-budget calculator. Use when selecting a meter or DAQ, checking whether a reading can resolve a tolerance, or deciding why two instruments disagree.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An instrument is specified by a formula, not a single number. This skill turns
`±(0.05% + 3 counts)` into an error in volts, compares it with the tolerance, and
shows when the right answer is "this meter cannot decide that".

Taxonomy subdomain: `tool.measurement` (prerequisite `ee.measurement`).

# 2. Prerequisite knowledge

- Resolution, counts, least significant digit
- Accuracy specifications and temperature coefficient
- Input impedance, burden voltage, four-wire sensing
- Calibration and traceability (`ee.measurement`)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a datasheet and record a measurement with resolution |
| 2 Intermediate | Compute the error budget, select range, judge against a tolerance |
| 3 Advanced | Design a DAQ chain, handle noise, shielding and calibration |
| 4 Expert | Develop measurement systems or methods adopted as reference |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/instrument_spec.py    %reading + counts + quantisation -> total error, verdict
tests/test_instrument_spec.py
```

The tool takes the resolution in units at the selected range. Temperature
coefficient and calibration terms must be added by the user when significant.

# 5. Engineering methodology

1. **Resolution is not accuracy.** A 6½-digit display can be far less accurate
   than it looks.
2. **Compute the budget at the reading and range you will use** — the counts term
   scales with range.
3. **Choose the range just above the reading**; a higher range costs accuracy.
4. **Account for loading**: meter impedance divides the circuit, current shunts
   drop burden voltage.
5. **Compare expanded uncertainty with the tolerance** before declaring pass/fail.

# 6. Practical implementation procedures

1. Note reading, selected range, accuracy spec and counts.
2. Compute the total error:

   ```sh
   python3 tools/instrument_spec.py error --reading 4.98 --range 10 \
       --accuracy 0.05 --counts 3 --resolution 0.01 --tolerance 1
   # total error 0.0302413 (0.6073% of reading)
   # tolerance 1% -> PASS
   ```

3. If the result is close to the tolerance, include temperature and calibration.
4. For low resistances, use four-wire sensing; for high-impedance nodes, check
   meter loading.
5. Record instrument, range, resolution and date of calibration.

**Acceptance:** error budget computed at the real range, tolerance verdict stated
with the expanded uncertainty, instrument and range recorded.

**Stop condition:** the tolerance is below the computed error — stop; a different
instrument or method is required. **Rollback:** none; keep the calculation with
the measurement record.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "6½ digits = precise" | resolution confused with accuracy | read the accuracy spec |
| Error grows with range | counts term uses range LSB | select the lowest usable range |
| Two meters disagree beyond spec | loading or calibration | check impedance and cal dates |
| Resistance reads high | lead resistance in 2-wire | use 4-wire |
| Current measurement drops voltage | burden voltage | account for it in the circuit |
| Temperature drift | no tempco term | add %/°C × ΔT |

# 8. Real-world examples

A 10 V range, 0.01 V resolution, 0.05% + 3 counts, reading 4.98 V:

```
accuracy term      0.00249
counts term        0.03
quantisation term  0.00288675
total error        0.0302413 (0.6073% of reading)
tolerance 1% -> PASS
```

The counts term dominates. Selecting a 5 V range (if available) with 0.001 V
resolution would cut it by 10× — the range choice matters more than the display.

# 9. Safety and reliability considerations

- Respect voltage/current category ratings; a CAT III meter is not optional.
- Never measure resistance or continuity on a live circuit.
- Account for burden voltage when measuring supply current.
- A calibrated instrument is still subject to loading and thermal EMF.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a datasheet and a tolerance, the learner computes the budget and chooses
  a range, or states that the instrument is insufficient.
- A reviewer can reproduce the error from the spec and range.

# 11. Sources and attribution

- Fluke and Keysight digital multimeter application notes — accuracy
  specifications and range behaviour.
- Horowitz & Hill, *The Art of Electronics* — loading and measurement practice.
- JCGM 100:2008 (GUM) — uncertainty basis.

# 12. Competency requirements for progression

- **L1:** read a spec and record resolution.
- **L2:** compute an error budget and judge a tolerance.
- **L3:** design a DAQ chain with noise and calibration.
- **L4:** reference measurement systems.
