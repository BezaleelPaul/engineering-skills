# References

- Date, *SQL and Relational Theory* — precise semantics.
- Garcia-Molina, Ullman & Widom, *Database Systems* — cost models.
- PostgreSQL `EXPLAIN` documentation — plan reading.
- `de.relational-modeling` — the schema and keys.
- `de.storage-engines` — why an index lookup is cheap.

## Tool limits

`cost.py` uses row counts, a single selectivity and three textbook join methods.
It ignores I/O, memory, parallelism, histograms and correlated predicates. It is a
model for understanding plan choices and for checking that a claimed plan is
plausible — not a substitute for `EXPLAIN` on the real engine.
