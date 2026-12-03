# References

- Dehghani, *Data Mesh* — data as a product, contracts, ownership.
- Reis & Housley, *Fundamentals of Data Engineering* — quality dimensions.
- Open Data Contract Standard — contract fields.
- `se.application-security` — least privilege and privacy.
- `ai.mlops` — distribution drift.

## Tool limits

`dq.py` checks schema compatibility, freshness against an SLA and a volume band. It
does not check null rates, uniqueness, ranges, referential integrity or drift, and
it cannot tell whether the contract reflects the business. Those need more checks
and an owner; the three here are the minimum that catch silent success.
