---
subdomain: ai.nlp-llms
division: '03'
division_title: AI and Machine Learning
title: NLP and Large Language Models
status: scaffold
prerequisites:
- ai.deep-learning
sources:
- name: Attention Is All You Need (Vaswani et al.)
  kind: paper
- name: Hugging Face Transformers documentation
  kind: documentation
  url: https://huggingface.co/docs/transformers
---

# NLP and Large Language Models (`ai.nlp-llms`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain tokenisation, embeddings, attention and next-token prediction, and call a hosted or local model safely.
- **L2 Intermediate** — Fine-tune or prompt a model for a task, build retrieval augmentation, and evaluate outputs with task-specific metrics and human review.
- **L3 Advanced** — Design training/fine-tuning pipelines (LoRA, preference optimisation), control hallucination and cost, and evaluate robustness and safety.
- **L4 Expert** — Advance the field through new objectives, architectures, evaluation methods or interpretability results that replicate.

## Prerequisites

- `ai.deep-learning`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `03-ai-machine-learning/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ai.nlp-llms]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Attention Is All You Need (Vaswani et al.) (paper)
- Hugging Face Transformers documentation (documentation) — https://huggingface.co/docs/transformers

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
