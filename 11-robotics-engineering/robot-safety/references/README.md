# References

- ISO 12100 — risk assessment and reduction.
- ISO 13849-1 — PL and the S/F/P graph.
- ISO 10218-1/2, ISO/TS 15066 — robots and collaborative operation.
- `rob.dynamics-control` — stopping performance depends on the dynamics.
- `ee.electrical-safety` — isolation and shock protection.

## Tool limits

`pl.py` implements the simplified ISO 13849-1 design aid: the risk graph and the
Figure 5 lookup. It does not compute MTTFd from a bill of materials, does not
handle series subsystems, and does not replace a risk assessment or a competent
reviewer. Verify every number against the standard before it enters a safety
case; the tool exists to expose the gap early, when it is still cheap to fix.
