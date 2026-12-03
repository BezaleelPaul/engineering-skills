# References

- Sze & Ng, *Physics of Semiconductor Devices* — carriers, junctions, breakdown.
- Pierret, *Semiconductor Device Fundamentals* — worked relations.
- CODATA — `q` and `ε0`.
- `mat.crystal-structure` — lattice and defects.
- `el.microcontrollers` — devices built on these materials.

## Tool limits

`semi.py` assumes room temperature unless you supply `ni`, complete ionisation,
non-degenerate statistics and constant mobility. It does not model compensation,
Fermi-Dirac statistics, temperature-dependent mobility, breakdown or defects.
Those decide real device performance; the tool sets the design point and catches
unit and mass-action errors.
