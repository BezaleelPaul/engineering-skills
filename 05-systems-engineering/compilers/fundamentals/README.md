# Fundamentals

## Pipeline

```
source → tokens → parse tree → IR/bytecode → target
```

Each stage has a contract. A lexer that knows about precedence, or a parser that
emits machine code, is a stage doing two jobs and a bug waiting to happen.

## Lexical analysis

A finite automaton over characters: numbers, identifiers, operators, whitespace.
Longest-match, then classify. Errors are positioned (`unexpected '$' at 4`).

## Grammar and precedence

```
expr   := term (('+'|'-') term)*
term   := factor (('*'|'/') factor)*
factor := number | '(' expr ')' | '-' factor
```

This recursive-descent grammar encodes precedence by structure. The shunting-yard
algorithm encodes it in a table instead; both are valid, and the table is easier to
change.

## Associativity

Left-associative binary operators fold from the left: `8/2/2 = 2`. Unary minus is
right-associative and binds tighter than `*`. The classic bug is treating `-3+5` as
`-(3+5)`.

## Unary versus binary

The same glyph means different operators by context. A token is unary when it
follows start, `(`, or another operator. Track the previous token kind.

## Stack bytecode

```
PUSH 3
NEG
PUSH 5
PUSH 2
MUL
ADD
```

Each binary op pops two, pushes one; the stack depth is a simple correctness
invariant. This is the same model a JVM or CPython uses at a larger scale.

## Optimisation

Constant folding, dead-code elimination, strength reduction. Every pass needs an
equivalence argument and tests; an optimiser that changes semantics is a
correctness bug with good intentions.

## Diagnostics

A good error names the position, the token found and what was expected. A parser
that crashes on invalid input is not finished; the rejection corpus is part of the
test suite.

## Testing

Differential testing against a reference evaluator is the strongest cheap check:
generate expressions, compile and evaluate both, compare.
