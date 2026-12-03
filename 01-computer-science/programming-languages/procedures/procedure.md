# Procedure: implement a small language

1. Write the EBNF grammar.
2. Tokenize with positions; reject unknown characters.
3. Parse with layered rules for precedence.
4. Print the AST and check the shape for `1+2*3` and `8/4/2`.
5. Evaluate with an environment; copy scope on `let`.
6. Add error classes: lexical, parse, name, runtime.
7. Test precedence, associativity, shadowing and every error class.

**Acceptance:** AST shape correct, scope explicit, errors distinguishable.

**Stop:** ambiguous grammar.

**Rollback:** none; grammar and tests are the artifact.
