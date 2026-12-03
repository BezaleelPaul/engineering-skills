---
name: reaction-engineering
description: Size a reactor from kinetics - first-order design equations for CSTR and PFR, conversion and Damkohler number, residence time and selectivity, with a runnable calculator. Use when choosing between a CSTR and a PFR, when a reactor is oversized, or when conversion and throughput are being confused.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Reactor size is a kinetics question. This skill computes the volume a conversion
requires in a CSTR and a PFR, and shows why the same duty needs different volumes.

Taxonomy subdomain: `chem.reaction-engineering` (prerequisites
`chem.mass-energy-balances`, `chem.thermodynamics`).

# 2. Prerequisite knowledge

- Rate laws and rate constants
- Mole balances on a control volume
- Residence time
- Arrhenius temperature dependence

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write a rate law and a mole balance |
| 2 Intermediate | Size CSTR/PFR, compute conversion, choose a reactor type |
| 3 Advanced | Selectivity, non-isothermal, catalytic and multiphase reactors |
| 4 Expert | New reactor designs or kinetics with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/reactor.py    CSTR/PFR first-order volume and conversion
tests/test_reactor.py
```

Isothermal, constant-density, first-order. Real reactors add heat effects, multiple
reactions and mass-transfer limits; the tool gives the design equation and the
comparison.

# 5. Engineering methodology

1. **Write the rate law** from data, not from a guess.
2. **Choose the reactor type** from kinetics and selectivity needs.
3. **Compute the volume** for the target conversion.
4. **Check the Damkohler number**: it is the dimensionless reactor size.
5. **Check heat removal** and mixing before detailing.

# 6. Practical implementation procedures

1. Size both reactor types:

   ```sh
   python3 tools/reactor.py volume --flow 1 --k 0.5 --conversion 0.9
   # CSTR 18.000  PFR 4.605  (CSTR/PFR 3.91)
   ```

2. Convert a Damkohler number to conversion:

   ```sh
   python3 tools/reactor.py conversion --damkohler 2 --type pfr
   # conversion 0.8647  (pfr)
   ```

3. For positive-order kinetics, the PFR needs less volume for the same conversion.
4. For autocatalytic or selectivity reasons, the CSTR may still be the right choice.
5. Check the heat release and the cooling area.
6. Record kinetics, reactor type and assumptions.

**Acceptance:** rate law sourced, reactor chosen, volume and conversion computed,
heat checked.

**Stop condition:** the required conversion needs a volume that cannot remove the
heat — stop and change the reactor or the conditions. **Rollback:** keep the previous
design until the kinetics are confirmed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Reactor oversized | CSTR used for positive-order kinetics | consider PFR |
| Conversion lower than predicted | bypass or poor mixing | check residence time distribution |
| Runaway | heat removal insufficient | cooling area, feed temperature |
| Selectivity poor | wrong reactor for the network | CSTR/PFR choice by selectivity |
| Rate constant from one temperature | Arrhenius ignored | measure at operating T |
| Mass transfer limits | catalytic/biphasic | include external/internal resistance |

# 8. Real-world examples

First-order, `k = 0.5`, flow 1, 90% conversion: the CSTR needs 18 units of volume,
the PFR 4.6. The ratio 3.9 is the price of perfect mixing at high conversion, and
it grows as conversion approaches 1.

At 99%, CSTR is 198 and PFR 9.2 — a factor of 21. That is why high-conversion
processes rarely use a single CSTR.

# 9. Safety and reliability considerations

- Exothermic reactors need cooling independent of the control loop.
- Mixing failure can create a dead zone and a runaway.
- Catalyst deactivation changes conversion over time.
- Relief must cover the worst credible scenario.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given kinetics, the learner sizes both reactors and justifies the choice.
- A pilot run confirms the conversion at the design residence time.

# 11. Sources and attribution

- Fogler, *Elements of Chemical Reaction Engineering* — design equations.
- Levenspiel, *Chemical Reaction Engineering* — reactor comparison.
- `chem.mass-energy-balances` — the mole balance.
- `chem.scale-up` — from pilot to plant.

# 12. Competency requirements for progression

- **L1:** rate law and mole balance.
- **L2:** CSTR/PFR sizing and selection.
- **L3:** selectivity and non-isothermal reactors.
- **L4:** new designs with measured performance.
