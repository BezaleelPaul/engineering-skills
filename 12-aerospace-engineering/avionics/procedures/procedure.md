# Procedure: assure an avionics function

1. Analyse the failure effect on the aircraft.
2. Derive the DAL and allocate it to software, hardware and data.
3. Choose the architecture: partitioning, redundancy, dissimilarity.
4. Compute the worst-case bus load and timing.
5. Verify independence against common cause.
6. Plan the evidence: requirements, tests, coverage, reviews.
7. Conduct the verification and record the results.
8. Manage every change through the same process.

**Acceptance:** DAL mapped, load and timing bounded, independence addressed, evidence
planned.

**Stop:** the DAL exceeds what the process can support.

**Rollback:** keep the previous certified configuration.
