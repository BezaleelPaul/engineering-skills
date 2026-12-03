---
name: simulation-practice
description: Know whether a simulation result is trustworthy - grid and time-step convergence, observed order, Richardson extrapolation and a GCI-style uncertainty, with a runnable convergence analyser. Use when a solver's output changes with resolution, when reporting a simulated number, or before comparing simulation with experiment.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A simulation produces a number, not an answer. This skill establishes that the
number is *converged* (discretisation error is bounded) before anyone acts on it.

Taxonomy subdomain: `tool.simulation` (prerequisite `res.statistics`).

# 2. Prerequisite knowledge

- Discretisation: mesh size, time step, iteration tolerance
- Taylor-series error behaviour and order of accuracy
- Verification vs validation (code correct vs model right)
- Basic uncertainty reporting

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Run a solver and recognise a resolution-dependent result |
| 2 Intermediate | Perform a three-grid study, estimate order, report GCI |
| 3 Advanced | Design verification campaigns, separate numerical from model error |
| 4 Expert | Develop verification methods or standards adopted in a domain |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/convergence.py    observed order, Richardson extrapolation, GCI
tests/test_convergence.py
```

Requires three or more solutions on a uniformly refined grid (ratio ≥ 1.1,
constant to 1%). Non-uniform refinement is rejected rather than approximated.

# 5. Engineering methodology

1. **Verify the code first**: a known solution or manufactured case.
2. **Refine systematically** by a constant ratio (2× is typical).
3. **Estimate the observed order**; compare with the scheme's theoretical order.
4. **Extrapolate** to zero step size and report the GCI as uncertainty.
5. **Validate separately** against experiment; convergence is not correctness.

# 6. Practical implementation procedures

1. Choose three grids/time steps, coarse to fine, uniform ratio.
2. Run the same case and record one scalar of interest.
3. Analyse:

   ```sh
   python3 tools/convergence.py fit --h 0.1,0.05,0.025 \
       --value 2.03,2.0075,2.001875
   # observed order p = 2.0
   # extrapolated 2
   # GCI (Fs=1.25) 0.1171%
   ```

4. Compare `p` with the scheme's expected order. A large gap means the grid is
   not in the asymptotic range, or there is a bug.
5. Report the extrapolated value with the GCI, and the grids used.
6. For validation, compare with experiment using `res.statistics`.

**Acceptance:** observed order within ~20% of theory, GCI stated, all grids and
the scalar recorded.

**Stop condition:** order negative or GCI not shrinking — stop; the solution is
not converging and a finer grid will not fix the model. **Rollback:** never
report the fine-grid value as "converged" without the study; keep the raw runs.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Order far below theory | grids outside asymptotic range | refine further, check boundary conditions |
| Order above theory | superconvergence at a point | use an integral quantity, not a point value |
| GCI grows with refinement | divergence/instability | fix the solver before reporting |
| Results "converged" at one grid | single run | three-grid minimum |
| Same number with different physics | compensating errors | verification cases with known answers |
| Validation disagreement blamed on model | unresolved discretisation | report GCI first |

# 8. Real-world examples

A second-order solver with `f(h) = 2 + 3h²`:

```sh
python3 tools/convergence.py fit --h 0.1,0.05,0.025 --value 2.03,2.0075,2.001875
# p = 2.0, extrapolated 2, GCI 0.1171%
```

The observed order matches theory, the extrapolation recovers the exact value,
and the uncertainty is 0.12%. A report saying "2.0019" without this study claims
precision it has not earned.

# 9. Safety and reliability considerations

- A converged wrong model is still wrong; validation is a separate gate.
- Report the quantity, grids and order together; a bare number is not reproducible.
- Do not tune the grid until the answer matches expectation; that is fitting.
- Safety-critical results need an independent verification case.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given three runs, the learner produces order, extrapolated value and GCI, and
  identifies whether the asymptotic range is reached.
- A reviewer can reproduce every number from the inputs.

# 11. Sources and attribution

- Roache, *Verification and Validation in Computational Science and Engineering*
  — grid convergence and GCI.
- ASME V&V 10/20 — verification and validation standards.
- Python `math` documentation — the numerics used here.

# 12. Competency requirements for progression

- **L1:** recognise resolution dependence.
- **L2:** run and report a three-grid convergence study.
- **L3:** design verification campaigns and separate error sources.
- **L4:** contribute methods or standards.
