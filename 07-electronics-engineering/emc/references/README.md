# References

- Ott, *Electromagnetic Compatibility Engineering* — the standard reference.
- CISPR 32, CISPR 11 — emission limits and conditions.
- IEC 61000-4 series — immunity tests.
- `el.signal-integrity` — return paths and transmission lines.
- `ee.power-electronics` — the switching source behind much of the noise.

## Tool limits

`emc.py` computes an ideal LC corner, an asymptotic second-order attenuation, a
margin and a far-field distance conversion. It does not model component
non-idealities, resonance, cable impedance, chamber conditions or detector
bandwidth. Use it to plan and to catch unit and distance errors; a calibrated test
house produces the compliance evidence.
