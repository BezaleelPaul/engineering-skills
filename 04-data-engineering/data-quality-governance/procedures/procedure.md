# Procedure: govern a dataset

1. Write the contract: schema, grain, freshness, volume, owner.
2. Classify the schema change policy (backward/forward compatible).
3. Add checks: schema, freshness, volume, nulls, uniqueness.
4. Gate the pipeline before publishing.
5. Route alerts to the owner with a runbook.
6. Record lineage to consumers.
7. Apply least privilege and retention.
8. Test the failure path: stale, short and breaking-schema batches.
9. Review the contract on a schedule or on every change.

**Acceptance:** contract with tests, owner and lineage, failure path exercised.

**Stop:** a breaking change has consumers that cannot migrate.

**Rollback:** keep the previous dataset version until consumers move.
