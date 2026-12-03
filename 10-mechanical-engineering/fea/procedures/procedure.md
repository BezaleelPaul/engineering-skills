# Procedure: verify an FE model

1. State the idealisation: geometry, material, loads and supports.
2. Pick a case with a closed-form answer and reproduce it.
3. Check reactions balance the applied loads.
4. Refine the mesh; plot the quantity of interest against element size.
5. Identify singularities and decide how to report them.
6. Compare with a hand calculation or a measurement.
7. Record the model, mesh, solver version and assumptions.
8. Review the boundary conditions as assumptions, not facts.

**Acceptance:** exact case reproduced, equilibrium checked, convergence shown.

**Stop:** the quantity of interest does not converge.

**Rollback:** keep the verified model and mesh settings.
