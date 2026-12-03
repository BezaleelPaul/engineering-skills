# References

- Callister & Rethwisch, *Materials Science and Engineering*.
- Ashby, *Materials Selection in Mechanical Design*.
- AWS D1.1 / ISO 3834 — welding qualification.
- `mat.phase-thermodynamics` — phase behaviour and heat treatment.
- `mat.mechanical-behavior` — fatigue, toughness and failure.

## Tool limits

`alloy.py` computes an IIW carbon equivalent and a rule-of-mixtures density. It
does not model thickness, restraint, hydrogen or microstructure, and the CE
thresholds are guidance rather than acceptance criteria. A qualified procedure and
the governing standard decide whether a joint is acceptable.
