---
name: thermal-systems
description: Size thermal systems from first principles - Carnot limits, heat-pump COP, sensible heat, heat-exchanger LMTD and the heat-transfer modes, with a runnable calculator. Use when checking whether a duty is even possible, sizing a heat exchanger, or explaining why a real cycle falls short of its ideal.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Thermodynamics sets the floor on what a thermal system can do; heat transfer sets
how large it must be. This skill computes both and keeps the ideal limit separate
from the real design.

Taxonomy subdomain: `mech.thermodynamics` (prerequisite `xd.applied-physics`).

# 2. Prerequisite knowledge

- Energy balances and the first law
- Entropy and the second law
- Conduction, convection and radiation
- Units: kelvin, joule, watt, specific heat

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Apply the first law; compute sensible heat and efficiency |
| 2 Intermediate | Carnot/COP limits, LMTD sizing, select a heat exchanger |
| 3 Advanced | Real cycles, pressure drop, transient and coupled heat transfer |
| 4 Expert | New cycles or thermal designs with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/thermal.py    Carnot efficiency/COP, sensible heat, LMTD
tests/test_thermal.py
```

Steady-state ideal relations. It does not model real-gas properties, pressure
drop, fouling or transient response; those need property tables and a test.

# 5. Engineering methodology

1. **Draw the system boundary** and write the energy balance.
2. **Compute the ideal limit** first: Carnot efficiency or COP.
3. **Size the exchanger** from duty, LMTD and an assumed `U`.
4. **Check the real cycle** against the ideal; the gap is where the losses live.
5. **Verify with measured temperatures and flow**, not nameplate ratings.

# 6. Practical implementation procedures

1. Compute the ideal limit:

   ```sh
   python3 tools/thermal.py carnot --th 800 --tc 300
   # efficiency 62.5%
   # COP heat 1.600  COP cool 0.600
   ```

2. Compute a sensible heat duty:

   ```sh
   python3 tools/thermal.py heat --mass 2 --cp 4180 --dt 20
   # Q 167200.0 J
   ```

3. Size the exchanger:

   ```sh
   python3 tools/thermal.py lmtd --thi 90 --tho 60 --tci 20 --tco 50 --flow counter
   # LMTD 40.00 K  (counter)
   ```

4. Choose `U` from the fluids and the surface; `A = Q / (U · LMTD)`.
5. Compare the real measured efficiency with Carnot; the shortfall is the
   irreversibility budget.
6. Record the boundary, the properties and the assumed `U`.

**Acceptance:** boundary stated, ideal limit computed, exchanger sized, measured
performance compared with the limit.

**Stop condition:** the duty is impossible at the available source/sink
temperatures — stop; no amount of hardware fixes a second-law limit.
**Rollback:** keep the previous design point until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Efficiency above Carnot | boundary or units wrong | recheck kelvin and sign |
| Exchanger too small | LMTD computed with wrong flow arrangement | match counter/parallel |
| Duty never reached | `U` assumed too high | use measured `U`, add fouling |
| COP claims unrealistic | ignoring source temperature | state both reservoirs |
| Mixed units | °C in a ratio | convert to kelvin |
| Transient ignored | steady-state sizing | add thermal mass or test |

# 8. Real-world examples

A heat engine between 800 K and 300 K has a Carnot efficiency of 62.5% and a heat
pump between 300 K and 270 K has a COP of 10. A real engine at 40% is not
"inefficient" in the abstract; it is 64% of its Carnot limit, and that fraction is
the number to improve.

A counterflow exchanger with hot 90→60 °C and cold 20→50 °C has equal terminal
differences of 40 K, so LMTD = 40 K. Switching to parallel flow gives
(70, 10) K and LMTD ≈ 30.8 K — the same hardware transfers less heat. The flow
arrangement is a design decision with a number attached.

# 9. Safety and reliability considerations

- Pressure systems need relief devices independent of the control loop.
- Surface temperatures are a burn hazard; test them, do not estimate.
- Fouling degrades performance silently; schedule cleaning from measured `U`.
- Refrigerants have environmental and safety classifications; check both.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a duty and temperatures, the learner computes the ideal limit and sizes an
  exchanger.
- Measured performance is compared with the Carnot limit and explained.

# 11. Sources and attribution

- Cengel & Boles, *Thermodynamics: An Engineering Approach* — cycles and limits.
- Incropera & DeWitt, *Fundamentals of Heat and Mass Transfer* — LMTD and `U`.
- `xd.applied-physics` — units and energy balance.

# 12. Competency requirements for progression

- **L1:** first law and sensible heat.
- **L2:** Carnot/COP, LMTD sizing, exchanger selection.
- **L3:** real cycles, pressure drop and transients.
- **L4:** new cycles with measured performance.
