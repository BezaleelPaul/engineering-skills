# Procedure: define a metric

1. Write the question in words and the population it covers.
2. Declare the grain and the time zone.
3. Classify the metric: additive, semi-additive, non-additive or ratio.
4. Store the components (numerator/denominator) for ratios.
5. Define the legal rollups; guard them in the semantic layer.
6. Handle slowly changing dimensions explicitly.
7. Reconcile the definition against a hand calculation.
8. Version the definition and announce changes.

**Acceptance:** grain, class and components documented; rollup guarded;
reconciliation passes.

**Stop:** two teams need the same name for different definitions.

**Rollback:** keep the previous definition version until migration.
