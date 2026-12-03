# References

- Kalpakjian & Schmid, *Manufacturing Engineering* — processes and costs.
- Boothroyd et al., *Product Design for Manufacture and Assembly*.
- ASME Y14.5 — datums, tolerances and fits.
- `quality-engineering` — capability, SPC and inspection.
- `mech.cad` — drawing and GD&T practice.
- `mech.materials-mechanics` — why the material and process interact.

## Tool limits

`stack.py` combines stated tolerances under worst-case and independent-RSS
assumptions. It does not know the process distribution, does not handle correlated
dimensions, and does not replace a capability study. The worst-case result is a
guarantee; the statistical result is a model that must be validated.
