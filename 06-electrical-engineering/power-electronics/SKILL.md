---
name: power-electronics
description: Design and check switching converters - buck/boost duty cycle, efficiency and loss breakdown, conduction versus switching loss, and thermal/EMC consequences, with a runnable calculator. Use when sizing a supply, explaining why a converter runs hot, or comparing a converter design against a target efficiency.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A converter is an energy converter with unavoidable losses. This skill computes
the operating point and where the losses go, before the thermal problem appears
on the bench.

Taxonomy subdomain: `ee.power-electronics` (prerequisites `ee.analog-electronics`,
`ee.magnetics`).

# 2. Prerequisite knowledge

- Inductor and capacitor behaviour
- Switching devices (MOSFET, diode)
- Duty cycle and volt-second balance
- Thermal resistance and efficiency

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute ideal duty for buck/boost |
| 2 Intermediate | Include efficiency and loss terms; check thermal and layout |
| 3 Advanced | Optimise for EMC, transient response and fault tolerance |
| 4 Expert | New topologies or control with measured efficiency gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/converter.py    buck/boost operating point, switching-loss estimate
tests/test_converter.py
```

First-order losses. Gate charge, diode reverse recovery, inductor core loss and
layout parasitics need datasheets and measurement.

# 5. Engineering methodology

1. **Compute the ideal operating point** (duty, currents).
2. **Apply efficiency**, then find the loss budget: conduction, switching,
   magnetics, control.
3. **Check the dominant loss**; optimising the wrong term wastes effort.
4. **Check thermal** at worst-case ambient.
5. **Design the layout** for loop area and grounding; it is part of the design.

# 6. Practical implementation procedures

1. Compute duty and currents:

   ```sh
   python3 tools/converter.py buck --vin 24 --vout 12 --iout 2 --eff 0.9
   # duty 0.5000, pin 26.667 W, losses 2.667 W, iin 1.111 A
   ```

2. Estimate switching losses:

   ```sh
   python3 tools/converter.py loss --vin 24 --iout 2 --duty 0.5 \
       --f 100e3 --tr 20e-9 --tf 20e-9 --rds 0.05
   # conduction 0.100 W, switching 0.096 W, total 0.196 W
   ```

3. Compare the loss estimate with the efficiency assumption; reconcile.
4. Check junction temperature with the package thermal resistance.
5. Add the remaining losses (inductor, gate drive, control) and re-check.
6. Measure efficiency at 25%, 50% and 100% load.

**Acceptance:** operating point and loss budget closed within a few percent,
junction temperature below the limit, efficiency measured at three loads.

**Stop condition:** the loss budget cannot close (calculated losses exceed the
measured input power) — stop; a term is missing or the measurement is wrong.
**Rollback:** keep the previous design until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Converter hot at light load | switching loss dominates | lower frequency or better devices |
| Efficiency drops at full load | conduction loss (Rds_on, DCR) | lower-resistance parts |
| Duty measured above ideal | losses or drop across devices | include drops in the model |
| Works on bench, fails EMC | loop area/layout | minimise hot loop, add snubber |
| Output droops on load step | insufficient inductance/control | check transient, not just DC |
| Efficiency "110%" | measurement error | check probe and input power |

# 8. Real-world examples

24 V → 12 V, 2 A, 90% target:

```
duty 0.5, pout 24 W, pin 26.67 W, losses 2.67 W, iin 1.11 A
```

Switching and conduction estimates (0.196 W) account for only ~7% of the loss
budget — the rest is inductor DCR, gate drive and controller. Optimising only the
MOSFET would move efficiency by a fraction of a point; the inductor and layout
matter more.

# 9. Safety and reliability considerations

- Inductor saturation and switch failure can be destructive in microseconds;
  include current limit.
- High dv/dt and di/dt are EMC sources; layout is a safety/reliability issue.
- Thermal design must use worst-case ambient and enclosure, not bench air.
- Mains-referenced converters require isolation and creepage; use the safety
  skill and standards.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a specification, the learner computes duty, efficiency, loss budget and
  junction temperature.
- A bench measurement at three loads confirms the model within a few percent.

# 11. Sources and attribution

- Erickson & Maksimovic, *Fundamentals of Power Electronics* — converter
  operation and loss modelling.
- TI/ADI power design application notes — loss and thermal practice.
- `ee.magnetics` — the inductor half of the loss budget.

# 12. Competency requirements for progression

- **L1:** ideal duty and currents.
- **L2:** efficiency, loss budget, thermal check.
- **L3:** EMC, transient and fault-tolerant design.
- **L4:** new topologies with measured gains.
