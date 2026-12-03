# References

- Cengel & Boles, *Thermodynamics* — first and second law, cycles.
- Incropera & DeWitt, *Heat and Mass Transfer* — LMTD, effectiveness-NTU, `U`.
- `xd.applied-physics` — units and energy balances.
- `mech.fluid-mechanics` — the flow side of the exchanger.

## Tool limits

`thermal.py` uses ideal, steady-state relations with constant specific heats. It
does not look up fluid properties, model two-phase flow, pressure drop, fouling or
transients. Those decide real performance; the tool sets the limit and the first
sizing, which is where the expensive mistakes are made.
