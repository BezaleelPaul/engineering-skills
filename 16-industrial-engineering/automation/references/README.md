# References

- Liu & Layland (1973) — the rate-monotonic bound.
- Joseph & Pandya (1986) — response-time analysis.
- `robot-safety` — performance levels and safety validation.
- `xd.mechatronics` — loop latency budgeting.
- `sys.linux-administration` — the host running soft controllers.

## Tool limits

`automation.py` computes utilisation, the RM bound and exact response times for a
periodic task set. It does not model blocking, jitter, network delays or safety
integrity. Add the first three to the worst-case terms, and treat interlocks as
safety functions with their own evidence.
