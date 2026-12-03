# References

- Felder & Rousseau, *Elementary Principles of Chemical Processes*.
- Seader et al., *Separation Process Principles*.
- `mech.thermodynamics` — energy and phase change.
- `chem.reaction-engineering` — stoichiometry and conversion.

## Tool limits

`balances.py` handles single-component mixing and splitting and a recycle
conversion relation. It does not solve multicomponent, reacting flowsheets or the
energy balance. It checks the arithmetic and the feasibility constraint; the full
flowsheet needs a solver and the plant data.
