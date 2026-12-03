# Procedure: structure and density check

1. Identify the structure and source the atomic radius/weight.
2. Compute with `tools/lattice.py analyse`.
3. Compare density with the handbook.
4. If the gap exceeds ~5%, re-check atoms/cell, radius (not diameter), and
   whether the material is single-phase.
5. Record assumptions (pure element, hard spheres, temperature).
6. Use the result to explain a property trend, with the caveat that defects and
   alloying dominate.

**Acceptance:** density within a few percent; assumptions stated.

**Stop:** large disagreement — the structure assignment is wrong.

**Rollback:** none; keep the calculation with the design note.
