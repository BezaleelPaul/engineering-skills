# References

- Seader et al., *Separation Process Principles*.
- McCabe et al., *Unit Operations of Chemical Engineering*.
- `chem.thermodynamics` — VLE and azeotropes.
- `chem.transport-phenomena` — mass transfer.
- `chem.scale-up` — column scale-up.

## Tool limits

`separations.py` computes Fenske minimum stages and the relative volatility a stage
count requires. It does not model reflux policy, stage efficiency, hydraulics,
azeotropes or energy. It sizes the separation in stages; the rigorous simulation and
the cost comparison decide.
