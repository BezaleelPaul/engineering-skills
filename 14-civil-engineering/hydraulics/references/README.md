# References

- Chow, *Open-Channel Hydraulics*.
- `mech.fluid-mechanics` — pipe flow.
- `res.statistics` — return periods.
- `civ.transportation` — road drainage.

## Tool limits

`hydraulics.py` computes Manning uniform flow and the rational peak flow. It does
not route hydrographs, model backwater or size culverts by inlet/outlet control. It
gives capacity and peak flow; a hydraulic model supplies the rest.
