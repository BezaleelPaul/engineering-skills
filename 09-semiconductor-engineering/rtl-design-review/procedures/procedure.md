# Procedure: RTL review gate

1. Read the interface: clocks, resets, parameters, handshakes.
2. Run `python3 tools/rtl_lint.py <files>` and record findings.
3. Run `verilator --lint-only -Wall <files>` (or the project's linter).
4. Check reset/clock strategy against the checklist in SKILL.md section 6.
5. Check CDC paths for synchronisers.
6. Simulate the touched behaviour; add a regression for the defect.
7. Synthesise a small top; inspect latch and register inference.
8. Record findings and fixes in the PR.

**Acceptance:** no unexplained lint warnings, clean elaboration, no unintended
latches, CDC reviewed.

**Stop:** unintended latch, multiple drivers, or unsynchronised CDC.

**Rollback:** revert to the last synthesised revision; never mask with timing
constraints.
