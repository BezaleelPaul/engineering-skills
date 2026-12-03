---
name: programming-languages
description: Reason about languages from syntax to semantics - grammars, recursive-descent parsing, ASTs, evaluation, scope and type systems, with a runnable miniature interpreter. Use when designing a DSL or config format, explaining precedence and associativity, choosing a language for a domain, or reviewing a parser.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A language is a grammar plus a meaning. This skill separates the two, builds a
working interpreter for a tiny language, and uses it to explain the decisions that
matter in real ones.

Taxonomy subdomain: `cs.programming-languages` (prerequisite
`cs.discrete-mathematics`).

# 2. Prerequisite knowledge

- Context-free grammars and derivation
- Recursion and trees
- Evaluation order and scope
- Static vs dynamic typing

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a grammar; explain precedence and associativity |
| 2 Intermediate | Implement a parser/interpreter; reason about scope and errors |
| 3 Advanced | Design type systems or IRs; prove soundness properties |
| 4 Expert | Create a language or verification technique adopted beyond a toy |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/mini.py    tokenizer, recursive-descent parser, AST, evaluator with let
tests/test_mini.py
```

Deliberately small: numbers, identifiers, `+ - * /`, parentheses, unary minus and
`let ... in ...`. No types, closures or mutation.

# 5. Engineering methodology

1. **Write the grammar first** (EBNF), then the parser that mirrors it.
2. **Separate phases**: tokens → AST → evaluation. Each is testable alone.
3. **Define errors**: parse error, unknown variable, division by zero are
   different results, not one "failure".
4. **Decide scope rules explicitly** (`let` shadows; the body sees the binding).
5. **Choose evaluation order** and document it; it is observable through errors.

# 6. Practical implementation procedures

1. Write the grammar.
2. Tokenize; reject unknown characters with a position.
3. Parse with precedence: `expr → term → unary → primary`.
4. Print the AST to confirm the shape.
5. Evaluate with an environment; test scope and shadowing.
6. Add negative tests: missing operand, unbalanced parens, unknown name.
7. Only then consider types or optimisation.

**Acceptance:** AST matches the grammar for precedence cases, scope is explicit,
each error class is distinguishable.

**Stop condition:** the grammar is ambiguous — stop and fix it before writing
semantics. **Rollback:** none; the grammar and tests are the artifact.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| `1+2*3` evaluates to 9 | flat left-to-right parse | precedence via layered grammar |
| `8/4/2` gives 4 | right associativity | loop, not recursion, for same-precedence |
| Deep recursion on long input | recursive descent depth | acceptable for a toy; note it |
| Unknown variable crashes the process | exceptions not mapped | explicit error type/result |
| Shadowing surprises | environment mutated in place | copy the scope on `let` |
| Ambiguous grammar | no factorisation | rewrite the production |

# 8. Real-world examples

```sh
python3 tools/mini.py eval "1 + 2 * 3"      # 7
python3 tools/mini.py eval "(1 + 2) * 3"    # 9
python3 tools/mini.py eval "8 / 4 / 2"      # 1  (left-associative)
python3 tools/mini.py eval "let x = 4 in x * x"   # 16
```

The AST for `1 + 2 * 3` has `+` at the root and `*` on the right — the shape
proves precedence. If the shape is wrong, the evaluator cannot be right.

# 9. Safety and reliability considerations

- Recursive descent can overflow the stack on hostile input; real parsers bound
  depth.
- Error messages should include positions; "parse error" alone is not diagnostic.
- Untrusted expressions need resource limits (time, memory), not just correctness.
- A config format with `eval` is a security decision, not a convenience.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a grammar, the learner implements the parser and shows precedence,
  associativity and shadowing through tests.
- A reviewer can read the grammar and the parser side by side.

# 11. Sources and attribution

- Nystrom, *Crafting Interpreters* — practical parsing and evaluation.
- Pierce, *Types and Programming Languages* — semantics and type systems.
- Python `ast` documentation — a real-world AST shape for comparison.

# 12. Competency requirements for progression

- **L1:** read grammars and explain precedence.
- **L2:** implement a correct interpreter with explicit scope.
- **L3:** design type systems or IRs.
- **L4:** new languages or verification techniques.
