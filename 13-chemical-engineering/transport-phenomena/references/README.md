# References

- Bird, Stewart & Lightfoot, *Transport Phenomena*.
- Incropera & DeWitt, *Heat and Mass Transfer*.
- `mech.fluid-mechanics` — flow and pressure drop.
- `chem.thermodynamics` — properties.
- `chem.separations` — where the coefficients are used.

## Tool limits

`transport.py` evaluates Dittus-Boelter for heat and mass transfer in smooth
circular tubes. It does not cover laminar flow, entrance regions, packed beds,
rough surfaces or property variation beyond moderate ranges. It gives the turbulent
tube estimate and its arithmetic; the correlation choice remains the engineer's.
