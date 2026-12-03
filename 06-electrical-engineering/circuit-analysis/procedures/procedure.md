# Procedure: design a divider or RC to specification

1. Write Vin range, required Vout, load impedance, and accuracy budget.
2. Pick a topology; draw and label the schematic.
3. Solve nominal values with `tools/divider.py`.
4. Include the load (`R2 || RL`) and recompute.
5. Compute worst case with resistor tolerance (±1% metal film by default).
6. Check power per resistor and derate to 50%.
7. Check source impedance against the receiver's sampling requirements.
8. Build, measure, compare with the predicted band.

**Acceptance:** measured Vout inside the worst-case band; power ≤ 50% rating;
source impedance acceptable to the load.

**Stop:** band crosses an absolute maximum/minimum, or power exceeds the rating.

**Rollback:** power off, discharge capacitors, restore previous values.

**Note:** for time-domain specs, also check the 5τ settling time, not just τ.
