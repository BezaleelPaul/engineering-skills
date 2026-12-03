# Fundamentals

## Basic rating life

```
L10 = (C / P)^p        million revolutions
L10h = (10^6 / (60 n)) (C / P)^p
```

`C` is the dynamic load rating, `P` the equivalent load, `n` the speed. `L10` is
the life reached by 90% of a population — not a guarantee for one bearing.

## Exponent

| Bearing | p |
|---|---|
| ball | 3 |
| roller | 10/3 |

The exponent is why load errors matter: at p = 3, a 20% load error is a 73% life
error.

## Equivalent load

```
P = X·Fr + Y·Fa
```

The factors `X`, `Y` depend on the bearing type and the `Fa/Fr` ratio. Use the
catalogue values; using `Fr` alone when there is thrust overestimates life.

## Required rating

```
C_req = P (60 n L10h / 10^6)^(1/p)
```

Solve for `C` when the envelope and life are fixed and you are choosing a part.

## Static safety

`C0 / P0` protects against brinelling under shock. A bearing can pass the fatigue
life and still fail statically.

## Fits

The rotating ring needs an interference fit; the stationary ring a looser one.
Reversing that is a classic field failure.

## Shaft and fastener checks

Bending and torsion combine; use a fatigue criterion (von Mises/Gerber/Goodman)
and check deflection at the gear or bearing seats, not just stress.
