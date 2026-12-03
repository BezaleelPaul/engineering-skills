---
name: thermodynamics
description: Decide whether a reaction or process is favourable - Gibbs free energy, equilibrium constants and the temperature dependence of K, with a runnable calculator. Use when comparing process routes, checking a spontaneity claim, estimating a shift with temperature, or before sizing a reactor or separator.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Thermodynamics answers "can this happen, and how far?" before kinetics answers
"how fast?". This skill computes the first answer correctly and states the
assumptions behind it.

Taxonomy subdomain: `chem.thermodynamics` (prerequisite `xd.applied-physics`).

# 2. Prerequisite knowledge

- Enthalpy, entropy, Gibbs free energy
- Standard states and activities
- Equilibrium and the reaction quotient
- Ideal-gas and ideal-solution behaviour

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute ΔG from ΔH and ΔS; state spontaneity |
| 2 Intermediate | Compute K, apply van't Hoff, recognise non-ideality |
| 3 Advanced | Model non-ideal mixtures, high-pressure equilibria, phase behaviour |
| 4 Expert | New thermodynamic models or measurements |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/thermo.py    gibbs / keq / vantoff
tests/test_thermo.py
```

Standard-state thermodynamics with `R = 8.314462618 J/(mol K)`. Real mixtures need
activity coefficients; the tool does not invent them.

# 5. Engineering methodology

1. **Define the system and standard state** before computing.
2. **Compute ΔG at the actual temperature**, not only 298 K.
3. **Convert to K** when the question is "how far", not just "which way".
4. **Check temperature sensitivity** with van't Hoff.
5. **State non-ideality**: high pressure or concentrated solutions break the
   ideal assumption.

# 6. Practical implementation procedures

1. Gather ΔH° and ΔS° (or ΔG°) at the reference temperature.
2. Compute:

   ```sh
   python3 tools/thermo.py gibbs --h -100 --s 0.2 --t 298
   # delta G  -159.6 kJ/mol at 298 K
   # spontaneous
   ```

3. Convert to an equilibrium constant:

   ```sh
   python3 tools/thermo.py keq --dg -20 --t 298
   # K = ... (favours products)
   ```

4. Estimate the shift with temperature:

   ```sh
   python3 tools/thermo.py vantoff --k1 1e-3 --h 50 --t1 298 --t2 350
   ```

5. Compare with the process window; if the favourable direction reverses inside
   it, the design must account for that.

**Acceptance:** ΔG at the operating temperature, K where relevant, assumptions
(standard state, ideality) stated.

**Stop condition:** the result depends on activity coefficients you do not have —
stop and get data; do not assume ideality silently. **Rollback:** none; the
calculation records the assumption.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Favourable at 298 K, not at 600 K | ΔS term dominates | compute at operating T |
| K quoted without units/standard state | ambiguous | state standard state and activity basis |
| Sign error | ΔG = ΔH − TΔS, not plus | check the formula |
| Exothermic reaction "always favoured" | conflated kinetics | thermodynamics is not rate |
| Ideal-gas K used for a liquid | wrong standard state | use activities |
| Overflow | K astronomically large | report "essentially complete" |

# 8. Real-world examples

For ΔH = −100 kJ/mol, ΔS = 0.2 kJ/(mol·K) at 298 K:

```
ΔG = −100 − 298(0.2) = −159.6 kJ/mol   (spontaneous)
```

At 600 K the same terms give `ΔG = −100 − 120 = −220 kJ/mol`: more favourable.
For a reaction with positive ΔS, raising temperature helps; for a negative ΔS, it
eventually reverses the direction. That crossover is a design constraint, not a
detail.

# 9. Safety and reliability considerations

- A favourable ΔG says nothing about rate or runaway risk; kinetics and heat
  management are separate.
- Standard-state data at 298 K extrapolated far beyond its range is an estimate.
- Non-ideal behaviour at high pressure can change the answer by orders of
  magnitude in K.
- For hazardous reactions, require calorimetric data, not just ΔH°.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given ΔH and ΔS, the learner computes ΔG and K at the operating temperature and
  states the assumptions.
- A reviewer can reproduce the numbers from the inputs.

# 11. Sources and attribution

- Smith, Van Ness & Abbott, *Introduction to Chemical Engineering Thermodynamics*
  — standard states, equilibrium.
- NIST-JANAF Thermochemical Tables — reference data.
- `mat.phase-thermodynamics` — phase behaviour built on these quantities.

# 12. Competency requirements for progression

- **L1:** compute ΔG and spontaneity.
- **L2:** compute K and apply van't Hoff with stated assumptions.
- **L3:** non-ideal and high-pressure equilibria.
- **L4:** new models or measurements.
