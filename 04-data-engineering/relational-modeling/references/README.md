# References

- Codd (1970) — the relational model.
- Date, *An Introduction to Database Systems* — normal forms and decomposition.
- Bernstein (1976) — 3NF synthesis.
- `de.sql-querying` — querying the normalised schema.
- `de.data-quality-governance` — constraints and ownership.

## Tool limits

`normalize.py` handles functional dependencies over up to 12 attributes. It does
not handle multivalued or join dependencies, does not test losslessness of an
arbitrary decomposition automatically, and cannot tell whether the stated
dependencies reflect the domain. Use it to remove arithmetic errors from the
modelling conversation, not to replace the conversation.
