# Procedure: implement a block

1. Estimate area from gates and utilisation; floorplan memories and I/O.
2. Place for wirelength and timing.
3. Budget wire delay for the long nets.
4. Build the clock tree to a skew and insertion target.
5. Route, then fix congestion before timing.
6. Close setup and hold at all corners.
7. Check IR drop and electromigration.
8. Sign off DRC, LVS and ERC.
9. Record the database, corners and reports.

**Acceptance:** area within budget, timing closed, signoff clean.

**Stop:** the target cannot close with available wire delay.

**Rollback:** keep the last closed database.
