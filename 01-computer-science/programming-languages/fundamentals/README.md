# Fundamentals

## Grammar

```
expr    := term (('+' | '-') term)*
term    := unary (('*' | '/') unary)*
unary   := '-' unary | primary
primary := number | ident | '(' expr ')' | 'let' ident '=' expr 'in' expr
```

Each layer encodes precedence: lower layers bind tighter.

## Associativity

A loop (`while peek in op`) gives left associativity; recursion on the same rule
gives right associativity. `8/4/2` must be `(8/4)/2`, so division uses a loop.

## AST

Tokens are flat; the AST is the structure. `1 + 2 * 3` is `Add(1, Mul(2,3))`,
which is why evaluation is trivial once the shape is right.

## Scope

`let x = 4 in x * x` extends the environment for the body only. Copy-on-extend
avoids the classic bug where a binding leaks out of its scope.

## Errors

| Class | Example |
|---|---|
| lexical | `1 $ 2` |
| parse | `1 +` or `(1 + 2` |
| name | `y + 1` |
| runtime | `1 / 0` |

Distinguishing them is the difference between a usable language and a crash.

## Types

Static types reject programs before execution; dynamic types reject operations at
runtime. Either is defensible; the grammar and semantics should make the choice
explicit.
