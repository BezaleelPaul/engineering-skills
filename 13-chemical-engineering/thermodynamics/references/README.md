# References

- Smith, Van Ness & Abbott, *Introduction to Chemical Engineering Thermodynamics*
  — standard states, equilibrium, non-ideality.
- NIST-JANAF — reference thermochemical data.
- `mat.phase-thermodynamics` — phase equilibria built on ΔG.
- `chem.process-safety` — the hazard side of the same reaction.

## Tool limits

`thermo.py` evaluates ideal standard-state relations. It does not compute
activities, handle multi-reaction equilibrium, or account for heat capacity
changes with temperature; those need a process simulator and data.
