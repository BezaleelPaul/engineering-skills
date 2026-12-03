# References

- Waters et al. (1993) — the NIOSH lifting equation.
- McAtamney & Corlett (1993) — RULA.
- Pheasant & Haslegrave, *Bodyspace* — anthropometry.
- `xd.human-factors` — task analysis, error and workload.
- `ind.lean-manufacturing` — line design that creates or removes the lift.

## Tool limits

`ergonomics.py` implements the NIOSH equation for two-handed, symmetric,
unrestricted lifting. It does not handle carrying, pushing, one-handed lifts, team
lifting or cumulative exposure over a shift, and it cannot replace RULA/REBA or a
competent assessment. It makes the geometry and the multipliers checkable.
