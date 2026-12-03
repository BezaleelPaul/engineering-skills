# Fundamentals

## Limit states

- **ULS**: collapse or structural failure, with factored loads.
- **SLS**: deflection, cracking, vibration, with service loads.

Both must pass; a section strong enough but too flexible fails serviceability.

## Load combination

A common ULS combination:

```
1.4 D + 1.6 L
```

Codes differ; the point is to use the governing combination, not the largest total.

## RC bending

```
K = M / (fck b d²)
z ≈ 0.95 d
As = M / (0.87 fy z)
```

`K > 0.167` (roughly) means the section is beyond singly reinforced capacity and
needs compression steel or more depth.

## Minimum steel

Codes require minimum reinforcement to prevent brittle failure and control cracking.
The calculated area is a lower bound, not the answer.

## Shear

Links carry diagonal tension. Shear failure is brittle and sudden; it is designed
separately from bending.

## Detailing

Cover for durability and fire, bar spacing for concrete flow, anchorage for force
transfer. A correct area with bad detailing is an unsafe design.

## Steel

Section classification (compact, semi-compact, slender), lateral-torsional buckling
and connection design. Steel is checked for stability as well as stress.

## Fire

Reduced strength at temperature and required cover or protection. It changes the
section, not just the finish.
