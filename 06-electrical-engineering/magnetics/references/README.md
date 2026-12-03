# References

- Erickson & Maksimovic, *Fundamentals of Power Electronics* — inductor design and
  converter operation.
- Goldman, *Magnetic Components for Power Electronics* — winding and core practice.
- TDK/Ferroxcube — saturation curves and core loss data.
- `ee.power-electronics` — the converter around the inductor.

## Tool limits

`inductor.py` computes ideal inductance, ripple and flux. It does not model core
loss, fringing, temperature derating or skin effect; those require the core
datasheet and measurement.
