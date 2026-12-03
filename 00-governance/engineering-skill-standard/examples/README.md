# Minimal valid skill

The smallest honest skill still needs all four of: a procedure, a check, a
source, and a stated level. Below is the shape; see
`00-governance/engineering-taxonomy/` for a filled example.

```
my-skill/
├── SKILL.md
├── metadata.yaml
├── fundamentals/README.md
├── procedures/procedure.md      # 5 numbered steps + acceptance + stop condition
├── examples/example.md          # one complete run
├── tools/                       # optional scripts
├── references/README.md         # sources and standards used
├── tests/test_acceptance.py     # fails if the step is wrong
└── benchmarks/protocol.md       # baseline vs treatment, or "unbenchmarked"
```

`SKILL.md` front matter:

```yaml
---
name: my-skill
description: What it enables and exactly when to activate it (40+ characters).
origin: Engineering-Intelligence/engineering-skills
---
```

`metadata.yaml`:

```yaml
name: my-skill
version: 0.1.0
level: 1
division: 07-electronics-engineering
status: draft
license: CC-BY-4.0
taxonomy_refs: [el.pcb-design]
sources:
  - name: "IPC-2221 — Generic Standard on Printed Board Design"
    kind: standard
    license: unknown
validated_by: 00-governance/engineering-skill-standard/tools/validate_skill.py
last_reviewed: 2026-12-03
```

A draft may be incomplete; an `active` skill may not.
