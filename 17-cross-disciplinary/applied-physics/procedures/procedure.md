# Procedure: verify a physical calculation

1. Write every input as value + unit.
2. Convert mixed units to one system (base SI preferred).
3. Write the equation symbolically, then substitute.
4. Check the dimension of both sides with `tools/quantities.py check`.
5. Estimate the result to one significant figure before computing.
6. Compute; compare with the estimate; investigate any factor > 3.
7. State assumptions (efficiency, load factor, temperature) and the dominant
   uncertainty.

**Acceptance:** dimensions match, conversion is explicit, computed value is
within one order of magnitude of the estimate.

**Stop:** dimensional mismatch or a 10× disagreement — re-derive, do not adjust
the number.

**Rollback:** none; record the rejected calculation and why.

**Escalation:** if the result drives a safety or cost decision, repeat the check
with an independent method (e.g. energy balance vs nameplate).
