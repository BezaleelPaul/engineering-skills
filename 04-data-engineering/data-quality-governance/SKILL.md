---
name: data-quality-governance
description: Keep data trustworthy and accountable - data contracts and schema evolution, freshness and volume checks, ownership and lineage, access and retention, with a runnable validator. Use when a pipeline silently produces nothing, when a schema change breaks a consumer, or when nobody can say who owns a table.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Data quality is a set of promises with tests. Governance is knowing who made the
promise and who to call when it breaks. This skill makes both checkable.

Taxonomy subdomain: `de.data-quality-governance` (prerequisites `de.pipelines-etl`,
`se.application-security`).

# 2. Prerequisite knowledge

- Schema and schema evolution
- Batch and stream pipelines
- Access control and privacy
- Incident response

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Add null and uniqueness checks |
| 2 Intermediate | Data contracts, compatibility, freshness/volume SLAs, ownership |
| 3 Advanced | Lineage, policy enforcement, automated incident response |
| 4 Expert | Governance platforms or standards adopted across an organisation |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/dq.py    schema compatibility, freshness, volume band
tests/test_dq.py
```

Three checks. Real quality suites add nulls, ranges, referential integrity,
distribution drift and custom rules; these three catch the most common silent
failures.

# 5. Engineering methodology

1. **Write the contract**: schema, semantics, freshness, volume, ownership.
2. **Classify schema changes**: breaking, compatible or additive.
3. **Test the data**, not just the job: freshness, volume, nulls, uniqueness.
4. **Page the owner**, not a shared inbox.
5. **Record lineage** so an incident can find downstream consumers.

# 6. Practical implementation procedures

1. Check schema compatibility before deploy:

   ```sh
   python3 tools/dq.py schema --expected "id:int,name:str" --actual "id:int"
   # INCOMPATIBLE
   #   missing: name
   ```

2. Check freshness against the SLA:

   ```sh
   python3 tools/dq.py freshness --updated 2026-12-03T09:00:00 \
     --now 2026-12-03T12:00:00 --sla-hours 3
   # age 3.00h  SLA 3h  fresh
   ```

3. Check volume against the expected count:

   ```sh
   python3 tools/dq.py volume --rows 500 --expected 1000 --tolerance 0.2
   # rows 500  deviation -50.0%  OUT OF BAND
   ```

4. Gate the pipeline on the checks; fail before publishing bad data.
5. Version the contract with the dataset and announce breaking changes.
6. Record ownership and lineage; test the alert reaches a human.

**Acceptance:** contract with schema/freshness/volume, changes classified, checks
gated, owner and lineage recorded.

**Stop condition:** a breaking change has consumers that cannot migrate — stop and
publish a compatible version alongside. **Rollback:** keep the previous dataset
version until consumers move.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Pipeline green, no data | only exit code checked | freshness + volume checks |
| Consumer breaks on deploy | breaking schema change | compatibility gate |
| Stale dashboard | no freshness SLA | age check and alert |
| Half the rows missing | silent filter change | volume band + row counts |
| Nobody answers an alert | no owner | named owner per dataset |
| Duplicate rows | no uniqueness test | key uniqueness check |
| Privacy incident | broad access | least privilege, lineage, audit |

# 8. Real-world examples

A schema change drops `name`. The job still succeeds and writes nulls, and the
contract check is the only thing between that and a customer-facing page. The
validator reports it as breaking, before deploy.

A volume band of ±20% around 1000 rows catches a filter that silently removes half
the data. The job exit code was zero; the row count was 500. That is the failure
mode monitoring by exit code cannot see.

# 9. Safety and reliability considerations

- Data incidents are incidents; they need an owner, a channel and a postmortem.
- Personal data needs access control, retention and deletion, not just a policy doc.
- Contracts should be tested in CI, not only in production.
- Lineage is required to assess the blast radius of a bad batch.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a schema change, the learner classifies it and states the migration.
- A deliberately stale or short dataset triggers the checks.

# 11. Sources and attribution

- Dehghani, *Data Mesh* — data as a product, contracts and ownership.
- Reis & Housley, *Fundamentals of Data Engineering* — quality and governance.
- `se.application-security` — access control and least privilege.
- `de.pipelines-etl` — where the checks run.

# 12. Competency requirements for progression

- **L1:** null and uniqueness checks.
- **L2:** contracts, compatibility, SLAs, ownership.
- **L3:** lineage and automated response.
- **L4:** governance standards adopted widely.
