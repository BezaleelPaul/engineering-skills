# References

- Aho et al., *Compilers: Principles, Techniques and Tools*.
- Nystrom, *Crafting Interpreters* — tree-walking and bytecode.
- `cs.programming-languages` — grammars and semantics.
- `cs.data-structures` — trees and stacks.
- `cs.complexity-theory` — what a parser can and cannot decide cheaply.

## Tool limits

`exprc.py` compiles arithmetic expressions to stack bytecode. It has no variables,
types, functions or control flow, and no optimiser. The stage contracts,
precedence table and rejection corpus are the transferable part; a real language
adds surface area, not new principles.
