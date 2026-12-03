# Procedure: size a structural member

1. Define the load path and internal loads.
2. Compute bending and shear stress at the critical section.
3. For compression, compute Euler buckling with the real end condition.
4. Apply the factor of safety and compute the margin.
5. Check fatigue at stress concentrations.
6. Check aeroelastic limits if stiffness-driven.
7. Verify with a test or validated FE model.
8. Record loads, assumptions and margins.

**Acceptance:** load path, stress, buckling, fatigue and margins documented.

**Stop:** stiffness-driven design is too heavy.

**Rollback:** keep the previous layout until tested.
