# References

- Mosley et al., *Reinforced Concrete Design*.
- EN 1992 / ACI 318 — design codes.
- `civ.structural-analysis` — the forces.
- `civ.construction-materials` — the concrete.
- `civ.geotechnical` — the foundations.

## Tool limits

`design.py` computes a ULS/SLS combination and singly reinforced bending steel. It
does not design shear, deflection, crack width, anchorage, fire, steel members or
seismic detailing. It gives the bending check and the compression-steel signal; the
code and a reviewer supply the rest.
