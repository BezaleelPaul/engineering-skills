# References

- Zlokarnik, *Scale-up in Chemical Engineering*.
- Paul et al., *Handbook of Industrial Mixing*.
- `chem.reaction-engineering` — reaction at scale.
- `chem.separations` — separation at scale.
- `chem.process-safety` — the relief scenario changes.

## Tool limits

`scaleup.py` computes impeller speed and power ratios under three similarity rules
with geometric scaling. It does not model mixing time, heat transfer, shear stress
distributions, Rheology or regime transitions. It shows the trade between the rules;
the limiting phenomenon and the plant run decide.
