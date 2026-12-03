# References

- Callister & Rethwisch, *Materials Science and Engineering* — ceramics.
- Munz & Fett, *Ceramics: Mechanical Properties, Failure Behaviour*.
- ASTM C1239 — Weibull parameters for advanced ceramics.
- `mat.mechanical-behavior` — fracture mechanics and fatigue.
- `mech.fea` — stress fields for a component.

## Tool limits

`ceramic.py` implements the two-parameter Weibull relation, the required-strength
inverse and the standard thermal-shock parameter. It does not handle multiaxial
stress, subcritical crack growth, proof-test effects or volume corrections
directly. Those are set out in the fundamentals and must be applied to the result.
