# References

- Kimball & Ross, *The Data Warehouse Toolkit* — grain, facts, dimensions, SCDs.
- Reis & Housley, *Fundamentals of Data Engineering* — modelling practice.
- `de.sql-querying` — aggregation and windows.
- `res.statistics` — rates, weighting and intervals.

## Tool limits

`metrics.py` classifies a metric's additivity and computes a pooled ratio against a
mean of ratios. It does not know the business definition, the time zone, or whether
a dimension is conformed. It catches the arithmetic error that follows a definition
mistake; it cannot catch the mistake.
