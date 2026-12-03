# ESR Skill Specification — Standard v1

Normative. A skill that violates a MUST fails CI.

## 1. Identity

- Directory: `<division>/<skill-name>/`
- `SKILL.md` front matter:
  - `name` (MUST equal the directory name, lowercase kebab-case)
  - `description` (MUST be ≥ 40 chars, state capability **and** activation trigger)
  - `origin` (SHOULD name the source collection)

## 2. Directory layout (MUST)

```
SKILL.md  metadata.yaml
fundamentals/  procedures/  examples/  tools/  references/  tests/  benchmarks/
```

## 3. Required sections (MUST, numbered, non-empty)

1. Definition and objectives
2. Prerequisite knowledge
3. Level classification
4. Tools and dependencies
5. Engineering methodology
6. Practical implementation procedures
7. Common mistakes and debugging
8. Real-world examples
9. Safety and reliability considerations
10. Assessment and validation
11. Sources and attribution
12. Competency requirements for progression

## 4. metadata.yaml (MUST)

| Key | Type | Rule |
|---|---|---|
| `name` | string | equals directory |
| `version` | semver | bump on behavioural change |
| `level` | 1–4 | lowest level the evidence proves |
| `division` | string | taxonomy division directory |
| `status` | enum | `draft` \| `active` \| `deprecated` |
| `license` | SPDX | content licence (default CC-BY-4.0) |
| `taxonomy_refs` | list | subdomain ids from the taxonomy |
| `sources` | list | ≥ 2, each with `name`, `kind`, `license` |
| `validated_by` | path | required when `status: active` |
| `last_reviewed` | date | ≤ 12 months old when `active` |

## 5. Evidence by level (MUST)

| Level | Minimum evidence |
|---|---|
| 1 | worked example + assessment questions |
| 2 | repeatable procedure + acceptance check |
| 3 | measured before/after + decision record |
| 4 | novel artifact + independent review + replication |

## 6. Procedures (MUST)

- Numbered steps.
- Each step has an observable result.
- An explicit acceptance check.
- A stop condition and rollback for anything destructive.

## 7. Tests (MUST)

At least one executable check under `tests/` that fails when the core step is
removed or wrong. A test that passes unconditionally is a defect.

## 8. Attribution (MUST)

`check_sources.py` must exit 0. Repository sources include the commit SHA.
Verbatim excerpts require a licence-compatible marker.

## 9. Deprecation (MUST)

`status: deprecated` plus a `supersedes`/`superseded_by` pointer. Never delete a
skill that others may reference.
