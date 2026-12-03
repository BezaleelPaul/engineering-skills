# Fundamentals

## Equilibrium

```
ΣF = 0,  ΣM = 0
```

Reactions come from equilibrium before any internal force is computed, and they are
the first check on a model.

## Beam cases

| Case | Mmax | δmax |
|---|---|---|
| point at midspan | PL/4 | PL³/(48EI) |
| UDL | wL²/8 | 5wL⁴/(384EI) |

Deflection grows with `L⁴`, which is why span dominates serviceability.

## Shear and moment

Shear is the integral of load; moment is the integral of shear. The maximum moment
occurs where shear crosses zero.

## Deflection limits

`L/250` for general floors, `L/360` for brittle finishes, tighter for machinery. The
limit is a serviceability requirement, not a strength one.

## Indeterminacy

Continuous beams and frames have more reactions than equilibrium equations. Their
forces depend on stiffness; a simple-beam model is unconservative for sagging and
may be conservative at supports.

## Load combinations

Codes combine dead, live, wind and snow with factors. The governing combination is
not always the one with the largest total load.

## Second order

Slender members amplify moments through `P-Δ`. The amplified moment, not the first
order one, is the design input.

## Validation

Check reactions sum to the applied load and that the deflected shape matches the
supports. Those two checks catch most modelling errors.
