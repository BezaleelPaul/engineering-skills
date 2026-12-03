# Authoring checklist (Standard v1)

Use before opening a pull request for a new skill.

## Identity
- [ ] Directory name is lowercase kebab-case and matches `name`
- [ ] `description` states capability **and** when to use it
- [ ] `origin` set

## Structure
- [ ] All 12 sections present and substantive
- [ ] All 7 required directories exist
- [ ] `metadata.yaml` complete (name, version, level, division, status, license, taxonomy_refs, sources, last_reviewed)
- [ ] `validated_by` points at a real tool when status is active

## Substance
- [ ] Level chosen from evidence, not ambition
- [ ] Prerequisites listed (map to taxonomy ids where possible)
- [ ] Procedure has numbered, observable steps
- [ ] Acceptance check is a command or measurement, not an opinion
- [ ] At least one failure mode per 2 procedure steps
- [ ] Safety: blast radius, stop condition, rollback

## Verification
- [ ] `tools/validate_skill.py` exits 0
- [ ] `tools/score_skill.py` exits 0 or the deviations are documented
- [ ] `tools/check_sources.py` exits 0
- [ ] `tests/` fails when the core step is broken (mutation check)
- [ ] An independent reader can reproduce the example without asking questions

## Repository hygiene
- [ ] `python3 scripts/generate.py --check` passes
- [ ] `python3 scripts/validate_repo.py` passes
- [ ] No secrets, personal data or unlicensed copied material
- [ ] `benchmarks/protocol.md` says `unbenchmarked` if no measurement exists yet
