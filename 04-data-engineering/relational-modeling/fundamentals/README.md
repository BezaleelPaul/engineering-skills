# Fundamentals

## Relation and key

A relation is a set of tuples over attributes. A **superkey** determines every
attribute; a **candidate key** is a minimal superkey; one is chosen as the primary
key. A table without a candidate key is not modelling a fact.

## Functional dependency

`X → Y` means every pair of tuples agreeing on `X` agrees on `Y`. It is a statement
about the domain, not about the current rows; data can satisfy a dependency that is
not a rule.

## Attribute closure

`X+` is the set of attributes determined by `X`. Compute it by repeatedly adding
the right-hand side of any dependency whose left-hand side is already included,
until stable. `X` is a superkey iff `X+` is all attributes.

## Normal forms

| Form | Rule |
|---|---|
| 1NF | atomic values, no repeating groups |
| 2NF | 1NF and no partial dependency on part of a key |
| 3NF | for every `X→Y`, `X` is a superkey or `Y−X` is prime |
| BCNF | for every non-trivial `X→Y`, `X` is a superkey |

BCNF is stricter. Every BCNF relation is 3NF; the converse is false.

## Decomposition

For a violating `X→Y`, split into `(X ∪ Y)` and `(R − Y)`. Re-check both. A good
decomposition is lossless (a natural join reconstructs the original) and, where
possible, dependency-preserving. BCNF may sacrifice dependency preservation; 3NF
guarantees it.

## When to denormalise

Denormalise for a measured reason: a join on a hot path, a reporting table, a
materialised aggregate. Every copy needs an owner and a synchronisation rule
(trigger, transaction, job). "It was slow" without a measurement is not a reason.

## Surrogate keys

A surrogate key is fine as a stable identifier, but the natural key still needs a
unique constraint. Otherwise the table can hold the same fact twice under two ids.
