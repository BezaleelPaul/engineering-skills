# Procedure: quality investigation

1. Define the characteristic, spec and sampling plan.
2. Plot the data; check stability.
3. If unstable, find and remove special causes with evidence.
4. Compute control limits (`tools/spc.py limits`).
5. Compute capability (`tools/spc.py capability`).
6. Check gauge R&R before trusting any improvement.
7. Act on the dominant issue: recentre or reduce spread.
8. Verify with a new dataset and standardise.

**Acceptance:** stable, capable, measurement adequate, action verified.

**Stop:** unstable process — capability is undefined.

**Rollback:** keep the data and the change record.
