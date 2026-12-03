# References

- Cook et al., *Concepts and Applications of Finite Element Analysis*.
- Zienkiewicz & Taylor, *The Finite Element Method*.
- `mech.materials-mechanics` — stress and failure criteria.
- `simulation-practice` — convergence, order and uncertainty.
- `mech.statics-dynamics` — the hand calculations to verify against.

## Tool limits

`bar.py` solves a 1D uniform axial bar with linear elements and one point load. It
is a verification artifact: it shows assembly, boundary conditions, reactions and
mesh independence on a case with an exact answer. It is not a general FE solver and
does not model bending, shear, contact or nonlinearity.
