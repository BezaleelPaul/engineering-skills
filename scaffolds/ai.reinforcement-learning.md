---
subdomain: ai.reinforcement-learning
division: '03'
division_title: AI and Machine Learning
title: Reinforcement Learning
status: scaffold
prerequisites:
- ai.math-foundations
- ai.deep-learning
sources:
- name: 'Reinforcement Learning: An Introduction (Sutton, Barto)'
  kind: open-textbook
  url: http://incompleteideas.net/book/the-book-2nd.html
- name: Spinning Up in Deep RL (OpenAI)
  kind: course
  url: https://spinningup.openai.com/
---

# Reinforcement Learning (`ai.reinforcement-learning`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain states, actions, rewards, policies and value functions, and run a tabular Q-learning agent on a small environment.
- **L2 Intermediate** — Implement policy-gradient and actor-critic methods, tune exploration and reward shaping, and evaluate with multiple seeds.
- **L3 Advanced** — Design training for continuous control or sparse rewards, handle sim-to-real and distribution shift, and report variance honestly.
- **L4 Expert** — Produce new algorithms or benchmarks, or demonstrate a capability previously out of reach in a real environment.

## Prerequisites

- `ai.math-foundations`
- `ai.deep-learning`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `03-ai-machine-learning/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ai.reinforcement-learning]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Reinforcement Learning: An Introduction (Sutton, Barto) (open-textbook) — http://incompleteideas.net/book/the-book-2nd.html
- Spinning Up in Deep RL (OpenAI) (course) — https://spinningup.openai.com/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
