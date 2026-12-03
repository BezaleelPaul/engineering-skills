# Example: a bar with an exact answer

```sh
python3 tools/bar.py solve --length 1 --area 1e-4 --e 200e9 --force 1000 \
  --elements 4
# tip displacement 5.000000e-05 m  (exact 5.000000e-05)
# stress 10000000.0 Pa  reaction -1000.0 N
```

```
u = FL/(AE) = 1000 × 1 / (1e-4 × 200e9) = 5e-5 m
σ = F/A = 1000 / 1e-4 = 10 MPa
```

## Mesh independence is the point

The 1D bar element is exact for a uniform bar, so 1 element and 16 elements give
the same tip displacement. That is not a property of FEA in general; it is a
property of this case, and it makes the solver verifiable. When the model later
disagrees with a test, you know the bug is in the idealisation.

## What refinement would show in 2D

In a 2D plate with a hole, the peak stress converges as the mesh refines but
slowly near the hole. The useful check is the stress concentration factor from a
handbook: `Kt = σ_max / σ_nominal`. If the model does not approach it, the mesh or
the boundary conditions are wrong.

## A boundary-condition trap

Fixing a node in all directions instead of only the axial one over-constrains the
bar and changes the answer. Supports are physics, not a convenience to stop the
solver warning about rigid-body motion.
