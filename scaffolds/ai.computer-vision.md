---
subdomain: ai.computer-vision
division: '03'
division_title: AI and Machine Learning
title: Computer Vision
status: scaffold
prerequisites:
- ai.deep-learning
sources:
- name: Deep Learning for Vision Systems (Elgendy)
  kind: textbook
- name: torchvision reference examples
  kind: repository
  url: https://github.com/pytorch/vision
---

# Computer Vision (`ai.computer-vision`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Load and preprocess images, train a small classifier, and explain convolution, pooling and augmentation.
- **L2 Intermediate** — Build detection/segmentation pipelines with transfer learning, handle domain shift, and evaluate with the correct IoU/mAP metrics.
- **L3 Advanced** — Design real-time or embedded vision systems under latency/power budgets, and diagnose failure modes with slice analysis.
- **L4 Expert** — Create new architectures, self-supervised objectives or evaluation benchmarks that are adopted by others.

## Prerequisites

- `ai.deep-learning`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `03-ai-machine-learning/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ai.computer-vision]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Deep Learning for Vision Systems (Elgendy) (textbook)
- torchvision reference examples (repository) — https://github.com/pytorch/vision

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
