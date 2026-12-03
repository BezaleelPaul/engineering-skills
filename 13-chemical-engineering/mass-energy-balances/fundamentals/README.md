# Fundamentals

## Balance equation

```
accumulation = in − out + generation − consumption
```

At steady state the accumulation is zero. For each component, the generation and
consumption come from stoichiometry.

## Basis

Pick 1 kg, 1 kmol or 1 hour and convert everything to it. Without a stated basis,
two correct calculations can disagree.

## Recycle

With per-pass conversion `X` and recycle fraction `r` of the reactor feed:

```
overall = X / (1 − r),   valid for X + r ≤ 1
reactor feed = fresh / (1 − r)
```

The constraint is physical: you cannot recycle more unreacted material than exists.

## Purge

Inerts and byproducts enter with the fresh feed and leave only with the purge.
Without one they accumulate without bound. The purge rate is a trade between loss
of reactant and accumulation of inert.

## Degrees of freedom

```
DOF = unknowns − independent equations
```

Zero means solvable; negative means over-specified. Counting before solving saves
an hour of algebra.

## Energy balance

```
Q − W = Σ out h − Σ in h
```

Use enthalpies, including latent heat and heats of reaction. A temperature-only
balance is wrong whenever a phase changes.

## Simultaneous balances

Recycle couples the unit balances: the reactor feed depends on the separator return,
which depends on the reactor outlet. Solve them together or iterate to convergence.

## Checking

Close the total and every component. A balance that closes on total but not on a
component has a hidden stream or a wrong composition.
