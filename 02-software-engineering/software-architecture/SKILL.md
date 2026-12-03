---
name: software-architecture
description: Measure and defend module boundaries - build a real dependency graph, find import cycles and god modules, and record the decision that justifies a split. Use when reviewing a growing codebase, planning a refactor, diagnosing "everything depends on utils", or checking that a layering rule actually holds.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Architecture is the set of boundaries that make future change cheap or
expensive. This skill turns "the code is tangled" into a measured statement:
which modules depend on which, where the cycles are, and which module every
change touches.

Taxonomy subdomain: `se.architecture` (prerequisites `cs.data-structures`,
`cs.algorithms`).

# 2. Prerequisite knowledge

- Modules, packages and import direction
- Coupling and cohesion (what they mean operationally, not as slogans)
- The difference between a dependency and a call at runtime
- `se.design-patterns` for refactoring mechanics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Separate concerns into modules with clear names |
| 2 Intermediate | Measure coupling, remove cycles, document boundaries and decisions |
| 3 Advanced | Design for team topology, migration risk and failure domains |
| 4 Expert | Define architectures that survive scale and organisational change |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/deps.py     ast-based import graph, cycles, fan-in/fan-out
tests/test_deps.py
```

`deps.py` sees static imports only. Dynamic imports, plugin registries and
string-based dispatch are invisible — say so when reporting.

# 5. Engineering methodology

1. **Boundaries follow change**, not folder aesthetics: two modules that always
   change together are one module in disguise.
2. **Dependencies point one way.** A cycle is a design decision to make two
   things change together, whether or not it was intentional.
3. **Measure before arguing.** A cycle list ends the debate faster than a
   diagram.
4. **Record the decision** (ADR): context, options, choice, consequences.
5. **Refactor behind tests**, one seam at a time.

# 6. Practical implementation procedures

1. Generate the dependency report:

   ```sh
   python3 tools/deps.py report src --fail-on-cycle --max-fan-out 8
   ```

2. For each cycle, name the smallest module that could be extracted to break it.
3. Check fan-in outliers: a module imported by everything is a change
   bottleneck.
4. Verify the intended layering rule (e.g. `api` may import `core`, not the
   reverse) by reading the edges, not the folders.
5. Write an ADR with the boundary change and its migration cost.
6. Apply one seam per pull request, with tests proving behaviour unchanged.
7. Re-run the report and commit the before/after numbers.

**Acceptance:** zero unintended cycles, no module above the agreed fan-out, and
an ADR for every boundary change.

**Stop condition:** a cycle spans two deployable services — stop; that is a
system boundary problem, not a refactor. **Rollback:** keep the previous module
layout behind a re-export shim until callers migrate.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Cycle through `utils` | dumping ground module | split by domain, not by type |
| "Layers" that all import each other | layering exists only in the diagram | enforce via the import report in CI |
| Fan-out of 30 | module does too many things | split by reason to change |
| Report shows no cycles but review disagrees | dynamic imports invisible | grep for `importlib`, plugin registries |
| Refactor breaks downstream | no contract tests | add tests at the boundary first |
| Measuring success by folder count | aesthetics, not change cost | measure churn × coupling |

# 8. Real-world examples

A service where `api → core → db` gains a shortcut `db → api` for one report:

```
$ deps.py report src --fail-on-cycle
modules 42  edges 71  cycles 1
  cycle: api.routes -> db.session -> api.schemas -> api.routes
```

The fix is not to move the report into `api`; it is to extract
`reporting.queries` that depends on `db` and is called by `api`, restoring the
one-way direction. The ADR records why the shortcut was tempting and what it
cost.

# 9. Safety and reliability considerations

- Do not restructure during an incident; write the finding, fix the outage, then
  refactor.
- A cycle between deployable units is an API contract problem; splitting folders
  will not fix it.
- Keep re-export shims until every consumer migrates; a big-bang rename is a
  rollback hazard.
- Complexity metrics are indicators, not targets; gaming them is easy.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a repository, the learner produces a cycle list, a fan-out table and one
  ADR.
- After a refactor, the report is cycle-free and the full test suite passes.

# 11. Sources and attribution

- Richards & Ford, *Fundamentals of Software Architecture* — coupling,
  boundaries and trade-offs.
- Ousterhout, *A Philosophy of Software Design* — deep modules and change cost.
- Python `ast` documentation — how the tool resolves imports.
- ESR taxonomy: `se.architecture`.

# 12. Competency requirements for progression

- **L1:** create modules with explicit responsibilities.
- **L2:** measure and remove cycles; document decisions.
- **L3:** design for teams, migrations and failure domains.
- **L4:** define architectures with measured long-term outcomes.
