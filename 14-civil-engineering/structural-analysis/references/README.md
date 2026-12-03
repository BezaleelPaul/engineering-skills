# References

- Hibbeler, *Structural Analysis*.
- `mech.statics-dynamics` — equilibrium.
- `civ.structural-design` — the design checks.
- `mech.fea` — complex geometries.

## Tool limits

`beam.py` computes simply supported point-load and UDL cases. It does not model
cantilevers, continuous beams, frames, moving loads or second-order effects. It
gives the common cases and their arithmetic; a frame analysis supplies the rest.
