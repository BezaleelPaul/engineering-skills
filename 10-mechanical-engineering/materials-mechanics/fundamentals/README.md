# Fundamentals

## Individual stresses

| Load | Stress | Section property |
|---|---|---|
| axial `P` | `σ = P/A` | area |
| bending `M` | `σ = M c / I` | second moment |
| torsion `T` | `τ = T c / J` | polar moment |
| transverse shear `V` | `τ = VQ/(It)` | first moment |

## Principal stresses (plane stress)

```
σ1,2 = σx/2 ± √((σx/2)² + τxy²)
τmax = √((σx/2)² + τxy²)
```

## Failure theories

| Material | Criterion |
|---|---|
| ductile | von Mises: `σvm = √(σx² + 3τxy²)` |
| ductile (conservative) | Tresca: `σ1 − σ3 ≤ σy` |
| brittle | maximum principal stress |

von Mises is standard for metals; using it for cast iron or ceramics is unsafe.

## Safety factor

```
n = σy / σvm
```

Choose `n` from consequence, load uncertainty and material variability. A
calculated `n = 1.1` is a redesign, not a pass.

## What is not included

Stress concentrations (multiply by `Kt`), residual stress, fatigue, buckling and
temperature effects. Each is a separate check.
