# Procedure: model and normalise a schema

1. List the attributes and the fact the relation describes.
2. Write the functional dependencies from the domain rules.
3. Compute candidate keys with `tools/normalize.py`.
4. Check 3NF, then BCNF.
5. Decompose on each violating determinant; re-check both results.
6. Repeat until clean; confirm the decomposition is lossless.
7. Add primary, unique and foreign-key constraints.
8. Record keys and dependencies with the schema.
9. Denormalise only with a measurement, an owner and a sync rule.

**Acceptance:** keys stated, dependencies documented, decomposition lossless,
constraints enforced.

**Stop:** the domain rule changes faster than the schema can follow.

**Rollback:** keep the previous schema and a down migration.
