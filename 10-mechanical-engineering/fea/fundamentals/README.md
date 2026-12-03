# Fundamentals

## Discretisation

The body is divided into elements connected at nodes. The displacement inside an
element is interpolated from the nodal values by shape functions `N`:

```
u(x) = N(x) · u_e
```

## Element stiffness

For the 1D axial bar:

```
K_e = (E A / L_e) [ 1  -1 ]
                    [-1   1 ]
```

For general elements, `K_e = ∫ Bᵀ D B dV`, with `B` the strain-displacement matrix
and `D` the material matrix.

## Assembly and boundary conditions

Global `K` is assembled by adding element contributions at shared nodes. Supports
remove rows and columns (or add penalty/constraint equations); loads go into the
right-hand side.

```
K u = F
```

## Reactions

```
R = K u − F
```

At equilibrium the reactions balance the applied loads. Checking that sum is the
cheapest model sanity test there is.

## Verification

Reproduce a closed-form case before trusting a new model. For the uniform bar,
`u = Fx/(AE)` and `σ = F/A`; a solver that misses them is wrong, not approximate.

## Convergence

Refine the mesh and plot the quantity of interest. It should approach a stable
value. If it grows without bound, the model has a singularity — a point load, a
re-entrant corner, or a rigid constraint on a single node.

## Stress recovery

Nodal averaging smooths stress and can hide a peak. Look at unaveraged element
values where the gradient is steep, and report the location, not just the maximum.

## Element choice

| Geometry | Element |
|---|---|
| slender | beam/truss |
| thin wall | shell |
| solid, complex | tetra/hex |
| contact | special interface elements |

Using a solid mesh for a thin panel wastes degrees of freedom and can lock.
