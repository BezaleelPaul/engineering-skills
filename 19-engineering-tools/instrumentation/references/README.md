# References

- Fluke/Keysight DMM application notes — accuracy formulas, range and burden.
- Horowitz & Hill, *The Art of Electronics* — loading, four-wire sensing.
- JCGM 100:2008 (GUM) — uncertainty framework behind the budget.
- `ee.measurement` — combining the terms into an expanded uncertainty.

## Tool limits

`instrument_spec.py` implements `%reading + counts + half-LSB quantisation`. It
does not model temperature coefficient, calibration drift, crest factor, or
noise; add those terms explicitly when significant.
