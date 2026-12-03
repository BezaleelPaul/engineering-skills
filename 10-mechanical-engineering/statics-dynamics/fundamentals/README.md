# Fundamentals

## Equilibrium

```
ΣF = 0      ΣM = 0
```

A determinate beam has as many independent reactions as equilibrium equations.
More reactions means indeterminacy: compatibility of deformation is required.

## Simply supported, central point load

| Quantity | Formula |
|---|---|
| reaction | `R = P/2` |
| max moment | `M = P L / 4` |
| max deflection | `δ = P L³ / (48 E I)` |
| bending stress | `σ = M c / I` |
| required inertia | `I = P L³ / (48 E δ_limit)` |

`c` is the distance from the neutral axis to the extreme fibre.

## Section properties

For a rectangle `b × h`: `I = b h³ / 12`, `c = h/2`. Doubling depth increases
stiffness 8×; doubling width only 2×. Depth is the efficient lever.

## Deflection limits

Serviceability limits are project-specific: L/250 for general structure, L/360
where finishes crack, tighter for precision machinery. State the limit you used.

## Static vs dynamic

A suddenly applied load produces up to 2× the static deflection; impact can be
much higher. Vibration adds a resonance check that statics cannot provide.
