---
name: circuit-analysis
description: Analyse and design resistor networks, dividers, RC/RL transients and bias points to specification, including worst-case tolerance and power dissipation, before building anything. Use when sizing a divider, checking an input's load, choosing a pull-up, computing an RC time constant, or reviewing a schematic for obvious electrical errors.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Predict a circuit's behaviour from Kirchhoff's laws before powering it, and state
the result with tolerances. Taxonomy subdomain: `ee.circuit-fundamentals`.

Objectives: every design number has a calculation and a worst-case bound; no
component is chosen without checking power and loading.

# 2. Prerequisite knowledge

- Ohm's law, Kirchhoff's voltage and current laws
- Series/parallel equivalents and voltage division
- Capacitor and inductor transient behaviour
- `xd.applied-physics` (electric fields, charge, energy)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute DC operating points for resistive circuits |
| 2 Intermediate | Design dividers, bias networks and RC timing to spec with tolerances |
| 3 Advanced | Analyse AC, feedback, noise and stability of a complete circuit |
| 4 Expert | Create analysis/design methods or establish topology limits with proof |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/divider.py     divider, solve, rc subcommands with tolerance analysis
tests/test_divider.py
```

A simulator (ngspice/KiCad) is recommended for cross-checking, never as a
substitute for the hand calculation.

# 5. Engineering methodology

1. **Draw the schematic and label every node.** Most analysis errors are
   topology errors.
2. **Reduce to the simplest equivalent** (Thevenin/Norton) before writing
   equations.
3. **Solve the nominal case by hand**, then check with the tool.
4. **Compute worst case** with component tolerance and the load.
5. **Check power** in every resistor; a correct voltage can still burn a part.
6. **Verify on a breadboard** with a meter before trusting the model.

# 6. Practical implementation procedures

1. Identify the input range, output range, and load impedance.
2. Choose a topology (divider, series resistor, RC).
3. Solve nominal values:

   ```sh
   python3 tools/divider.py divider --vin 12 --r1 10000 --r2 2200
   ```

4. Solve for a missing value when the output is fixed:

   ```sh
   python3 tools/divider.py solve --vin 12 --vout 3.3 --r1 10000
   ```

5. Compute the tolerance band and confirm it stays inside the receiver's limits:

   ```sh
   python3 tools/divider.py divider --vin 12 --r1 10000 --r2 2200 --tol 0.01
   ```

6. Check power: P = I²R for each resistor; derate to ≤ 50% of the rating.
7. For transients, compute τ and the voltage at the decision time:

   ```sh
   python3 tools/divider.py rc --v 5 --r 1000 --c 1e-6 --t 0.0005
   ```

8. Build, measure with a DMM/scope, and compare against the predicted band.

**Acceptance:** measured nominal within the predicted tolerance band, and no
resistor above 50% of its power rating.

**Stop condition:** the worst-case band crosses the receiver's absolute maximum
or minimum — stop and change the topology. **Rollback:** remove power, discharge
capacitors, and revert to the previous values before retesting.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Output lower than calculated | load in parallel with R2 | include load in the divider |
| ADC reading noisy | high source impedance into a sampling cap | lower R values or add a buffer |
| Divider drifts with temperature | poor tempco or self-heating | use lower power / better parts |
| RC slower than expected | tolerance + input leakage | worst-case τ, not nominal |
| Resistor hot | power ignored | recompute P, derate, upsize |
| 3.3 V rail sagging | divider used as a supply | dividers are references, not regulators |

# 8. Real-world examples

Dividing 12 V to monitor a 3.3 V ADC input, with 1% resistors:

```sh
python3 tools/divider.py divider --vin 12 --r1 10000 --r2 2200 --tol 0.01
# Vout 2.1639 V  (18.03% of Vin)
# Worst case +/-1.0%: 2.1287 .. 2.1996 V
```

The band stays under 3.3 V with margin, current is ~1 mA, and P(R1) ≈ 9.7 mW —
safe for an 0603 (100 mW) part at 10% of rating.

# 9. Safety and reliability considerations

- Mains and high-voltage circuits are out of scope for this skill; they require
  `ee.electrical-safety` and supervised work.
- Discharge capacitors before touching a board; an RC that looks dead can hold
  a lethal charge at higher voltages.
- Check resistor power and capacitor voltage rating, not just the value.
- Do not use a divider as a power supply; the output moves with the load.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a spec (Vin range, Vout, load, tolerance), the learner produces values,
  worst-case band, power per part, and a measurement that matches.
- A reviewer can reproduce every number from the schematic and the datasheet.

# 11. Sources and attribution

- Horowitz & Hill, *The Art of Electronics*, 3rd ed. — practical design rules.
- MIT OCW 6.002 *Circuits and Electronics* — analysis foundations.
- Taxonomy: `ee.circuit-fundamentals`, prerequisite `xd.applied-physics`.

# 12. Competency requirements for progression

- **L1:** solve DC resistive networks correctly.
- **L2:** design a divider/RC to spec with tolerance and power checks.
- **L3:** analyse AC behaviour, feedback and stability of a full stage.
- **L4:** contribute a design method or prove a topology's limits.
