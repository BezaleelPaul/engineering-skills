# References

- White, *Fluid Mechanics* — pipe flow, losses, pumps.
- Munson et al., *Fundamentals of Fluid Mechanics* — system curves.
- Swamee & Jain (1976) — explicit friction factor.
- `mech.thermodynamics` — fluid properties and energy balance.
- `mech.machine-design` — pump hardware.

## Tool limits

`pipe.py` covers steady, single-phase, incompressible flow in a circular pipe. It
does not model compressibility, two-phase flow, non-Newtonian fluids, water hammer
or network branching. Minor losses are entered as an equivalent pressure, not a
`K` list; the procedure shows how to sum them.
