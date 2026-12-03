# Procedure: build a front end

1. Write the grammar and the precedence table.
2. Implement the lexer with positioned errors.
3. Implement the parser; keep it free of evaluation.
4. Emit an IR (RPN or bytecode); verify stack depth.
5. Implement the evaluator or code generator.
6. Add a differential test against a reference evaluator.
7. Build a rejection corpus: bad characters, unbalanced parens, trailing ops.
8. Check optimisations for semantic equivalence.
9. Record the grammar, table and test corpus with the code.

**Acceptance:** precedence and associativity correct, errors positioned, rejection
corpus passes.

**Stop:** the grammar is ambiguous for a real input.

**Rollback:** keep the previous grammar and corpus.
