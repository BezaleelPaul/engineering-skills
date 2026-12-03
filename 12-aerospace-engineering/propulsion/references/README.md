# References

- Mattingly, *Elements of Propulsion*.
- Sutton & Biblarz, *Rocket Propulsion Elements*.
- `mech.thermodynamics` — the cycle.
- `aero.aerodynamics` — the flow and drag.
- `aero.space-systems` — the mission.

## Tool limits

`propulsion.py` computes momentum thrust, TSFC and ideal Brayton efficiency. It does
not model components, bypass streams, off-design operation or the rocket equation.
It gives the first-order trade; a cycle deck and a test supply the rest.
