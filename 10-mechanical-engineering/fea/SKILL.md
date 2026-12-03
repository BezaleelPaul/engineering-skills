---
name: fea
description: Use finite element analysis without fooling yourself - discretisation and shape functions, element stiffness and assembly, boundary conditions, and verification against an exact solution, with a runnable 1D bar solver. Use when a stress plot looks plausible, when mesh refinement changes the answer, or before trusting a simulation in a design review.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

FEA turns a differential equation into a linear system. The arithmetic is easy;
the judgement — boundary conditions, mesh, verification — is the engineering.
This skill builds a solver small enough to verify against a closed-form answer.

Taxonomy subdomain: `mech.fea` (prerequisites `mech.materials-mechanics`,
`mech.statics-dynamics`).

# 2. Prerequisite knowledge

- Stress, strain and Hooke's law
- Matrices and linear systems
- Boundary conditions and reactions
- Calculus: weak form and integration

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain discretisation and run a verified tutorial case |
| 2 Intermediate | Build/verify a model; check mesh convergence; interpret stress |
| 3 Advanced | Nonlinear, contact, dynamics and error estimation |
| 4 Expert | New formulations or validated methods for a class of problems |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/bar.py    1D axial bar: assembly, solve, stress, reaction
tests/test_bar.py
```

A teaching-scale solver with an exact reference. It does not replace a general FE
package; it shows the steps those packages hide.

# 5. Engineering methodology

1. **Define the idealisation**: geometry, material, loads, supports.
2. **Start with an exact or hand case** you can check.
3. **Refine the mesh** until the quantity of interest stops changing.
4. **Check equilibrium**: reactions balance applied loads.
5. **Check stress at a singularity** — refinement will not converge there.
6. **Record the model, the mesh and the verification**.

# 6. Practical implementation procedures

1. Build the model and solve:

   ```sh
   python3 tools/bar.py solve --length 1 --area 1e-4 --e 200e9 --force 1000 \
     --elements 4
   # tip displacement 5.000000e-05 m  (exact 5.000000e-05)
   # stress 10000000.0 Pa  reaction -1000.0 N
   ```

2. The exact solution is `u = FL/(AE)`, so any mesh must reproduce it. A solver
   that does not is broken, not "approximate".
3. For a real part, refine the mesh and plot the quantity of interest against
   element size.
4. Check that reactions sum to the applied load.
5. Refine near a stress concentration only until the model's idealisation, not the
   mesh, is the limit.
6. Compare with a hand calculation, a strain gauge or a known case.

**Acceptance:** exact case reproduced, mesh converged for the quantity of interest,
equilibrium checked, assumptions recorded.

**Stop condition:** the answer changes with every refinement at a geometric
singularity — stop and report a nominal stress with the singularity stated, not a
converged number. **Rollback:** keep the verified model and its mesh settings.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Plausible but wrong | no verification case | reproduce an exact solution |
| Stress rises with refinement | singularity | report nominal, not peak |
| Displacement too small | over-constrained supports | check boundary conditions |
| Reactions don't balance | missing load or support | equilibrium check |
| Answer changes per mesh | not converged | refine the quantity of interest |
| Shell modelled as solid wastefully | wrong element type | choose per geometry |
| Units mixed | mm and MPa | convert to a consistent set |

# 8. Real-world examples

A 1 m bar, 100 mm², 200 GPa, 1000 N:

```
u = FL/(AE) = 1000 × 1 / (1e-4 × 200e9) = 5e-5 m
σ = F/A = 10 MPa
```

The 1D solver reproduces this exactly for 1, 2, 4 or 16 elements, because the
shape function is exact for a uniform bar. That is what a verification case buys:
when the model is later wrong, you know it is the model, not the solver.

## The singularity trap

A re-entrant corner has infinite theoretical stress. Refining the mesh raises the
peak without bound. The useful output is the nominal stress plus a stress
concentration factor from a handbook, or a fatigue assessment that accounts for
the notch — not the largest number the solver can produce.

# 9. Safety and reliability considerations

- An unverified model is a hypothesis with a colour plot.
- Boundary conditions are assumptions; wrong supports give confident nonsense.
- Fatigue lives depend on stress range and surface, not a single peak.
- Keep the model, mesh and version with the result so it can be reviewed.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a bar, the learner reproduces the exact solution and checks equilibrium.
- A mesh study shows convergence for the quantity of interest.

# 11. Sources and attribution

- Cook et al., *Concepts and Applications of Finite Element Analysis* — formulation.
- Zienkiewicz & Taylor, *The Finite Element Method* — the reference text.
- `mech.materials-mechanics` — stress and failure criteria.
- `simulation-practice` — convergence and verification discipline.

# 12. Competency requirements for progression

- **L1:** explain discretisation, run a verified case.
- **L2:** build, verify, converge and interpret a model.
- **L3:** nonlinear, contact and dynamics.
- **L4:** new formulations or validated methods.
