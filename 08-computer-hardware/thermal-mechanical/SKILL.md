---
name: thermal-mechanical
description: Keep electronics inside their temperature and mechanical limits - junction temperature from a thermal-resistance network, required heat-sink performance, interface materials, airflow and thermal cycling, with a runnable calculator. Use when a part runs hot, when a heat sink is chosen by size, or when a board cracks after thermal cycling.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Every electronic part has a junction limit and a thermal path to ambient. This
skill computes the junction temperature from the path resistances and sizes the
heat sink from the budget, before the enclosure is built.

Taxonomy subdomain: `hw.thermal-mechanical` (prerequisites `mech.thermodynamics`,
`mech.fluid-mechanics`).

# 2. Prerequisite knowledge

- Conduction, convection and radiation
- Thermal resistance and networks
- Airflow and pressure drop
- Thermal expansion and fatigue

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute junction temperature for a given path |
| 2 Intermediate | Size a heat sink; choose a TIM; plan airflow |
| 3 Advanced | CFD, transient thermal, mechanical reliability |
| 4 Expert | Thermal/mechanical designs with measured reliability |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/thermal.py    junction temperature, required heat-sink resistance
tests/test_thermal.py
```

Steady-state, one-dimensional network. Real boards have spreading resistance,
radiation and airflow distribution; the tool gives the budget and the dominant
term.

# 5. Engineering methodology

1. **Find the junction limit** from the datasheet at the real power.
2. **Draw the resistance path**: junction→case→interface→sink→ambient.
3. **Compute Tj** at worst-case ambient and power.
4. **Size the sink** from the remaining budget.
5. **Check the mechanical side**: mounting force, CTE mismatch, cycling.

# 6. Practical implementation procedures

1. Compute the junction temperature:

   ```sh
   python3 tools/thermal.py junction --power 50 --ambient 30 --r-jc 0.5 \
     --r-cs 0.2 --r-sa 1.0
   # Tj 115.0 C  (rise 85.0 K, R total 1.70 K/W)
   ```

2. If Tj exceeds the limit, compute the sink budget:

   ```sh
   python3 tools/thermal.py required --power 50 --ambient 30 --tj-max 100 \
     --r-jc 0.5 --r-cs 0.2
   # max heat-sink R 0.70 K/W
   ```

3. If the budget is negative, the package alone cannot meet the target: change the
   cooling path, not just the sink.
4. Choose a TIM and mounting force that achieve the assumed `Rcs`.
5. Verify with a thermocouple or thermal camera at worst-case ambient.
6. Check thermal cycling: CTE mismatch and solder fatigue.

**Acceptance:** path drawn, Tj computed at worst case, sink sized, mechanical
cycling considered, measured.

**Stop condition:** the required sink resistance is below what fits or what
airflow can support — stop and change the power or the architecture.
**Rollback:** keep the previous thermal design until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Hot part in a closed box | ambient assumption | measure inside the enclosure |
| Sink too small | `Rsa` from a datasheet at unreal airflow | use the actual airflow |
| Tj just under limit | no margin for fouling/age | design margin |
| Interface dries out | poor TIM or force | specify and test |
| Solder cracks after cycling | CTE mismatch | compliant mounting, underfill |
| Fan noise vs cooling | airflow trade | ducting, larger slower fan |
| Different unit, different temp | mounting or paste variation | process control |

# 8. Real-world examples

50 W through 0.5 K/W junction-to-case, 0.2 case-to-sink and 1.0 sink-to-ambient at
30 °C gives `Tj = 30 + 50×1.7 = 115 °C`. Many parts are rated to 105 °C; the design
is over the limit before any margin.

To hold 100 °C, the sink must be at most 0.7 K/W:

```
(100 − 30)/50 − 0.5 − 0.2 = 0.7
```

If the enclosure airflow cannot support that, the answer is lower power or a
different package, not a larger sink in the same air.

# 9. Safety and reliability considerations

- Surface temperatures are a burn hazard; test them, do not estimate.
- Thermal runaway is possible in some devices; protection must be independent.
- Thermal cycling drives solder and TIM fatigue; qualify the life.
- Fire enclosure requirements apply to fault conditions, not just normal ones.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given power and ambient, the learner computes Tj and the sink budget.
- A measurement at worst-case ambient confirms the model.

# 11. Sources and attribution

- Incropera & DeWitt, *Fundamentals of Heat and Mass Transfer* — convection.
- Lee, *Thermal Design of Electronic Equipment* — resistance networks.
- `mech.thermodynamics` — energy balance.
- `mech.fluid-mechanics` — airflow and pressure drop.

# 12. Competency requirements for progression

- **L1:** Tj from a resistance path.
- **L2:** sink sizing, TIM, airflow, cycling.
- **L3:** CFD and transient reliability.
- **L4:** designs with measured reliability.
