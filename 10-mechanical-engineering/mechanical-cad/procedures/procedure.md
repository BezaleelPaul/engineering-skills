# Procedure: part to drawing

1. Establish datums from the locating scheme.
2. Model parametrically; drive dimensions from function.
3. Apply GD&T only where function requires.
4. Build the tolerance chain and run `tools/stack.py analyse`.
5. If worst case fails, tighten the dominant term or change the fit.
6. Choose fits from a standard table.
7. Complete the drawing (material, finish, units, revision).
8. Manufacturability review: tool access, wall thickness, standard stock.

**Acceptance:** datums functional, stack passes worst case, fit justified.

**Stop:** statistical-only margin at low volume.

**Rollback:** supersede, never overwrite, a released drawing.
