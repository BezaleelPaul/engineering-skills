---
name: certification
description: Build the evidence an airworthiness authority accepts - certification basis, means of compliance, development assurance, demonstration testing and continued airworthiness, with a runnable calculator. Use when a design needs approval, when a reliability claim has no test behind it, or when a change invalidates the evidence.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Certification is a claim plus evidence, judged against a published basis. This skill
frames the evidence and computes the demonstration a reliability target requires.

Taxonomy subdomain: `aero.certification` (prerequisite `aero.avionics`).

# 2. Prerequisite knowledge

- Airworthiness regulations and standards
- Means of compliance
- Development assurance
- Reliability demonstration

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain a certification basis and a means of compliance |
| 2 Intermediate | Build a compliance matrix; plan demonstration; quantify reliability |
| 3 Advanced | Lead a certification programme; manage changes |
| 4 Expert | New means of compliance or standards with authority acceptance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/certify.py    demonstration hours, fleet failure rate
tests/test_certify.py
```

Statistics and arithmetic. The compliance matrix, the tests and the reviews are the
programme; the tool quantifies the reliability demonstration.

# 5. Engineering methodology

1. **Define the certification basis**: the regulations and standards that apply.
2. **Map each requirement** to a means of compliance: analysis, test, inspection or
   similarity.
3. **Allocate assurance levels** to functions and items.
4. **Plan the evidence** before the design is frozen.
5. **Demonstrate statistically** where the requirement is a rate.
6. **Manage change**: any change re-opens the affected evidence.

# 6. Practical implementation procedures

1. Compute the demonstration for a target rate:

   ```sh
   python3 tools/certify.py demo --rate 1e-6 --confidence 0.95
   # 2.996e+06 hours for 1.0e-06 at 95%
   ```

2. Compare fleet data with the target:

   ```sh
   python3 tools/certify.py fleet --failures 2 --hours 1000000 --target 1e-5
   # observed 2.00e-06  target 1.00e-05  meets
   ```

3. Three million hours for a 10⁻⁶ rate is the arithmetic of zero-failure
   demonstration; the programme decides whether to run it or use analysis.
4. Build the compliance matrix with one row per requirement.
5. Record the reviewer and the evidence location.
6. Re-open the matrix on every change.

**Acceptance:** basis defined, matrix complete, evidence planned and tracked,
reliability demonstrated or analysed.

**Stop condition:** a requirement has no acceptable means of compliance — stop and
agree a special condition with the authority. **Rollback:** keep the last approved
configuration and evidence set.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Evidence after the fact | process started late | plan with the design |
| Matrix incomplete | requirements not traced | one row per requirement |
| Reliability claim untested | no demonstration | hours or analysis agreed |
| Change bypasses review | no change control | re-open the matrix |
| Similarity overused | unproven equivalence | test the difference |
| Authority rejects | means not agreed | engage early |

# 8. Real-world examples

A 10⁻⁶ per hour target with zero failures and 95% confidence needs about 3 million
hours — 342 years of one unit, which is why fleets, accelerated tests or analysis
are used. The number is the honest price of the claim.

A fleet with 2 failures in 10⁶ hours has an observed rate of 2×10⁻⁶ against a 10⁻⁵
target: it meets, with a factor of five. The confidence interval still matters; a
point estimate from two events is not a guarantee.

# 9. Safety and reliability considerations

- The certification basis is the safety contract; ambiguity is resolved early.
- Independence in review and test is part of the evidence.
- Continued airworthiness (inspections, airworthiness directives) is a lifecycle
  obligation.
- A change to a certified item is a new certification activity.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given requirements, the learner builds a compliance matrix with means.
- The authority accepts the evidence package.

# 11. Sources and attribution

- FAA/EASA certification regulations (CS/FAR 23/25/27/29).
- ARP4754A and DO-178C — development assurance.
- `aero.avionics` — the systems and software.
- `res.statistics` — reliability demonstration.

# 12. Competency requirements for progression

- **L1:** basis and means.
- **L2:** matrix, demonstration, reliability.
- **L3:** programme leadership and change.
- **L4:** new means with authority acceptance.
