# References

- Campbell, *Fabrication Engineering at the Micro- and Nanoscale*.
- Sze & Ng, *Physics of Semiconductor Devices* — device context.
- `semi.device-physics` — the transistor.
- `semi.yield-reliability` — good die.
- `semi.physical-design` — the layout the process prints.

## Tool limits

`process.py` computes the Rayleigh resolution and depth of focus and a gross
dies-per-wafer estimate. It does not model OPC, multi-patterning, etch bias, overlay
or defect-limited yield. It supplies the first numbers; the process window and
yield data decide.
