# References

- Sze & Ng, *Physics of Semiconductor Devices* — MOS fundamentals.
- Razavi, *Design of Analog CMOS Circuits* — square law, gm, body effect.
- `mat.semiconductor-materials` — doping and carriers.
- `semi.cmos-process` — how the device is built.

## Tool limits

`device.py` implements the long-channel square law and a subthreshold swing
estimate. It ignores velocity saturation, DIBL, gate leakage, quantum effects and
measurement parasitics. It identifies region and trend; a compact model or a
measurement decides the real operating point.
