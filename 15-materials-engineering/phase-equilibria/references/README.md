# References

- Porter, Easterling & Sherif, *Phase Transformations in Metals and Alloys* —
  equilibrium, TTT/CCT, transformation kinetics.
- Callister & Rethwisch, *Materials Science and Engineering* — diagrams and the
  lever rule.
- ASM Handbook Volume 3 — evaluated phase diagrams.
- `chem.thermodynamics` — the ΔG that produces the diagram.

## Tool limits

`lever.py` computes equilibrium fractions from two phase compositions and
classifies a eutectic position. It does not read a diagram image, handle
three-phase reactions, or model non-equilibrium microstructures.
