---
subdomain: ai.agents
division: '03'
division_title: AI and Machine Learning
title: Agents and Tool Use
status: scaffold
prerequisites:
- ai.nlp-llms
- se.testing
sources:
- name: 'ReAct: Synergizing Reasoning and Acting in Language Models'
  kind: paper
- name: Anthropic, Building effective agents
  kind: article
  url: https://www.anthropic.com/research/building-effective-agents
---

# Agents and Tool Use (`ai.agents`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain the loop of observation, reasoning, action and verification, and run a tool-calling agent with bounded steps.
- **L2 Intermediate** — Design tool schemas, context management and retries, and evaluate task success rate rather than response quality in isolation.
- **L3 Advanced** — Design multi-step autonomous systems with sandboxing, budgets, memory and independent verification gates; measure cost per successful task.
- **L4 Expert** — Define new agent architectures or evaluation methods whose gains survive adversarial and production conditions.

## Prerequisites

- `ai.nlp-llms`
- `se.testing`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `03-ai-machine-learning/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ai.agents]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- ReAct: Synergizing Reasoning and Acting in Language Models (paper)
- Anthropic, Building effective agents (article) — https://www.anthropic.com/research/building-effective-agents

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
