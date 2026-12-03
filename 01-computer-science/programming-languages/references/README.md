# References

- Nystrom, *Crafting Interpreters* — tokenizer, parser, AST, evaluator.
- Pierce, *Types and Programming Languages* — operational semantics and typing.
- Python `ast` documentation — how a production language represents a tree.
- `cs.complexity-theory` — what a language can express and at what cost.

## Tool limits

`mini.py` is an untyped expression language with `let`. It has no closures,
mutation, functions or types; recursion depth is unbounded. It exists to make
parsing and scope concrete, not to be embedded.
