---
name: mass-energy-balances
description: Close a process balance before designing equipment - control volumes, steady-state mass and energy balances, mixing, splitting and recycle conversion, with a runnable calculator. Use when a flowsheet does not add up, when recycle changes the overall conversion, or when a degree-of-freedom count is needed.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Every chemical design starts with a balance that closes. This skill computes the
material balance around mixing, splitting and recycle, and states the constraint
that makes a recycle loop physically possible.

Taxonomy subdomain: `chem.mass-energy-balances` (prerequisite `mech.thermodynamics`).

# 2. Prerequisite knowledge

- Control volumes and steady state
- Mass fractions and flow rates
- Stoichiometry
- Sensible and latent heat

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Close a simple mass balance on a unit |
| 2 Intermediate | Balances with recycle, purge and energy; DOF analysis |
| 3 Advanced | Full flowsheet balances with reactions and multiple units |
| 4 Expert | Novel process balances with measured plant data |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/balances.py    mixing, splitting, recycle conversion
tests/test_balances.py
```

Steady-state, single-component balances. Multicomponent and reacting systems need
the full set of component balances and stoichiometry; the tool builds the intuition
and checks the arithmetic.

# 5. Engineering methodology

1. **Choose the basis** (1 kg, 1 kmol, 1 hour) and write it down.
2. **Draw the control volume** and label every stream.
3. **Write component balances**, not just total mass.
4. **Count degrees of freedom** before solving.
5. **Check recycle feasibility**: the recycle fraction cannot exceed the unreacted
   fraction.
6. **Close the energy balance** with enthalpies, not just temperatures.

# 6. Practical implementation procedures

1. Mix streams:

   ```sh
   python3 tools/balances.py mix --streams "100:0.2,50:0.5"
   # total 150.0  fraction 0.3000
   ```

2. Split a stream:

   ```sh
   python3 tools/balances.py split --feed 100 --fraction 0.3 --component 0.2
   # first 30.0  second 70.0
   ```

3. Recycle:

   ```sh
   python3 tools/balances.py recycle --per-pass 0.6 --recycle 0.3
   # overall conversion 0.8571  (reactor feed ×1.43)
   ```

4. Check the constraint: with 60% per-pass conversion, recycling more than 40% of
   the reactor feed is impossible.
5. Add a purge for inerts; without it they accumulate.
6. Verify the balance on the total and on each component.

**Acceptance:** basis stated, control volume drawn, all balances close, DOF counted.

**Stop condition:** the balance will not close with the assumed streams — stop; the
flowsheet or the data is wrong, not the arithmetic. **Rollback:** keep the previous
flowsheet and its balance.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Balance misses by a few percent | basis or units | state and convert |
| Recycle increases conversion without limit | infeasible recycle fraction | check X + r ≤ 1 |
| Inerts accumulate | no purge | add a purge stream |
| Energy balance off | latent heat ignored | include phase change |
| Negative flow | wrong recycle direction | re-check the loop |
| DOF negative | over-specified | remove a specification |

# 8. Real-world examples

A reactor at 60% per-pass conversion with 30% of the reactor feed recycled gives
`0.6/(1−0.3) = 0.857` overall conversion, at the cost of a reactor 1.43× the fresh
feed. Push the recycle to 40% and overall conversion is 1.0 — the mathematical
limit, where the constraint `X + r ≤ 1` binds.

That is why recycle is a design variable: it buys conversion with reactor size and
energy, and the constraint says where the trade ends.

# 9. Safety and reliability considerations

- Inerts and impurities concentrate in recycle loops; a purge is a safety feature.
- Exothermic reactions in recycle can run away; the energy balance is a safety
  calculation.
- Relief systems must handle the worst credible scenario, not the normal case.
- Balances are only as good as the stream data; measure where it matters.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a flowsheet, the learner closes the balances and counts DOF.
- Plant data confirms the balance within measurement error.

# 11. Sources and attribution

- Felder & Rousseau, *Elementary Principles of Chemical Processes* — balances.
- Seader, Henley & Roper, *Separation Process Principles* — recycle in separations.
- `mech.thermodynamics` — energy and phase change.

# 12. Competency requirements for progression

- **L1:** one-unit mass balance.
- **L2:** recycle, purge, energy, DOF.
- **L3:** full flowsheets.
- **L4:** process balances with measured data.
