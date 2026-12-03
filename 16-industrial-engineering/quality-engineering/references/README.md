# References

- Montgomery, *Introduction to Statistical Quality Control* — charts, capability,
  acceptance sampling.
- ISO 9001 — the management-system context.
- AIAG MSA — gauge repeatability and reproducibility.
- `res.statistics` — the inference behind the limits.

## Tool limits

`spc.py` computes normal-theory limits and capability from summary statistics. It
does not test normality, handle autocorrelated data, or compute attribute-chart
limits.
