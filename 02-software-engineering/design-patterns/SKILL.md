---
name: design-patterns
description: Keep code changeable by measuring complexity instead of decorating it - cyclomatic and function-length budgets, branch audits, and patterns introduced only where a measured pressure exists. Use when a function is hard to test or read, when tempted to add an abstraction "for later", or when complexity grows faster than features.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Design quality is the cost of the next change. This skill makes that cost
visible with a complexity gate and gives a disciplined way to reduce it without
adding ceremony.

Taxonomy subdomain: `se.design-patterns` (prerequisite `se.architecture`).

# 2. Prerequisite knowledge

- Functions, control flow, branching
- Unit tests as a refactoring safety net (`se.testing`)
- Interfaces and composition
- The difference between essential and accidental complexity

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write small functions with clear names and single responsibility |
| 2 Intermediate | Measure complexity, refactor behind tests, justify each abstraction |
| 3 Advanced | Set and defend design standards across a team; evolve extension points |
| 4 Expert | Develop design techniques shown to reduce defect and change cost |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/complexity.py     cyclomatic complexity and function length
tests/test_complexity.py
```

Complexity is a heuristic. A 15-branch state machine can be the clearest possible
implementation; the number is a prompt to look, not a verdict.

# 5. Engineering methodology

1. **Measure before refactoring.** "This feels complex" is not a finding.
2. **Prefer deletion.** The best abstraction is often a removed branch.
3. **Introduce a pattern only when it removes a pressure you can name** —
   repeated conditional construction, duplicated flow, or a variation point
   that already exists twice.
4. **Refactor in small, behaviour-preserving steps** with tests green at each
   step.
5. **Re-measure** and record the before/after.

# 6. Practical implementation procedures

1. Run the gate on the package:

   ```sh
   python3 tools/complexity.py scan src --max 10 --max-lines 60
   ```

2. For each finding, classify the complexity as essential (inherent to the
   domain) or accidental (structure you chose).
3. Pick one accidental case. Write/extend tests that pin the current behaviour.
4. Refactor: extract a function, replace a flag with two functions, or replace a
   branching chain with a table.
5. Re-run tests and the gate; record the numbers in the pull request.
6. If two call sites already need the same variation, then introduce the
   pattern (strategy, factory, adapter) — not before.

**Acceptance:** the touched functions fall under budget, tests pass unchanged,
and the PR states the measured reduction.

**Stop condition:** refactoring requires changing public behaviour — stop and
split the change. **Rollback:** revert the refactor commit; tests should be
untouched by it.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| `if type == "a"` repeated 8 times | missing polymorphism or table | introduce one variation point |
| Abstract factory for one implementation | speculation | delete it; add when a second case exists |
| Complexity gate gamed with `# noqa` | metric treated as target | review the exception in the PR |
| Refactor breaks behaviour | tests too weak | strengthen tests before moving code |
| "Clean" code that is longer | abstraction overhead | prefer the simpler, shallower version |
| Deep inheritance for reuse | inheritance used for composition | compose or extract functions |

# 8. Real-world examples

A pricing function that grew to 12 branches:

```sh
python3 tools/complexity.py scan billing --max 10
# billing/pricing.py:14: price -> complexity 12 > 10
```

Replace the tier chain with a table of `(predicate, rate)` rows; the function
drops to 3 and the rules become data. A test per row replaces a test per branch.

# 9. Safety and reliability considerations

- Never refactor and change behaviour in the same commit.
- Keep the test suite green between steps; a large refactor with red tests is
  not reviewable.
- Complexity budgets are per-team agreements, not universal truths; publish the
  number and the exceptions.
- Do not introduce a pattern to satisfy a reviewer's taste; name the pressure.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- The learner reduces a flagged function below budget with unchanged tests.
- A reviewer can see before/after complexity in the PR.

# 11. Sources and attribution

- Fowler, *Refactoring* (2nd ed.) — behaviour-preserving transformations.
- Ousterhout, *A Philosophy of Software Design* — deep modules vs shallow
  abstraction.
- McCabe, *A Complexity Measure* — the original cyclomatic metric.
- ESR taxonomy: `se.design-patterns`, prerequisite `se.architecture`.

# 12. Competency requirements for progression

- **L1:** small functions, clear names, no duplicated branches.
- **L2:** measure, refactor safely, justify abstractions.
- **L3:** set standards and extension points across a team.
- **L4:** contribute design techniques with measured impact.
