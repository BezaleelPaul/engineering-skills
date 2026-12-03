# Example: a transitive dependency

```sh
python3 tools/normalize.py analyze --attrs "A,B,C" --fd "A->B;B->C"
# candidate keys (A)
# prime attributes A
# 3NF False  BCNF False
#   BCNF: B -> C
```

`A` is the only key. `B→C` is not a superkey and `C` is not prime, so it violates
both forms. Decompose:

```
R1(B, C)   with key B
R2(A, B)   with key A
```

Both are BCNF, and the join on `B` reconstructs the original.

## The prime-attribute case

```sh
python3 tools/normalize.py analyze --attrs "A,B,C" --fd "A,B->C;C->B"
# candidate keys (A,B), (A,C)
# 3NF True  BCNF False
```

Here `C→B` violates BCNF but not 3NF, because `B` is prime. BCNF would split into
`(B,C)` and `(A,C)`, losing the dependency `AB→C`. That is the trade: BCNF removes
the anomaly, 3NF keeps the dependency. Pick with the domain, not by slogan.

## What the tool cannot see

Multivalued dependencies and join dependencies (4NF/5NF), and whether the stated
dependencies are actually true. The first is outside the tool; the second is a
conversation with the domain owner, and no algorithm replaces it.
