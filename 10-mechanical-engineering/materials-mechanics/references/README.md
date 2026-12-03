# References

- Hibbeler, *Mechanics of Materials* — combined loading, principal stresses.
- Shigley, *Mechanical Engineering Design* — failure theories and safety factors.
- Callister & Rethwisch, *Materials Science and Engineering* — yield criteria.
- `mat.mechanical-behavior` — fatigue and fracture for cyclic loads.

## Tool limits

`combined.py` is linear-elastic plane stress. It does not include stress
concentrations, residual stress, fatigue, buckling or triaxial states; apply
those corrections or use a full FE analysis.
