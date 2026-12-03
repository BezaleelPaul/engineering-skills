# References

- Das, *Principles of Foundation Engineering*.
- Terzaghi et al., *Soil Mechanics*.
- `civ.structural-analysis` — the loads.
- `mech.fluid-mechanics` — seepage.
- `civ.construction-management` — temporary works.

## Tool limits

`geo.py` computes Terzaghi bearing capacity for a strip footing. It does not apply
shape/depth factors, model layered soil or compute settlement, slope stability or
pile capacity. It gives the first-order capacity; the investigation and the
settlement analysis decide the foundation.
