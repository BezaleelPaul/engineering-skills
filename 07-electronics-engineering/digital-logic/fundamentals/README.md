# Fundamentals

## Operators

| Op | Meaning | True when |
|---|---|---|
| `&` | AND | both operands are 1 |
| `|` | OR | at least one operand is 1 |
| `^` | XOR | operands differ |
| `~` | NOT | operand is 0 |

Precedence in the tool: `~` > `&` > `^` > `|`. Parenthesise when unsure; the
tool and Verilog agree on this order, but readers often do not.

## Identities worth knowing

```
A & 1 = A          A & 0 = 0
A | 0 = A          A | 1 = 1
A & A = A          A | A = A
A & ~A = 0         A | ~A = 1
~~A = A
~(A & B) = ~A | ~B      (De Morgan)
~(A | B) = ~A & ~B
A ^ B = (A | B) & ~(A & B)
A ^ B = (A & ~B) | (~A & B)
A & (B | C) = (A & B) | (A & C)
```

## Canonical forms

- **SOP** (sum of products): OR of AND terms, one per 1-row. Direct from a truth
  table, then minimised.
- **POS** (product of sums): AND of OR terms, one per 0-row.

A K-map groups adjacent 1s into powers of two; each group becomes one product
term. Grouping across edges is valid; leaving a 1 ungrouped is a bug.

## Don't-cares

A don't-care exists only when the input combination cannot occur *and* the
synthesis tool is told so. In RTL, an unassigned branch is not a don't-care; it
is a latch. The two ideas are often confused and the confusion is expensive.

## Two-state vs four-state

This tool evaluates 0/1. Real hardware has X (unknown) and Z (high-impedance),
and simulation models delays and glitches. Exhaustive two-state equivalence is a
necessary check, never a sufficient one.
