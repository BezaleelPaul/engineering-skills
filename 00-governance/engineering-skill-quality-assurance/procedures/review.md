# Review procedure

Run this for every skill before it becomes `active`. Time-box: 45 minutes for a
level-1/2 skill, 2 hours for level 3, a day for level 4.

## Pass 1 — mechanical (10 min)

```sh
python3 00-governance/engineering-skill-standard/tools/validate_skill.py <skill>
python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <skill>
python3 00-governance/engineering-attribution/tools/check_sources.py <skill>
```

Record the three outputs verbatim. Do not fix anything yet.

## Pass 2 — read as a stranger (15 min)

- Read section 2; does it name everything you needed?
- Follow the procedure using only the skill. Every question you had is a defect,
  not your failure.
- Check that each step has an observable result.
- Check the acceptance check is falsifiable.

## Pass 3 — execute (15 min)

- Run the example in a clean environment.
- Run the acceptance test; it must pass.
- Break the core step; the test must fail. If not, the test is decorative.

## Pass 4 — judgement (5 min)

- Does the level match the evidence? Downgrade if unsure.
- Safety: blast radius, stop condition, rollback.
- Attribution: is any source unlicensed or unused?
- Value: would this change what a competent engineer does?

## Verdict

Write `references/reviews/<skill>-<date>.md`:

```md
# Review: <skill> <version>
Reviewer: <name>
Environment: <os, versions>
Score: NN/100  Gates: pass/fail per gate
Deviations: ...
Mutation check: pass/fail
Level verdict: <level> because <evidence>
Verdict: active | draft | rejected
One improvement: ...
```

Commit the review with the skill. A skill without a review stays `draft`.
