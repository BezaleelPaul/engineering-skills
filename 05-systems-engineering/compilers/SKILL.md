---
name: compilers
description: Turn source into something executable - tokenising, precedence and associativity, parsing to RPN or an AST, stack bytecode, optimisation passes and diagnostics, with a runnable expression compiler. Use when a parser gives the wrong tree, when a DSL needs a real front end, or when explaining why an operator binds the way it does.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A compiler is a pipeline of representations: text, tokens, a tree, an intermediate
form, code. Each stage has a contract, and most bugs are a stage doing the next
stage's job. This skill builds the smallest complete pipeline.

Taxonomy subdomain: `sys.compilers` (prerequisites `cs.programming-languages`,
`cs.data-structures`).

# 2. Prerequisite knowledge

- Regular expressions and finite automata
- Context-free grammars
- Trees and recursion
- Stacks and evaluation

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Tokenise and parse an expression with correct precedence |
| 2 Intermediate | Build an AST/IR, emit code, add diagnostics and tests |
| 3 Advanced | Type checking, optimisation passes, register allocation |
| 4 Expert | Language implementations or compiler techniques adopted widely |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/exprc.py    tokenise → shunting-yard RPN → stack bytecode → evaluate
tests/test_exprc.py
```

An expression compiler, not a full language. The stages and their contracts are
the same; the surface is deliberately small enough to test exhaustively.

# 5. Engineering methodology

1. **Write the grammar** before the parser.
2. **Separate the stages**: lexer produces tokens, parser produces a tree, emitter
   produces code.
3. **Encode precedence and associativity** in a table, not in ad-hoc branches.
4. **Produce diagnostics** with position and expected token.
5. **Test with a differential oracle** where one exists.

# 6. Practical implementation procedures

1. Tokenise: numbers, operators, parentheses, whitespace.
2. Distinguish unary from binary minus by the previous token.
3. Parse with precedence:

   ```sh
   python3 tools/exprc.py compile --expr "-3+5*2"
   # rpn      3 u- 5 2 * +
   # bytecode PUSH 3 NEG PUSH 5 PUSH 2 MUL ADD
   # result   7
   ```

4. Emit stack bytecode; each binary operator pops two and pushes one.
5. Evaluate, then compare with a reference evaluator.
6. Add error cases: unbalanced parentheses, trailing operator, division by zero.
7. Record the grammar and the precedence table with the code.

**Acceptance:** precedence and associativity correct, errors positioned, tests
cover the grammar and the failure cases.

**Stop condition:** the grammar is ambiguous for a real input — stop and rewrite
the grammar; no parser fixes an ambiguous language. **Rollback:** keep the previous
grammar and a corpus of accepted/rejected inputs.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| `1+2*3` gives 9 | left-to-right without precedence | precedence table |
| `8/2/2` gives 8 | right associativity | left-assoc for binary |
| Unary minus misparsed | no context tracking | previous-token rule |
| Crash on bad input | no diagnostics | return a positioned error |
| Parser and lexer disagree | duplicated logic | single source of tokens |
| Optimiser changes semantics | no equivalence test | differential tests |
| Works for valid, dies on invalid | only happy path tested | rejection corpus |

# 8. Real-world examples

`-3+5*2` tokenises as unary minus on 3, then `+`, then `5 * 2`. The RPN is
`3 u- 5 2 * +` and the stack machine computes 7. If unary minus were parsed as
binary subtraction, the tree would be `(-3+5)*2 = 4` or a syntax error depending on
the grammar — a wrong answer for the same text, which is why the token context
matters.

## Precedence is data

A table `{u-:3, *:2, /:2, +:1, -:1}` with a right-associativity set is easier to
review than nested `if`s, and it is the same table a language specification
publishes. When the grammar changes, the table changes in one place.

# 9. Safety and reliability considerations

- Compilers are trusted infrastructure; a miscompile is a supply-chain risk.
- Untrusted input needs bounds and depth limits (recursive descent can stack
  overflow).
- Diagnostics can leak source contents; consider redaction.
- Reproducible builds matter as much as correct code.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given an expression, the learner predicts the RPN and the result.
- The rejection corpus fails with positioned errors, not crashes.

# 11. Sources and attribution

- Aho, Lam, Sethi & Ullman, *Compilers: Principles, Techniques and Tools* — the dragon book.
- Nystrom, *Crafting Interpreters* — practical tree-walking and bytecode.
- `cs.programming-languages` — grammars and semantics.
- `cs.data-structures` — trees and stacks.

# 12. Competency requirements for progression

- **L1:** tokenise and parse with precedence.
- **L2:** AST/IR, code emission, diagnostics, tests.
- **L3:** types, optimisation and allocation.
- **L4:** language implementations adopted widely.
