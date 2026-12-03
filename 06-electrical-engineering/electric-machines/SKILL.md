---
name: electric-machines
description: Size and check motors and drives - torque, speed, mechanical power, efficiency and gearbox trade-offs, with a runnable calculator. Use when choosing a motor for a load, checking whether a drive can deliver the torque, or explaining why a motor overheats at low speed.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A motor is selected by torque and speed at the operating point, not by a power
number on a label. This skill closes the power balance and sizes the drive.

Taxonomy subdomain: `ee.electric-machines` (prerequisites `ee.magnetics`,
`ee.power-electronics`).

# 2. Prerequisite knowledge

- Torque, speed, mechanical power (`P = Tω`)
- DC, induction and BLDC motor characteristics
- Gearboxes and efficiency
- Thermal limits and duty cycle

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute power from torque and speed; read a motor datasheet |
| 2 Intermediate | Size a motor and drive for a load; check efficiency and thermal margin |
| 3 Advanced | Field-oriented control, loss modelling and dynamic response |
| 4 Expert | New machine designs or control strategies with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/motor.py    power balance, torque, drive sizing
tests/test_motor.py
```

Steady-state, ideal gearbox model. Acceleration torque, inertia and field
weakening are separate checks.

# 5. Engineering methodology

1. **Define the load**: torque vs speed profile, duty cycle, environment.
2. **Add margin**: startup, friction, acceleration and voltage sag.
3. **Choose the transmission** before the motor; gear ratio trades speed for
   torque and adds losses.
4. **Close the power balance**; efficiency is a result, not an assumption.
5. **Check thermal** at the worst duty point, not the nominal one.

# 6. Practical implementation procedures

1. Compute the load power and torque:

   ```sh
   python3 tools/motor.py torque --power 440 --speed 3000
   # torque  1.4006 N m
   ```

2. Size through a gearbox:

   ```sh
   python3 tools/motor.py sizing --load-torque 2 --load-speed 300 --gear 10 --efficiency 0.8
   # motor speed 3000 rpm, motor torque 0.25 N m, motor power 78.54 W
   ```

3. Check the power balance at the operating point:

   ```sh
   python3 tools/motor.py dc --voltage 48 --current 10 --speed 3000 --torque 1.4
   # input 480 W, output 439.82 W, efficiency 91.63%
   ```

4. Compare with the motor's torque-speed curve at the available voltage.
5. Check winding temperature at the duty cycle; derate if needed.
6. Verify with a torque meter or a dynamometer if available.

**Acceptance:** torque and speed within the motor curve, efficiency plausible,
thermal margin stated, gearbox losses included.

**Stop condition:** required torque exceeds the motor curve or the thermal limit —
stop and change the transmission or motor. **Rollback:** keep the previous drive
until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Motor stalls at startup | only running torque considered | include acceleration torque |
| Overheats at low speed | poor cooling, high current | external fan or derating |
| Torque too low after gearbox | efficiency ignored | divide by gearbox efficiency |
| Wrong speed | rpm vs rad/s | convert before multiplying |
| Drive trips on current limit | torque at voltage limit | check the curve at actual voltage |
| Efficiency > 100% | measurement error | check torque and input power |

# 8. Real-world examples

A 48 V, 10 A motor at 3000 rpm delivering 1.4 N·m:

```
input 480 W, output 439.8 W, efficiency 91.6%, losses 40.2 W
```

The losses are heat in the windings and core. Halve the speed at the same torque
and the output power halves while the losses stay similar — efficiency collapses,
and the thermal margin with it. That is why low-speed, high-torque operation needs
a gearbox rather than a bigger controller.

# 9. Safety and reliability considerations

- A stalled motor draws locked-rotor current; the drive must limit it.
- Gearboxes have torque limits and backlash; check both.
- Thermal time constants mean a short overload may be fine while a sustained one
  destroys the winding.
- High-voltage drives require the electrical-safety procedure.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a load profile, the learner selects a transmission and motor and closes
  the power balance.
- A bench measurement of torque and input power matches the model within a few
  percent.

# 11. Sources and attribution

- Fitzgerald, Kingsley & Umans, *Electric Machinery* — machine fundamentals.
- Hughes & Drury, *Electric Motors and Drives* — practical drive selection.
- `ee.power-electronics` — the drive stage.
- `ee.magnetics` — torque production and losses.

# 12. Competency requirements for progression

- **L1:** power, torque, speed relations.
- **L2:** drive sizing with efficiency and thermal checks.
- **L3:** field-oriented control and loss modelling.
- **L4:** new machines or control with measured gains.
