# References

- Wertz & Larson, *Space Mission Analysis and Design*.
- Sutton & Biblarz, *Rocket Propulsion Elements*.
- `aero.propulsion` — the engine.
- `aero.structures` — mass and loads.
- `aero.gnc` — navigation in orbit.

## Tool limits

`space.py` computes the rocket equation, circular orbit and Hohmann transfer with
impulsive burns and two-body motion. It does not model losses, finite burns,
perturbations, plane changes or subsystem budgets. It supplies the first-order
budget; the trajectory and system analysis supply the rest.
