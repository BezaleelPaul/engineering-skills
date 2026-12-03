# Procedure: prove a combinational block

1. Write the specification as a truth table over named inputs.
2. Write the candidate expression (SOP or minimised form).
3. Generate the table and compare with the specification row by row:

   ```sh
   python3 tools/logic.py table "(A & B) | (C & (A ^ B))"
   ```

4. Prove equivalence to the reference expression:

   ```sh
   python3 tools/logic.py check "<candidate>" "<reference>"
   ```

5. If not equivalent, get a counterexample:

   ```sh
   python3 tools/logic.py satisfy "(<candidate>) ^ (<reference>)"
   ```

6. Confirm invariants (mutual exclusion, one-hot) with `tautology`/`satisfy`.
7. Document every don't-care and how the RTL handles it.
8. Hand off to `rtl-design-review` for assignment, latch and timing rules.

**Acceptance:** `EQUIVALENT` over all rows; invariants proved; don't-cares
documented; counterexample-free.

**Stop:** any counterexample — fix the expression, not the RTL.

**Rollback:** revert to the truth table as the source of truth; regenerate the
expression from it.
