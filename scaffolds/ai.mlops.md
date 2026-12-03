---
subdomain: ai.mlops
division: '03'
division_title: AI and Machine Learning
title: MLOps and Model Operations
status: scaffold
prerequisites:
- ai.classical-ml
- se.delivery-devops
sources:
- name: Designing Machine Learning Systems (Huyen)
  kind: textbook
- name: MLflow documentation
  kind: documentation
  url: https://mlflow.org/docs/latest/index.html
---

# MLOps and Model Operations (`ai.mlops`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Version data and code, log experiments, and serve a trained model behind a health-checked endpoint.
- **L2 Intermediate** — Build reproducible training pipelines, model registries and monitored deployments with drift detection.
- **L3 Advanced** — Design retraining, evaluation gates and rollback for production models, and control inference cost and latency under load.
- **L4 Expert** — Define platform practices or tooling that measurably improve reliability and iteration speed across model teams.

## Prerequisites

- `ai.classical-ml`
- `se.delivery-devops`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `03-ai-machine-learning/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ai.mlops]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Designing Machine Learning Systems (Huyen) (textbook)
- MLflow documentation (documentation) — https://mlflow.org/docs/latest/index.html

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
