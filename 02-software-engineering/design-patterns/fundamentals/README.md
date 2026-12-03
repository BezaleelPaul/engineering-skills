# Fundamentals

## Cyclomatic complexity

`M = 1 + branches`, where branches are `if`/`elif`, loops, `except`, `with`,
`assert`, conditional expressions, match cases, and each boolean operand beyond
the first in a condition. `M` approximates the number of independent paths, and
therefore the number of tests needed for branch coverage.

Typical budgets: 10 per function (review at 10, split at 15). The number is a
smoke detector, not a fire.

## Essential vs accidental

- **Essential**: the domain has 12 pricing rules. Any correct implementation has
  at least that much branching (or a table with 12 rows).
- **Accidental**: the branching comes from a flag, a copy-paste, or a missing
  abstraction.

Only accidental complexity is a defect.

## Patterns as compression

A pattern is worth its indirection when it *removes* more special cases than it
adds. Strategy replaces a `type` switch; Factory replaces conditional
construction; Adapter isolates a third-party shape. Each adds a concept, so it
must delete at least one branch or duplication to pay for itself.

## Duplication

Duplication is cheaper than a wrong abstraction. Extract only when the two
copies change for the same reason; otherwise they are coincidences.
