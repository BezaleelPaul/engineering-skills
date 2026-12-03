# Procedure: find a bias point

1. State Vgs, Vth, k and the intended region.
2. Compute Vov and compare Vds with it.
3. Compute Id and gm for the actual region.
4. Check the leakage at the operating temperature.
5. Check body bias if the source is not at the rail.
6. Verify with simulation or a measured curve.
7. Record the model, parameters and measurement.

**Acceptance:** region correct, Id and gm computed, leakage checked.

**Stop:** the region is not stable over temperature and process.

**Rollback:** keep the previous bias until measured.
