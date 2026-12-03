# Fundamentals

## Geometric similarity

All lengths scale by the same ratio `R = D2/D1`. If the aspect ratio changes, the
similarity is broken and the rules do not transfer.

## Three rules

```
constant tip speed:    n2 = n1 / R
constant power/volume: n2 = n1 / R^(2/3)
constant Reynolds:     n2 = n1 / R²
```

Each preserves a different phenomenon: tip speed preserves shear at the impeller,
power/volume preserves mixing intensity, Reynolds preserves the flow regime.

## Power

```
P ∝ Np ρ n³ D⁵
```

With constant power per volume, `P2/P1 = R³`; with constant tip speed,
`P2/P1 = R²`. Both are large for a tenfold scale-up.

## Mixing time

Mixing time generally rises with scale. A rule that preserves power per volume keeps
intensity but the blend time still grows; a rule that preserves tip speed may leave
the bulk poorly mixed.

## Heat transfer

Area grows as `R²`, volume as `R³`, so area per volume falls as `1/R`. Heat removal
becomes the limiting phenomenon at scale; jackets and coils may need an external
loop.

## Regime

Laminar, transitional and turbulent scale differently. A pilot in the transitional
regime may not predict a plant in the turbulent one.

## Numbering up

For some processes (modular, flow chemistry), many small units are better than one
large one: heat transfer and mixing stay constant, at the cost of complexity and
capital.

## Pilot

Pilot the limiting phenomenon — heat, mixing, mass transfer or selectivity — not the
whole plant. That is what the scale-up rule is chosen to preserve.
