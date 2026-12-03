# Procedure: combined-loading check

1. Identify the critical section and loads.
2. Compute axial, bending and torsional stress with correct properties.
3. Combine with signs into `σx` and `τxy`.
4. Compute principals, max shear and von Mises.
5. Choose the criterion for the material.
6. Apply stress-concentration factors and a safety factor.
7. Check fatigue/buckling if applicable.
8. Record inputs, criterion and margin.

**Acceptance:** correct combination, criterion justified, margin stated.

**Stop:** margin below the required factor, or wrong criterion for a brittle
material.

**Rollback:** none; keep the calculation with the design record.
