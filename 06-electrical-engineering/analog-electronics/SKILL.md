---
name: analog-electronics
description: Design and check op-amp stages - inverting/non-inverting gain, closed-loop bandwidth from gain-bandwidth product, slew-rate limits and input impedance, with a runnable calculator. Use when sizing feedback resistors, checking whether an op-amp can deliver a signal at frequency, or explaining why a stage distorts at high frequency.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An op-amp stage is a set of trade-offs: gain versus bandwidth, speed versus
power, input impedance versus noise. This skill computes the trade-offs before
the board is built.

Taxonomy subdomain: `ee.analog-electronics` (prerequisite
`ee.circuit-fundamentals`).

# 2. Prerequisite knowledge

- Ideal op-amp model and feedback
- Inverting/non-inverting configurations
- Gain-bandwidth product, phase margin
- Slew rate and full-power bandwidth

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute ideal gain for inverting/non-inverting stages |
| 2 Intermediate | Check bandwidth and slew limits; choose resistors with real constraints |
| 3 Advanced | Design low-noise, high-speed or precision stages; stability analysis |
| 4 Expert | New topologies or measured performance beyond the state of the art |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/opamp.py    gain / bandwidth / slew checks
tests/test_opamp.py
```

Ideal op-amp arithmetic with first-order bandwidth. Input bias current, offset,
noise and capacitive load stability are separate checks.

# 5. Engineering methodology

1. **Start from the signal**: amplitude, frequency, source impedance, load.
2. **Pick the configuration**: inverting for a virtual ground, non-inverting for
   high input impedance.
3. **Check bandwidth**: closed-loop bandwidth = GBW / noise gain.
4. **Check slew rate** at the highest full-power frequency.
5. **Choose resistor values** for noise, bias current and power, not just gain.

# 6. Practical implementation procedures

1. Compute gain:

   ```sh
   python3 tools/opamp.py gain --rin 10k --rf 100k --mode inverting
   # gain -10.0000 (-20.00 dB)
   ```

2. Check closed-loop bandwidth:

   ```sh
   python3 tools/opamp.py bandwidth --gbw 1e6 --gain 10
   # closed-loop bandwidth 100000 Hz
   ```

3. Check slew at the worst case:

   ```sh
   python3 tools/opamp.py slew --slew-rate 0.5e6 --vpp 3.3 --freq 100e3
   # SLEW-LIMITED
   ```

4. If slew-limited, reduce frequency/amplitude, choose a faster part, or lower
   gain.
5. Confirm resistor values against bias current and noise budget.
6. Verify on the bench with a square wave and a sine sweep.

**Acceptance:** gain, bandwidth and slew all satisfy the signal requirement, and
resistor values are justified.

**Stop condition:** the required bandwidth exceeds GBW/gain or the slew check
fails — stop and change the part or topology. **Rollback:** keep the previous
stage values until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Gain correct at DC, drops at 10 kHz | bandwidth limit | lower gain or faster part |
| Sine looks like a triangle | slew limit | higher slew rate or lower amplitude |
| Distortion with capacitive load | stability margin | series resistor/isolation |
| Offset too large | bias current × resistor | lower resistors or bias compensation |
| Gain wrong | resistor tolerance or wrong topology | measure values, check configuration |
| Noise high | large feedback resistors | lower values, lower-noise part |

# 8. Real-world examples

A ×10 stage with a 1 MHz GBW part: closed-loop bandwidth is 100 kHz. At 100 kHz
and 3.3 Vpp, the required slew is `π · 3.3 · 100k ≈ 1.04 V/µs`; a 0.5 V/µs part
delivers a triangle instead of a sine. Both checks are needed: the small-signal
bandwidth says 100 kHz is fine, the large-signal check says it is not.

# 9. Safety and reliability considerations

- Check the supply range and input common-mode range, not just gain.
- Watch power dissipation in feedback networks at high supply voltages.
- Stability with capacitive loads needs a bench check, not just arithmetic.
- For precision, account for offset drift over temperature.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a signal requirement, the learner selects a configuration and verifies
  gain, bandwidth and slew.
- A bench measurement confirms the predicted bandwidth within tolerance.

# 11. Sources and attribution

- Sedra & Smith, *Microelectronic Circuits* — op-amp configurations and limits.
- Horowitz & Hill, *The Art of Electronics* — practical stage design.
- TI/ADI op-amp application notes — bandwidth and slew guidance.

# 12. Competency requirements for progression

- **L1:** ideal gain calculations.
- **L2:** bandwidth and slew checks with real parts.
- **L3:** noise/stability design.
- **L4:** new topologies with measured performance.
