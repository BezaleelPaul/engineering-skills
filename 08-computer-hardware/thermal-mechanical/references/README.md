# References

- Incropera & DeWitt, *Heat and Mass Transfer* — convection and radiation.
- Lee, *Thermal Design of Electronic Equipment* — networks and sinks.
- `mech.thermodynamics` — energy balance.
- `mech.fluid-mechanics` — airflow and pressure drop.
- `mat.mechanical-behavior` — thermal fatigue.

## Tool limits

`thermal.py` uses a steady-state, one-dimensional resistance network with supplied
`Rjc`, `Rcs` and `Rsa`. It does not model spreading resistance, radiation, airflow
distribution, transient impedance or thermal fatigue. It computes the budget; the
worst-case measurement is the evidence.
