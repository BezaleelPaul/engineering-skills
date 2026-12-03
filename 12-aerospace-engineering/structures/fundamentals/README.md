# Fundamentals

## Bending

```
σ = M c / I
```

`c` is the distance to the extreme fibre. A thin-walled section is more efficient in
bending when material is far from the neutral axis.

## Buckling

```
Pcr = π² E I / (K L)²
```

`K` is the effective-length factor: 1.0 pinned-pinned, 0.5 fixed-fixed, 2.0
cantilever. The end condition can change the load by a factor of four.

## Slenderness

Long, thin members fail by buckling below yield. Short, stocky members yield first.
The transition sets the design.

## Fatigue

Repeated loads grow cracks from stress concentrations. Damage tolerance assumes a
crack and inspects for it; safe-life retires the part before the crack grows.

## Aeroelasticity

- **Divergence**: aerodynamic moment exceeds structural restoring moment.
- **Flutter**: coupled bending-torsion oscillation that extracts energy from the
  airflow.

Both are stiffness and mass-balance problems, not strength problems.

## Composites

Directional strength and stiffness, and failure modes (delamination, fibre failure)
that differ from metals. Allowables are statistical.

## Margins

```
margin = allowable / (load × factor) − 1
```

A positive margin with a stated factor is the design statement. A stress below yield
is not the same as a margin.

## Load paths

Follow the load from the aerodynamic surface to the attachment. A path that depends
on a joint in tension needs a different check than one in shear.
