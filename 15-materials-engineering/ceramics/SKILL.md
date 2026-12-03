---
name: ceramics
description: Design with brittle materials without pretending they are ductile - Weibull strength statistics, size effects, proof testing, thermal shock resistance and processing defects, with a runnable reliability calculator. Use when a ceramic part is specified by average strength, when a thermal cycle cracks it, or when a safety factor from metals is applied to a brittle material.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Ceramics do not yield; they fail from the largest flaw. That makes strength a
statistical quantity and design a reliability problem. This skill computes the
probability and the temperature shock a part can survive.

Taxonomy subdomain: `mat.ceramics` (prerequisite `mat.phase-thermodynamics`).

# 2. Prerequisite knowledge

- Elastic stress and stress concentration
- Fracture mechanics and flaw size
- Weibull statistics
- Thermal expansion and thermal stress

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain brittle failure and why average strength is misleading |
| 2 Intermediate | Weibull probability, size effect, thermal shock, proof test |
| 3 Advanced | Reliability design, NDE, joining and coating systems |
| 4 Expert | New ceramics or toughening methods with measured reliability |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/ceramic.py    Weibull Pf, strength for reliability, thermal shock parameter
tests/test_ceramic.py
```

Two-parameter Weibull and the standard thermal-shock parameter. Real parts have
multiaxial stress, subcritical crack growth and proof-test effects; the tool
establishes the order of magnitude and the size trend.

# 5. Engineering methodology

1. **Never design from mean strength.** Use a distribution and a target reliability.
2. **Account for size**: a larger volume has a higher probability of a large flaw.
3. **Design for compression or uniform tension**, not bending where avoidable.
4. **Check thermal shock** separately; it often sets the limit.
5. **Proof test** where the consequence justifies it, and understand what it screens.

# 6. Practical implementation procedures

1. Compute failure probability:

   ```sh
   python3 tools/ceramic.py pf --stress 300 --sigma0 400 --m 10
   # Pf 0.0548  reliability 0.9452
   ```

2. Solve for the stress that meets a reliability target:

   ```sh
   python3 tools/ceramic.py strength --reliability 0.99 --sigma0 400 --m 10
   # required stress 311.3 for R=0.990
   ```

3. Check thermal shock:

   ```sh
   python3 tools/ceramic.py thermal-shock --strength 300e6 --poisson 0.22 \
     --e 300e9 --alpha 8e-6
   # thermal shock parameter 97.5 K
   ```

4. Apply the size correction: `σ_2 = σ_1 (V_1/V_2)^(1/m)`.
5. Choose proof-test stress above the service stress, and accept the yield loss.
6. Inspect for the critical flaw size with NDE where possible.

**Acceptance:** reliability target stated, Weibull parameters sourced, size and
thermal shock checked, proof test or NDE specified.

**Stop condition:** the required reliability needs a flaw size below the detection
limit — stop and change material or design. **Rollback:** keep the previous design
until the reliability is demonstrated.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Part fails far below mean strength | flaw population | Weibull, not mean |
| Small test coupons pass, big part fails | size effect | volume correction |
| Cracks on cool-down | thermal shock | lower ΔT, thinner, tougher grade |
| Safety factor from steel | no plastic redistribution | reliability target |
| Proof test passed, service failed | proof stress below service or slow crack growth | raise proof, account for growth |
| Failure at a hole or corner | stress concentration | radius, avoid tensile corners |

# 8. Real-world examples

With `σ0 = 400 MPa` and `m = 10`, a 300 MPa stress gives `Pf = 5.5%`. That is not
a safe part. To reach 99% reliability the allowable stress is 311 MPa, only
slightly higher in this example — Weibull's steep modulus means the curve is
unforgiving: a small stress increase moves the probability a lot.

A material with thermal-shock parameter 97.5 K survives a quench of about that
order; a 150 K quench will crack it regardless of how strong it is in a slow test.
Thermal shock is a separate limit, and it is often the one that fails first.

# 9. Safety and reliability considerations

- Brittle failure is sudden and gives no warning; inspection and proof testing are
  the substitutes for ductility.
- Subcritical crack growth (static fatigue) means a part can fail below the
  short-term strength after time in service.
- Thermal gradients during startup can be worse than steady state.
- Keep the Weibull data with the batch; strength varies by process.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a target reliability, the learner computes the allowable stress and the
  size correction.
- A thermal shock test confirms the predicted limit.

# 11. Sources and attribution

- Callister & Rethwisch, *Materials Science and Engineering* — ceramics.
- Munz & Fett, *Ceramics: Mechanical Properties, Failure Behaviour, Materials Selection*.
- ASTM C1239 — Weibull parameters for advanced ceramics.
- `mat.mechanical-behavior` — fracture mechanics.

# 12. Competency requirements for progression

- **L1:** brittle failure and why mean strength misleads.
- **L2:** Weibull, size effect, thermal shock, proof test.
- **L3:** reliability design and NDE.
- **L4:** new ceramics or toughening with measured reliability.
