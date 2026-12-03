---
name: device-physics
description: Model a transistor's operating point - MOSFET cutoff, linear and saturation regions, square-law current, transconductance and subthreshold swing, with a runnable calculator. Use when a bias point is wrong, when a device is in the wrong region, or when explaining why subthreshold leakage sets the voltage floor.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A MOSFET is a voltage-controlled current source with three regions and a leakage
floor. This skill computes the operating point and the transconductance, and names
the subthreshold limit that scaling runs into.

Taxonomy subdomain: `semi.device-physics` (prerequisites `xd.applied-physics`,
`mat.semiconductor-materials`).

# 2. Prerequisite knowledge

- Carriers, bands and doping
- Electric fields and potentials
- Capacitance and charge
- Basic circuit analysis

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify cutoff, linear and saturation; compute Id |
| 2 Intermediate | Square-law model, gm, subthreshold swing, body effect |
| 3 Advanced | Short-channel effects, leakage, reliability and variation |
| 4 Expert | New device concepts with measured characteristics |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/device.py    MOSFET square-law operating point, subthreshold swing
tests/test_device.py
```

Long-channel square law. Modern devices need short-channel models (BSIM) and
measured data; the tool gives the region, the trend and the leakage floor.

# 5. Engineering methodology

1. **Compute Vov = Vgs − Vth**; it sets the region.
2. **Check Vds against Vov**: linear below, saturation above.
3. **Compute Id and gm**; gm is what gain depends on.
4. **Check leakage**: subthreshold swing and temperature.
5. **Verify with a curve tracer or simulation**, not the model alone.

# 6. Practical implementation procedures

1. Operating point:

   ```sh
   python3 tools/device.py mos --vgs 2 --vth 0.5 --k 1e-3 --vds 1
   # Id 1.000e-03 A  linear  gm 1.000e-03 S
   ```

2. In saturation (`Vds > Vov`):

   ```sh
   python3 tools/device.py mos --vgs 2 --vth 0.5 --k 1e-3 --vds 2
   # Id 1.125e-03 A  saturation  gm 1.500e-03 S
   ```

3. Subthreshold swing:

   ```sh
   python3 tools/device.py subthreshold --n 1.3
   # subthreshold swing 76.9 mV/decade
   ```

4. Use gm for gain and Id for power; both come from the same bias point.
5. Check temperature: Vth falls and leakage rises.
6. Record the model, parameters and measurement.

**Acceptance:** region and currents computed, leakage and temperature considered,
measured curve agrees.

**Stop condition:** the design relies on a region the device cannot hold over
temperature and process — stop and change the bias. **Rollback:** keep the previous
bias point until measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Device in linear when saturation intended | Vds too small | raise Vds or lower Vov |
| Gain lower than predicted | gm lower, channel modulation | measure gm |
| Leakage too high | subthreshold swing, temperature | lower Vdd, higher Vth |
| Model and silicon disagree | short-channel effects | use a compact model |
| Vth shift with source bias | body effect | account for Vsb |
| Hot-carrier degradation | high field over time | reduce Vds, check lifetime |

# 8. Real-world examples

`Vgs=2 V`, `Vth=0.5 V`, `k=1 mA/V²`, `Vds=1 V`: `Vov=1.5 V`, so `Vds < Vov` and the
device is linear, with `Id = 1 mA`. Raise Vds to 2 V and it saturates at
`0.5 × 1m × 1.5² = 1.125 mA`, with `gm = 1.5 mS`.

An ideality factor of 1.3 gives a subthreshold swing of about 77 mV/decade. At
0.77 V supply that is ten decades of current between off and on — the reason
threshold voltage cannot simply be lowered without a leakage explosion.

# 9. Safety and reliability considerations

- Electrostatic discharge destroys gates; handle and protect.
- Latch-up in CMOS needs layout and process guards.
- Hot carriers and NBTI age the device; qualify the life.
- Thermal runaway is possible at high power density.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a bias, the learner identifies the region and computes Id and gm.
- A measured curve matches the predicted operating point.

# 11. Sources and attribution

- Sze & Ng, *Physics of Semiconductor Devices* — MOS physics.
- Razavi, *Design of Analog CMOS Integrated Circuits* — square law and gm.
- `mat.semiconductor-materials` — doping and carriers.

# 12. Competency requirements for progression

- **L1:** regions and square-law current.
- **L2:** gm, subthreshold, body effect.
- **L3:** short-channel effects and reliability.
- **L4:** new devices with measured data.
