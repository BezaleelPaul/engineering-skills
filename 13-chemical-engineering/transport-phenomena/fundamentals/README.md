# Fundamentals

## Flux laws

```
momentum:  τ = −μ du/dy
heat:      q = −k dT/dy
mass:      J = −D dC/dy
```

Same form, same mathematics. That is the analogy that lets one correlation inform
another.

## Dimensionless groups

| Group | Definition | Meaning |
|---|---|---|
| Re | ρvD/μ | inertia / viscosity |
| Pr | μcp/k | momentum / thermal diffusivity |
| Sc | μ/(ρD) | momentum / mass diffusivity |
| Nu | hD/k | dimensionless heat transfer |
| Sh | kcD/D | dimensionless mass transfer |

## Dittus-Boelter

```
Nu = 0.023 Re^0.8 Pr^0.4   (heating)
Sh = 0.023 Re^0.8 Sc^0.4
```

Valid for fully developed turbulent flow in smooth tubes, `Re > 10⁴`, `L/D > 10`,
moderate property variation.

## Boundary layers

The layer where velocity, temperature or concentration changes. Its thickness grows
along the surface; entrance regions have higher coefficients.

## Laminar flow

Below `Re ≈ 2300`, use the Graetz solution; Dittus-Boelter does not apply and will
over-predict.

## Packed beds

Ergun for pressure drop; specific correlations for heat and mass transfer. The
particle diameter, not the tube diameter, sets the scale.

## Film temperature

Evaluate properties at the film temperature `(T_surface + T_bulk)/2`; using bulk
properties at a large ΔT introduces error.

## Fouling

`1/U_fouled = 1/U_clean + R_f`. A design without a fouling factor fails slowly and
predictably.
