# Procedure: verify a control system

1. List tasks with period, worst-case execution and deadline.
2. Compute utilisation and the RM bound.
3. Run exact response-time analysis; record response times.
4. Add blocking, jitter and network latency to the worst case.
5. For each interlock, write the hazard and required performance level.
6. Keep safety functions independent of the control program.
7. Prioritise alarms; suppress the noise.
8. Commission with fault injection: sensor loss, welded relay, network loss.
9. Re-run the analysis whenever the task set changes.

**Acceptance:** schedulability shown, interlocks rated and tested, latency measured.

**Stop:** the task set is unschedulable at the required periods.

**Rollback:** keep the previous program and test record.
