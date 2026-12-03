---
name: mlops
description: Operate a model in production - versioning data/code/model together, CI gates on held-out metrics, canary and shadow rollout, drift monitoring with PSI, and rollback, with a runnable drift calculator. Use when a model degrades after launch, when deciding whether a retrain is justified, or when a deploy needs a gate rather than a demo.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A model is a dependency with a decaying input distribution. MLOps is the set of
practices that make its version, its evaluation and its rollback explicit. This
skill connects the training artifact to the running service.

Taxonomy subdomain: `ai.mlops` (prerequisites `ai.classical-ml`,
`se.delivery-devops`).

# 2. Prerequisite knowledge

- Model training and evaluation
- Containers, CI/CD and infrastructure as code
- Metrics, logging and alerting
- Statistics of distribution shift

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Package a model and serve it reproducibly |
| 2 Intermediate | Version and gate a deploy; monitor drift; roll back |
| 3 Advanced | Feature stores, online evaluation, retraining policy |
| 4 Expert | Platforms or practices adopted across teams |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/drift.py    Population Stability Index between reference and live bins
tests/test_drift.py
```

PSI on binned features or predictions. It does not replace a full drift suite
(KS, chi-square, concept drift on labels); it is the cheap first check.

# 5. Engineering methodology

1. **Version everything together**: data snapshot, preprocessing, code, model,
   metrics.
2. **Gate the deploy** on a held-out metric and a latency budget.
3. **Roll out gradually**: shadow, then canary, then full.
4. **Monitor inputs and outputs**, not just uptime.
5. **Define the rollback trigger** before launch, not after.
6. **Retrain on evidence**, not on a calendar alone.

# 6. Practical implementation procedures

1. Write the model card: data window, metric, known limits.
2. Gate in CI:

   ```
   evaluate → compare to production baseline → build image → deploy canary
   ```

3. Monitor drift on the top features and the prediction distribution:

   ```sh
   python3 tools/drift.py psi --expected "0.25,0.25,0.25,0.25" \
     --actual "0.4,0.2,0.2,0.2"
   # PSI 0.1040  monitor
   ```

4. Alert on the band, not on a raw value: stable <0.10, monitor 0.10–0.25, drift
   >0.25.
5. Shadow the candidate on live traffic; compare predictions and latency.
6. Canary a small share; roll back automatically on the trigger.

**Acceptance:** versioned artifact, gated metrics, drift dashboard, tested
rollback.

**Stop condition:** the candidate is better on the benchmark but worse on live
traffic — stop the rollout. **Rollback:** redeploy the previous version by tag;
never rebuild it.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Cannot reproduce a model | data/code not versioned | pin all three |
| Degrades after months | input drift | monitor PSI, retrain on recent data |
| Deploy passes, traffic fails | benchmark ≠ production | shadow/canary |
| Rollback rebuilds | no artifact tag | store immutable artifacts |
| Retrain every week | calendar-driven | trigger on drift/performance |
| Latency regression | not gated | add a latency budget to CI |
| Label leak | target in features | audit the pipeline |

# 8. Real-world examples

A feature distribution shifts from equal quarters to 40/20/20/20:

```
PSI 0.1040 → monitor
```

Nothing has broken yet, but the input has moved. At 0.25 or above the model is in
a distribution it was not trained for and the retrain is justified. The value of
PSI is that it fires before accuracy does — labels arrive late, inputs arrive now.

## Rollout

A candidate with +2% offline accuracy goes to 5% of traffic for a day. If the
conversion metric or latency moves outside the pre-registered band, the deploy is
reverted by tag. That decision is made before the launch, which is what makes it a
gate rather than an argument.

# 9. Safety and reliability considerations

- A model with no rollback is a one-way deploy.
- Drift monitors need a baseline; keep the reference snapshot.
- Feedback loops can poison training data; log provenance.
- Privacy and retention apply to prediction logs as much as to raw data.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a deploy, the learner states the gate, the rollout stage and the rollback.
- A drift alert is demonstrated on a shifted distribution.

# 11. Sources and attribution

- Sculley et al., *Hidden Technical Debt in Machine Learning Systems* — operational risk.
- Google, *ML Test Score* — production readiness checks.
- `se.delivery-devops` — CI/CD and deployment mechanics.
- `ai.classical-ml` — the metrics being gated.

# 12. Competency requirements for progression

- **L1:** package and serve reproducibly.
- **L2:** version, gate, monitor drift, roll back.
- **L3:** feature stores and retraining policy.
- **L4:** platforms adopted across teams.
