# Procedure: controlled-impedance stackup

1. Read the interface spec and write the target (single-ended or differential)
   with tolerance.
2. Choose layer count and stackup from the fabricator's catalogue; record `h`,
   `t`, `εr` per signal layer.
3. Solve trace width (and gap for differential) with `tools/impedance.py width`.
4. Cross-check the direct formula; if `w/h` is outside 0.1–3, escalate to a field
   solver.
5. Translate into design rules: width, gap, layer, reference plane.
6. Write fabrication notes: controlled-impedance layers, coupon, TDR acceptance.
7. Route with a continuous reference plane; no splits under the net.
8. Measure the coupon after assembly; record the result.

**Acceptance:** model round-trip within 1 Ω of target; fab confirms stackup; TDR
inside the stated band.

**Stop:** stackup or tolerance cannot be met — re-solve before routing.

**Rollback:** hold the fabrication order until the coupon plan is agreed.
