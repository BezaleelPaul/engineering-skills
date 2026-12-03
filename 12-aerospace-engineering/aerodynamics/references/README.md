# References

- Anderson, *Introduction to Flight*.
- Abbott & von Doenhoff, *Theory of Wing Sections*.
- `mech.fluid-mechanics` — the flow physics.
- `aero.flight-dynamics` — forces into motion.
- `aero.propulsion` — thrust to balance drag.

## Tool limits

`aero.py` computes lift, a parabolic drag polar and the ISA troposphere. It does not
model compressibility, viscous drag rise, high-lift devices or real airfoil data. It
supplies the first-order performance; a polar or wind tunnel supplies the evidence.
