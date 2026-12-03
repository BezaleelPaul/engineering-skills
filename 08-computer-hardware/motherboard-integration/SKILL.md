---
name: motherboard-integration
description: Integrate compute, memory and power on one board - power delivery and VRM phase load, rail budgets, decoupling and sequencing, stackup and routing, and connectors, with a runnable calculator. Use when a rail browns out under load, when a VRM runs hot, or when the board works on the bench and not in the chassis.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A motherboard is an integration problem: power, signal, thermal and mechanical
constraints on one substrate. This skill computes the power budget and the phase
load, and names the layout rules that keep the signals intact.

Taxonomy subdomain: `hw.motherboard-design` (prerequisites `el.pcb-design`,
`hw.memory-systems`, `ee.power-electronics`).

# 2. Prerequisite knowledge

- PCB stackup and impedance
- DC-DC conversion and VRM topology
- Decoupling and power integrity
- Connectors and mechanical constraints

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a rail budget and place decoupling |
| 2 Intermediate | Size a VRM, plan sequencing, route high-speed buses |
| 3 Advanced | PDN design, stackup optimisation, thermal-mechanical co-design |
| 4 Expert | Board architectures with measured yield and reliability |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/board.py    VRM phase load and rail power budget
tests/test_board.py
```

Power arithmetic. It does not model PDN impedance, transient response, crosstalk or
thermal spreading; those need simulation and measurement.

# 5. Engineering methodology

1. **Budget the rails** from the datasheets and the load profile.
2. **Size the VRM** with per-phase current and thermal margin.
3. **Plan sequencing** so no part is back-powered.
4. **Design the PDN** for the transient, not the average.
5. **Route high-speed buses** with continuous references before cosmetics.

# 6. Practical implementation procedures

1. VRM phase load:

   ```sh
   python3 tools/board.py vrm --volts 1.0 --load 120 --phases 6 \
     --per-phase 30 --efficiency 0.9
   # 20.0 A/phase  margin 10.0 A  OK
   ```

2. Rail budget:

   ```sh
   python3 tools/board.py rails --rails "3.3:2,5:3,12:10"
   # total 141.6 W over 3 rails
   ```

3. Add 30–50% margin for transient and thermal derating.
4. Place decoupling at the pins, with a short return path.
5. Sequence rails and verify no latch-up path.
6. Route differential pairs with continuous reference planes.
7. Verify on the bench: ripple, transient droop, temperature.

**Acceptance:** rail budget, phase margin, sequencing and PDN plan documented;
ripple and droop measured.

**Stop condition:** the transient droop exceeds the part's tolerance — stop and add
bulk capacitance or phases; a higher average rating does not fix a transient.
**Rollback:** keep the previous board revision until the new one passes bring-up.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Rail droops on load step | PDN impedance | bulk caps, more phases |
| VRM overheats | phase current too high | more phases, better copper |
| Board works open, fails enclosed | airflow and ambient | thermal design |
| Part latches at power-up | sequencing | sequence and monitor |
| High-speed link errors | reference discontinuity | continuous plane, via stitching |
| EMI fails | loop area | tighten return paths |
| Connector intermittent | mechanical stress | strain relief, keying |

# 8. Real-world examples

A 1.0 V rail at 120 A with six phases rated 30 A each runs at 20 A per phase — a
33% margin. At 180 A the same board runs 30 A per phase: zero margin, and the
hottest phase decides the lifetime.

Rails of 3.3 V/2 A, 5 V/3 A and 12 V/10 A total 141.6 W. The 12 V rail dominates,
which is why the ATX input and the VRM input capacitors are sized for it, not for
the average of the three.

# 9. Safety and reliability considerations

- High-current rails can weld connectors and start fires; fusing and spacing matter.
- Sequencing prevents latch-up and back-powering.
- Thermal derating is part of the rating; a 30 A phase is not 30 A at 85 °C ambient.
- Board flex cracks joints; mounting and stiffeners are electrical decisions too.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a load profile, the learner sizes the VRM and budgets the rails.
- Ripple, transient droop and phase temperature are measured.

# 11. Sources and attribution

- Bogatin, *Signal and Power Integrity: Simplified* — PDN and stackup.
- `el.pcb-design` — layout and impedance.
- `ee.power-electronics` — converter design.
- `hw.thermal-mechanical` — the thermal path.

# 12. Competency requirements for progression

- **L1:** rail budget and decoupling.
- **L2:** VRM sizing, sequencing, high-speed routing.
- **L3:** PDN and stackup optimisation.
- **L4:** board architectures with measured yield.
