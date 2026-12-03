---
subdomain: sys.containers
division: '05'
division_title: Systems Engineering
title: Containers and Orchestration
status: scaffold
prerequisites:
- sys.virtualization
- sys.linux-administration
sources:
- name: Docker documentation
  kind: documentation
  url: https://docs.docker.com/
- name: Kubernetes documentation
  kind: documentation
  url: https://kubernetes.io/docs/home/
---

# Containers and Orchestration (`sys.containers`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Build an image from a Dockerfile, run a container with volumes and ports, and read its logs.
- **L2 Intermediate** — Write minimal, reproducible multi-stage images, manage secrets and health checks, and run multi-service stacks.
- **L3 Advanced** — Design Kubernetes workloads with resource limits, autoscaling, and safe rollout; debug scheduling and networking failures.
- **L4 Expert** — Build runtime or orchestration tooling with measured improvements in density, startup or reliability.

## Prerequisites

- `sys.virtualization`
- `sys.linux-administration`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `05-systems-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [sys.containers]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Docker documentation (documentation) — https://docs.docker.com/
- Kubernetes documentation (documentation) — https://kubernetes.io/docs/home/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
