# References

- `el.hardware-verification` — testbenches and functional coverage.
- `hw.motherboard-design` — the board under test.
- `quality-engineering` — capability and inspection.
- `se.testing` — test design and coverage.
- `sys.device-drivers` — what runs after bring-up.

## Tool limits

`bringup.py` computes cumulative coverage, DPPM and residual defects from supplied
numbers. It does not measure coverage, know the fault model, or account for
correlated failures. It prices the test plan; the field return rate is the evidence.
