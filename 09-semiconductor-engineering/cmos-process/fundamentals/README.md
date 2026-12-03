# Fundamentals

## Lithography

```
R = k1 λ / NA
DOF = k2 λ / NA²
```

`k1` depends on the resist and illumination; `k2` on the process. Higher NA improves
resolution and shrinks DOF — the trade that makes the process window the hard
problem.

## Process flow

Typical CMOS: well formation, isolation, gate stack, source/drain implants, spacer,
silicide, contacts, interconnect layers, passivation. Each patterned layer is a
mask; each mask is cost and a defect opportunity.

## Deposition and etch

CVD/PVD/ALD deposit; plasma etch removes. Directionality and selectivity decide
profile and damage. Etch bias changes the printed dimension.

## Implant and anneal

Dose and energy set doping; anneal activates it and diffuses it. Thermal budget is
shared across the flow — a later step can move an earlier profile.

## CMP

Chemical-mechanical planarisation keeps the depth of focus usable across the die.
Without it, the process window closes at larger die sizes.

## Advanced patterning

Multi-patterning and EUV push resolution below the single-exposure limit at the
cost of mask count and overlay control.

## Masks and cost

Cost rises with mask count, die area and low yield. A node is an economic choice,
not only a physical one.

## Dies per wafer

```
gross ≈ π (D/2 − edge)² / (die_x × die_y)
```

Gross is geometry; good die is gross times yield.

## Cleanroom

Particles, metals and organics are the enemies. Design rules and protocols exist
because a single particle can kill a die.
