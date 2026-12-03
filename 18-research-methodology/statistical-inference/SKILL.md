---
name: statistical-inference
description: Power analysis, sample sizing and defensible reporting for an inferential comparison - choose the test from the data type, compute sample size or minimum detectable effect before collecting, and state uncertainty instead of a bare p-value. Use when planning an A/B test, reporting an experiment, reviewing a significance claim, or deciding whether an observed difference is real.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Turn a question about a difference into a testable design, then report the
estimate and its uncertainty. Taxonomy subdomain: `res.statistics`.

Objectives: no test without a power calculation, no p-value without an effect
size, no conclusion that the design cannot support.

# 2. Prerequisite knowledge

- Mean, variance, standard deviation, distribution shapes
- Null vs alternative hypothesis; type I and type II error
- Confidence intervals and what "95%" refers to
- `res.experiment-design` for randomisation and confounding

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute descriptive statistics and read a confidence interval |
| 2 Intermediate | Choose the test, compute sample size, report effect size and interval |
| 3 Advanced | Handle hierarchical, sequential or causal designs; correct for multiplicity |
| 4 Expert | Develop or correct inferential methods with demonstrated impact |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/power.py          sample size, MDE, Cohen's d (normal approximation)
tests/test_power.py
```

For analysis, `scipy.stats` or `statsmodels` are acceptable; the tool here is for
design, before data exists.

# 5. Engineering methodology

1. **State the decision**, not the statistic: "ship the new pipeline if it
   reduces p95 latency" is testable; "is it faster?" is not.
2. **Choose the metric and the smallest meaningful effect** before seeing data.
3. **Size the experiment**: n from power, or the MDE at the n you can afford.
4. **Analyse once**, with the pre-registered test. Peeking changes the error rate.
5. **Report**: estimate, confidence interval, n, and the decision rule outcome.

# 6. Practical implementation procedures

1. Write the metric, the unit of randomisation, and the decision threshold.
2. Set alpha (usually 0.05) and power (usually 0.8) — and justify deviations.
3. Compute n per group:

   ```sh
   python3 tools/power.py two-proportions --p1 0.10 --p2 0.20
   ```

4. If n is fixed by traffic, compute the MDE instead and state it:

   ```sh
   python3 tools/power.py mde --p1 0.10 --n 200
   ```

5. Collect data; check for sample-ratio mismatch before analysing.
6. Compute the effect size and 95% CI with the planned test.
7. Decide by the rule, not by the p-value's proximity to 0.05.

**Acceptance:** the report states n, effect size, CI, test, and the decision,
and the CI is consistent with the decision.

**Stop condition:** if the CI includes both "no effect" and "effect large enough
to matter", the experiment is inconclusive — do not ship on it. **Rollback:**
none; the artifact is a report, and an inconclusive report is a valid result.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| p = 0.049 celebrated, p = 0.051 ignored | threshold treated as truth | report CI and effect size; the threshold is a convention |
| Significant but useless | huge n, trivial effect | pre-register the smallest meaningful effect |
| "No significant difference" = "no effect" | absence of evidence | report the CI; it bounds the effect |
| Peeking until significant | optional stopping inflates false positives | pre-register n or use a sequential design |
| Many metrics, one wins | multiplicity | correct (Bonferroni/Holm) or pre-register one primary metric |

# 8. Real-world examples

An A/B test on checkout conversion, baseline 10%, hoping for 20%:

```sh
python3 tools/power.py two-proportions --p1 0.10 --p2 0.20
# n per group: 197 (total 394)
```

With only 200 per group available, the MDE command shows the smallest detectable
lift; if that lift is smaller than the business cares about, the experiment
cannot answer the question and should not run.

# 9. Safety and reliability considerations

- Never tune the analysis after looking at the data; that is p-hacking.
- Do not report a subgroup finding without multiplicity control and a stated
  prior hypothesis.
- Protect user data: aggregate before analysis; do not export identifiers.
- An inconclusive result is a legitimate deliverable; forcing a conclusion is a
  defect.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a scenario, the learner produces a design (metric, alpha, power, n),
  a simulated result, and a report with effect size and CI.
- A reviewer can reproduce the n and the decision from the report alone.

# 11. Sources and attribution

- Casella & Berger, *Statistical Inference* — the underlying theory.
- ASA Statement on p-values (Wasserstein & Lazar) — the reporting rules used
  here (cite, do not copy).
- `statsmodels` documentation — reference implementation for the analysis side.
- Taxonomy: `res.statistics`, prerequisites `ai.math-foundations` and
  `res.experiment-design`.

# 12. Competency requirements for progression

- **L1:** describe data and interpret a CI correctly.
- **L2:** design, size, run and report a two-group comparison.
- **L3:** design sequential/hierarchical experiments and handle multiplicity.
- **L4:** contribute a method or correction that changes practice.
