# Fundamentals

## The iron-carbon system

Steel is an iron-carbon alloy with other elements. Carbon content and cooling rate
decide the phases: ferrite, pearlite, bainite and martensite. Martensite is hard
and brittle; pearlite is softer and tougher. Heat treatment chooses between them.

## Strengthening mechanisms

| Mechanism | How | Trade-off |
|---|---|---|
| solid solution | alloying atoms distort the lattice | conductivity, corrosion |
| grain refinement | more grain boundary area | processing |
| work hardening | dislocation density | ductility |
| precipitation | fine second-phase particles | over-ageing at temperature |

A strength number without its mechanism is not a material specification.

## Carbon equivalent

```
CE = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15
```

| CE | Guidance |
|---|---|
| ≤ 0.40 | readily weldable |
| 0.40–0.45 | care: preheat, procedure |
| > 0.45 | preheat, low hydrogen, qualified procedure |

The formula is a screening tool. Thickness, restraint and hydrogen level also
matter, which is why the procedure test exists.

## Condition

The same alloy at hot-rolled, normalised and quenched-and-tempered conditions has
different yield strength, toughness and residual stress. Specify the condition.

## Corrosion

- **Galvanic**: two metals in contact, the less noble corrodes.
- **Pitting**: chlorides break the passive film.
- **Sensitisation**: chromium carbides at grain boundaries in some stainless
  steels, leaving chromium-depleted zones.

## Density of a mixture

```
ρ = Σ f_i ρ_i
```

For a two-phase alloy or a composite. It ignores porosity, which is often the
property that actually matters.
