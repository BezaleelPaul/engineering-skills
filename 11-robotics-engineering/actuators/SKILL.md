---
name: actuators
description: Select a motor, gearbox and drive for a real load - joint torque, gear ratio and efficiency, reflected inertia, RMS versus peak torque, and thermal sizing, with a runnable drive calculator. Use when a motor overheats, a joint is back-drivable when it should not be, or a gearbox is being chosen by torque alone.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An actuator is selected against a duty cycle, not a single torque number. This
skill separates peak from RMS torque, accounts for gearing and reflected inertia,
and states the thermal limit.

Taxonomy subdomain: `rob.actuators` (prerequisites `ee.electric-machines`,
`mech.machine-design`).

# 2. Prerequisite knowledge

- Motor torque-speed and torque-current curves
- Gear ratio, efficiency and backlash
- Inertia and acceleration torque
- Thermal limits and duty cycles

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a motor curve; select a motor and gearbox for a load |
| 2 Intermediate | Size on RMS torque, check reflected inertia and thermal rise |
| 3 Advanced | Back-drivability, compliance, friction and efficiency optimisation |
| 4 Expert | Actuator designs with measured torque-density or efficiency gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/drive.py    joint/motor torque, reflected inertia, RMS torque, power
tests/test_drive.py
```

Quasi-static arithmetic. It does not model inductance, field weakening or thermal
time constants; those need the motor datasheet and a test.

# 5. Engineering methodology

1. **Write the duty cycle**: torque and duration for each segment, including
   acceleration, dwell and return.
2. **Compute joint torque**, then reflect it through the gearbox and efficiency.
3. **Reflect inertia** by `1/N²`; the motor sees the load divided by the square of
   the ratio.
4. **Size on RMS torque** for heating and **peak torque** for saturation.
5. **Check speed**, including the motor's base speed and the gearbox limit.
6. **Check back-drivability** against the safety and control requirement.

# 6. Practical implementation procedures

1. Compute the joint torque from force and radius:

   ```sh
   python3 tools/drive.py torque --force 200 --radius 0.05 --gear 10 --efficiency 0.9
   # joint torque 10.000 N·m
   # motor torque 1.111 N·m
   ```

2. Reflect the load inertia:

   ```sh
   python3 tools/drive.py reflect --inertia 0.02 --gear 10
   # reflected inertia 0.000200 kg·m²
   ```

3. Compute RMS torque over the cycle:

   ```sh
   python3 tools/drive.py rms --torque 4,2,1 --time 1,3,2
   # RMS torque 2.236 N·m  peak 4.000 N·m  cycle 6.00 s
   ```

4. Select a motor whose continuous torque exceeds the RMS and whose peak
   exceeds the peak, at the required speed.
5. Compute mechanical power and compare with the motor's rated power.
6. Verify thermal rise on a test, not only on paper.

**Acceptance:** duty cycle documented, RMS and peak within the motor ratings,
speed within limits, thermal rise measured.

**Stop condition:** RMS torque exceeds the continuous rating at the required
duty — stop and change the ratio or the motor; a larger drive current is not a
thermal fix. **Rollback:** keep the previous actuator until the new one is tested.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Motor overheats | sized on peak, not RMS | compute RMS over the cycle |
| Joint back-drives | low ratio, high efficiency | higher ratio or a brake |
| Poor acceleration | load inertia not reflected | include `J/N²` in the motor inertia |
| Gearbox fails early | rated on average, not peak | check peak and shock |
| Oscillation | backlash or compliance | stiffer transmission, lower gain |
| Motor saturates at speed | base speed exceeded | check the torque-speed curve |
| Efficiency ignored | motor torque understated | include gearbox efficiency |

# 8. Real-world examples

A 200 N load at a 50 mm radius, geared 10:1 at 90% efficiency:

```
joint torque 10 N·m → motor torque 10 / (10 × 0.9) = 1.11 N·m
```

A 0.02 kg·m² load reflects to 0.0002 kg·m² at the motor — small enough that the
motor's own rotor inertia may dominate. That changes the tuning, and it is why a
high ratio makes a joint feel stiff and a low ratio makes it back-drivable.

A duty of 4 N·m for 1 s, 2 N·m for 3 s and 1 N·m for 2 s has an RMS of 2.24 N·m
but a peak of 4 N·m. A motor rated 3 N·m continuous and 6 N·m peak fits; one rated
2 N·m continuous does not, even though it survives every individual segment.

# 9. Safety and reliability considerations

- A brake is a safety function, not a convenience; check it holds the static load.
- Thermal protection must be independent of the control loop.
- Back-drivable joints can fall under gravity; design the failure mode.
- Gearbox backlash affects precision and stability; specify it.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a duty cycle, the learner computes joint/motor torque, RMS and peak, and
  selects a motor.
- A thermal test confirms the continuous rating at the real duty.

# 11. Sources and attribution

- Hughes & Drury, *Electric Motors and Drives* — torque, speed and thermal limits.
- Siciliano et al., *Robotics* — joint actuation and transmissions.
- `ee.electric-machines` — the motor model.
- `mech.machine-design` — bearings, shafts and gearbox elements.

# 12. Competency requirements for progression

- **L1:** read a curve and select for a load.
- **L2:** RMS/peak sizing, reflected inertia, thermal check.
- **L3:** compliance, back-drivability and efficiency.
- **L4:** measured actuator improvements.
