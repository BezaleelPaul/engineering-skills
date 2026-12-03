# References

- Fogler, *Elements of Chemical Reaction Engineering*.
- Levenspiel, *Chemical Reaction Engineering*.
- `chem.mass-energy-balances` — mole and energy balances.
- `chem.scale-up` — from pilot to plant.
- `chem.process-safety` — exothermic hazards.

## Tool limits

`reactor.py` implements first-order, isothermal, constant-density design equations.
It does not model higher orders, heat effects, multiple reactions, catalysis or
non-ideal flow. It shows the reactor-type comparison; the real design needs the
measured kinetics and the energy balance.
