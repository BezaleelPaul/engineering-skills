# References

- Harris & Harris, *Digital Design and Computer Architecture* — Boolean algebra,
  combinational building blocks, and the verification mindset.
- *nand2tetris* — constructing logic from a single primitive; useful when the
  abstraction hides a mistake.
- IEEE 1364/1800 — the handoff target for RTL; this tool checks the function, the
  standard governs the implementation.
- `rtl-design-review` in this repository — the next gate (assignments, latches,
  clocking).

## Tool limits, stated plainly

- 8 variables maximum (256 rows). Beyond that, use a BDD/SAT tool.
- Two-state only; no X/Z, no delays, no glitches.
- Equivalence is over the declared variables, not over time.
