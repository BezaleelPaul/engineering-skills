# Procedure: task and interface analysis

1. Decompose the task into steps with observable endpoints.
2. Classify likely errors per step.
3. Estimate per-step error from data.
4. Compute success and find the weakest step.
5. Redesign that step; compare success.
6. Test with five target users on realistic tasks.
7. Record completion, time, errors and recovery.
8. Iterate on the top failure.

**Acceptance:** weakest step identified, redesign measured, users tested.

**Stop:** safety-critical and unrecoverable — redesign for fail-safe.

**Rollback:** keep the previous interface until tested.
