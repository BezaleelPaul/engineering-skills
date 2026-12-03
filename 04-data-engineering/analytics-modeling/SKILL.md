---
name: analytics-modeling
description: Define metrics and grain so the numbers reconcile - fact and dimension design, additive versus semi-additive and non-additive metrics, ratio recomputation, slowly changing dimensions and time-zone rules, with a runnable checker. Use when two dashboards disagree, when a quarterly total is not the sum of months, or when an average of averages is being reported.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An analytics model is a set of definitions plus a grain. Most disagreements are not
bugs; they are two different definitions with the same name. This skill fixes the
grain, classifies the metric and checks that the rollup is legal.

Taxonomy subdomain: `de.analytics-modeling` (prerequisites `de.sql-querying`,
`res.statistics`).

# 2. Prerequisite knowledge

- Fact and dimension modelling
- SQL aggregation
- Percentages, ratios and rates
- Time zones and calendars

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build a fact table and a few dimensions |
| 2 Intermediate | Classify metrics; guard rollups; define grain and time zone |
| 3 Advanced | Conformed dimensions, SCDs, semantic layers at scale |
| 4 Expert | Modelling standards or semantic platforms adopted widely |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/metrics.py    additivity rules and the ratio recomputation
tests/test_metrics.py
```

Rules and arithmetic. It does not know your business definition; that is the input
the tool cannot supply.

# 5. Engineering methodology

1. **Declare the grain**: one row per what, at what time, in which time zone.
2. **Classify each metric**: additive, semi-additive, non-additive or ratio.
3. **Store components**, not just the final ratio.
4. **Guard the rollup**: refuse an illegal sum in the semantic layer.
5. **Version definitions** and change them with a communication, not silently.

# 6. Practical implementation procedures

1. Check whether a rollup is legal:

   ```sh
   python3 tools/metrics.py check --type semi-additive --across time
   # INVALID  semi-additive metrics cannot be summed across time
   ```

2. For ratios, store numerator and denominator and recompute:

   ```sh
   python3 tools/metrics.py ratio --num "1,9" --den "1,99"
   # correct 0.1000  mean of ratios 0.5455  error +0.4455
   ```

3. Define the grain in the table comment and the semantic layer.
4. Use conformed dimensions so two facts can be compared.
5. Handle slowly changing dimensions explicitly (type 1 overwrite, type 2 history).
6. Fix the time zone rule: store UTC, report in the business zone, and document
   the day boundary.

**Acceptance:** grain stated, metrics classified, ratios stored as components,
time-zone rule documented.

**Stop condition:** two teams need the same metric name with different definitions
— stop and rename one; a shared name with two meanings is a permanent dispute.
**Rollback:** keep the previous semantic definition versioned until migration.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Dashboard totals disagree | different grain or filters | declare grain and filters |
| Average of averages | ratio rolled up naively | recompute from components |
| Inventory summed over time | semi-additive metric | last value per period |
| Distinct users summed | non-additive metric | recount at the target grain |
| Month total ≠ sum of days | time-zone boundary | UTC storage, one boundary rule |
| Historical report changes | SCD overwrite | type-2 history |
| Same name, two numbers | undefined metric | one definition, versioned |

# 8. Real-world examples

A conversion rate computed per channel and then averaged gives 54.6% for the two
groups `1/1` and `9/99`. The correct pooled rate is `10/100 = 10%`. The mean of
ratios overweights the tiny group by 100×, and the error is 44 points — larger than
most real effects being measured.

## Semi-additive

An inventory balance of 100 on Monday and 120 on Tuesday does not mean 220 units
exist. The metric sums across warehouses but not across days; the correct weekly
figure is the last value, or an average if the question is "typical stock".

# 9. Safety and reliability considerations

- Metrics drive decisions; a broken definition can be more damaging than an outage.
- Personal data in dimensions carries access and retention rules.
- Definitions must be reproducible from stored components.
- Report sample size with every rate.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a metric, the learner classifies it and states the legal rollups.
- A reconciliation test compares the semantic layer with the component tables.

# 11. Sources and attribution

- Kimball & Ross, *The Data Warehouse Toolkit* — facts, dimensions, grain.
- Reis & Housley, *Fundamentals of Data Engineering* — modelling practice.
- `de.sql-querying` — the aggregation mechanics.
- `res.statistics` — rates, intervals and weighting.

# 12. Competency requirements for progression

- **L1:** fact table and basic dimensions.
- **L2:** grain, metric classes, ratio guard, time zones.
- **L3:** conformed dimensions and semantic layers.
- **L4:** modelling standards adopted widely.
