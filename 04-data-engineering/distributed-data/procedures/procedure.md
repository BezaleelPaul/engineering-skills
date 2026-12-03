# Procedure: choose a replication policy

1. State the consistency requirement in user terms.
2. Choose N from the failure domain and the cost.
3. Choose R and W; check `R + W > N` if strong consistency is required.
4. Compute tolerated failures for reads and writes.
5. Name the consistency model the user actually experiences.
6. Choose the leader model and the conflict policy.
7. Define the partition behaviour: which side keeps serving.
8. Test: node kill, minority partition, leader partition, clock skew.
9. Record the configuration, the model and the test evidence.

**Acceptance:** N/R/W with overlap, failure tolerance, named model, partition test.

**Stop:** strong consistency required but the configuration does not intersect.

**Rollback:** keep the previous configuration and evidence.
