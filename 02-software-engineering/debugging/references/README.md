# References

- Agans, *Debugging: The 9 Indispensable Rules* — reproduce, binary search,
  change one thing at a time, keep evidence.
- Google SRE Book — troubleshooting from partial evidence; observability.
- Python `logging`, `traceback` — the format this triage tool reads.
- `se.testing` — the regression test that closes the loop.

## Tool limits

`log_triage.py` groups lines by severity position and normalised text. It does
not understand structured JSON logs, correlate traces, or detect causal order. It
makes frequency visible; the reasoning is still yours.
