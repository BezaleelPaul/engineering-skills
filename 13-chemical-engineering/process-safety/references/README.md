# References

- CCPS, *Layer of Protection Analysis*.
- IEC 61511 — safety instrumented systems.
- `ee.electrical-safety` — shock and isolation.
- `robot-safety` — PL and SIL concepts.
- `chem.mass-energy-balances` — the scenario quantities.

## Tool limits

`psafety.py` computes the LOPA product and maps a PFD to a SIL band. It does not
identify hazards, judge independence, set proof-test intervals or size relief. It
performs the arithmetic; the HAZOP team, the records and the standards supply the
judgement.
