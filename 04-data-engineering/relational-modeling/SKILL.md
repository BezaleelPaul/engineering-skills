---
name: relational-modeling
description: Model data so the schema cannot contradict itself - functional dependencies, attribute closure, candidate keys, 3NF and BCNF, and when denormalising is justified, with a runnable normaliser. Use when designing a schema, when one fact is stored twice, or when a table needs a key it does not have.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A relational schema is a set of facts with constraints. Normalisation removes the
constraints that are implied rather than declared, so the database cannot hold two
versions of the same fact. This skill computes keys and normal form instead of
guessing them.

Taxonomy subdomain: `de.relational-modeling` (prerequisite `cs.data-structures`).

# 2. Prerequisite knowledge

- Sets and relations
- Functional dependencies
- Primary, candidate and foreign keys
- Basic SQL DDL

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Identify keys and explain 1NF/2NF |
| 2 Intermediate | Compute closures and keys; decompose to 3NF/BCNF |
| 3 Advanced | Model temporal, hierarchical and multi-tenant data at scale |
| 4 Expert | Modelling methods or schema-evolution strategies adopted widely |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/normalize.py    closures, candidate keys, 3NF and BCNF checks
tests/test_normalize.py
```

Classical dependencies only. It does not handle multivalued dependencies (4NF) or
join dependencies (5NF); those are named in the references.

# 5. Engineering methodology

1. **List the attributes** and the facts the table is about.
2. **Write the functional dependencies** from the domain, not from the current data.
3. **Compute the candidate keys**; every table needs at least one.
4. **Check 3NF first**, then BCNF; decompose along the violating determinant.
5. **Denormalise only with a measured reason** and a plan to keep copies in sync.

# 6. Practical implementation procedures

1. Write the relation and its dependencies:

   ```sh
   python3 tools/normalize.py analyze --attrs "A,B,C" --fd "A->B;B->C"
   # candidate keys (A)
   # prime attributes A
   # 3NF False  BCNF False
   #   BCNF: B -> C
   ```

2. Decompose on the violating determinant: `R1(B,C)` and `R2(A,B)`.
3. Re-check each result; repeat until clean.
4. For a table with two keys, check the prime-attribute case:

   ```sh
   python3 tools/normalize.py analyze --attrs "A,B,C" --fd "A,B->C;C->B"
   # 3NF True  BCNF False
   ```

5. Record the keys and the dependencies with the schema.
6. Denormalise only after measuring the join cost it removes.

**Acceptance:** every table has a stated key, dependencies are documented, and any
denormalisation has a named owner and a synchronisation rule.

**Stop condition:** the domain rule changes faster than the schema can follow —
stop and consider an event or document model instead of forcing tables.
**Rollback:** keep the previous schema and a migration down-path.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Same fact in two rows, disagreeing | no key / redundancy | normalise or add a constraint |
| Update anomaly | transitive dependency | decompose on the determinant |
| Surrogate key hides a natural one | modelling shortcut | add a unique constraint |
| Table with no candidate key | attributes not a relation | identify the fact |
| Over-normalised, slow joins | purity without measurement | denormalise with a sync rule |
| NULL in a key | optional identity | separate table or sentinel |
| Dependencies guessed from data | data is not the domain | ask the domain owner |

# 8. Real-world examples

`R(A,B,C)` with `A→B` and `B→C`: `A` determines everything, so `A` is the only
candidate key. `B→C` is not a superkey, so the relation is neither 3NF nor BCNF —
an update to `B`'s `C` can disagree across rows. Decompose into `(A,B)` and
`(B,C)` and the contradiction becomes impossible.

With `AB→C` and `C→B`, the keys are `AB` and `AC`. `C→B` violates BCNF but not
3NF, because `B` is prime. That distinction matters: 3NF permits an anomaly in
this case, and BCNF removes it at the cost of possibly losing a dependency. The
choice is a trade, not a rule to apply blindly.

# 9. Safety and reliability considerations

- Constraints are the cheapest data-quality control; put them in the database.
- Schema changes need a migration path and a rollback.
- Denormalised copies drift unless a trigger, job or transaction owns them.
- Personal data in a schema carries retention and access obligations.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a relation, the learner computes keys and decomposes to 3NF/BCNF.
- The schema enforces its keys and dependencies with constraints.

# 11. Sources and attribution

- Codd (1970), *A Relational Model of Data for Large Shared Data Banks*.
- Date, *An Introduction to Database Systems* — normal forms.
- Bernstein (1976), *Synthesizing third normal form relations*.
- `de.sql-querying` — querying the result.

# 12. Competency requirements for progression

- **L1:** keys and 1NF/2NF.
- **L2:** closures, keys, 3NF/BCNF decomposition.
- **L3:** temporal, hierarchical and multi-tenant models at scale.
- **L4:** modelling methods or schema evolution adopted widely.
