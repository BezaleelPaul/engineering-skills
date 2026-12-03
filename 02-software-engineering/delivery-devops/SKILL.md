---
name: delivery-devops
description: Ship changes repeatably and reversibly - CI pipeline review, pinned actions, secret handling, protected deploys, caching and rollback, with a runnable workflow linter. Use when writing a CI workflow, reviewing a deploy pipeline, fixing a slow or flaky build, or before giving a job deployment rights.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Delivery is a chain of trust and speed: a change is only useful when it can reach
production safely and be undone. This skill makes the pipeline's assumptions
explicit and checks the mechanical risks before they ship.

Taxonomy subdomain: `se.delivery-devops` (prerequisites `se.testing`,
`se.version-control`).

# 2. Prerequisite knowledge

- Git branching and review (`se.version-control`)
- Test suites and what they prove (`se.testing`)
- Build artifacts, environments and secrets
- Basic shell and container concepts

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build reproducibly, run tests in CI, deploy with a rollback |
| 2 Intermediate | Automate build/test/deploy, pin dependencies, protect deploys, measure lead time |
| 3 Advanced | Progressive delivery, SLOs, capacity and failure-domain design |
| 4 Expert | Delivery platforms adopted across an organisation, with measured outcomes |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/pipeline_lint.py    GitHub Actions workflow checks (PyYAML)
tests/test_pipeline_lint.py
```

Static checks only. A green lint is not a green pipeline; the run is the evidence.

# 5. Engineering methodology

1. **One path to production.** Every change takes the same build → test → deploy
   route; manual side doors bypass the evidence.
2. **Pin everything** (actions, base images, dependencies) to immutable versions.
3. **Secrets come from the platform**, never from plaintext env or `echo`.
4. **Protect deploys with an environment** and required review for production.
5. **Make rollback a button**, not an incident procedure.
6. **Measure**: lead time, change failure rate, recovery time.

# 6. Practical implementation procedures

1. Lint the workflow:

   ```sh
   python3 tools/pipeline_lint.py .github/workflows/ci.yml --strict
   ```

2. Fix errors: no test step, plaintext secret, missing jobs.
3. Fix warnings: unpinned actions, missing timeouts, unprotected deploy.
4. Ensure caching is keyed on the lockfile, not a constant.
5. Confirm the deploy job has `environment: production` and a rollback command.
6. Run the pipeline on a trivial change and time it.
7. Record the four delivery metrics after a month of use.

**Acceptance:** `--strict` clean, deploy protected, rollback exercised at least
once, pipeline under the agreed time budget.

**Stop condition:** a deploy job can run on a pull request from a fork with
secrets — stop and fix the trigger/permissions first.
**Rollback:** the pipeline must be able to redeploy the previous artifact; if it
cannot, that is the first fix.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| CI slow on every run | no dependency cache | cache keyed on lockfile hash |
| Works locally, fails in CI | implicit environment | pin tool versions, set env |
| Deploy succeeded, nothing changed | stale artifact | build once, promote the same artifact |
| Fork PR has secrets | `pull_request_target` + checkout | use `pull_request` or isolate |
| Action compromised | tag `@v4` moved | pin to commit SHA |
| Rollback takes hours | no previous artifact | keep N deployable versions |

# 8. Real-world examples

```sh
python3 tools/pipeline_lint.py ci.yml --strict
# errors=1 warnings=3
#   error   jobs.test.steps[1].env.API_TOKEN  plaintext secret in workflow env
#   warning jobs.test                        no timeout-minutes
#   warning jobs.test.steps[0]               action not pinned to a SHA
#   warning jobs.deploy.steps[0]             deploy step without a protected environment
```

Each maps to a concrete change: `${{ secrets.API_TOKEN }}`, `timeout-minutes`,
a full SHA, and `environment: production` with a reviewer.

# 9. Safety and reliability considerations

- Never echo secrets, even masked ones; logs are copied into tickets and chats.
- Deployment credentials should be short-lived and scoped to one environment.
- A rollback that requires the same broken pipeline is not a rollback.
- Protect the default branch and the deploy environment; policy beats discipline.
- Keep build artifacts immutable and addressable by digest.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a workflow, the learner reaches `--strict` clean and states the rollback
  path.
- A trivial change flows through the pipeline within the budget, and the previous
  artifact can be redeployed.

# 11. Sources and attribution

- Forsgren, Humble & Kim, *Accelerate* — delivery metrics and practices.
- Google SRE Workbook — release engineering and error budgets.
- GitHub Actions documentation — workflow semantics and security hardening.

# 12. Competency requirements for progression

- **L1:** a working pipeline with tests and a manual rollback.
- **L2:** automated, pinned, protected delivery with measured lead time.
- **L3:** progressive delivery and SLO-driven operations.
- **L4:** platform practices with measured organisational outcomes.
