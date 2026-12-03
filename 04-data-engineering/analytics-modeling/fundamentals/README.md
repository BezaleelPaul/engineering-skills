# Fundamentals

## Grain

The grain is the meaning of one row: one order line, one user per day, one sensor
reading per minute. Every fact table must declare it, and every metric must be
computed at a grain at least as fine as the question.

## Fact and dimension

- **Fact**: numeric measures at a grain, with foreign keys.
- **Dimension**: descriptive attributes used to filter and group.

A star schema keeps the fact narrow and the dimensions conformed, so two facts can
be compared on the same customer or date.

## Metric classes

| Class | Example | Legal rollup |
|---|---|---|
| additive | revenue, count | sum across any dimension |
| semi-additive | inventory, balance | sum across entities, last value over time |
| non-additive | distinct users | recompute at the target grain |
| ratio | conversion rate | recompute numerator ÷ denominator |

## The ratio trap

```
mean of ratios = (1/n) Σ (num_i / den_i)
pooled ratio   = Σ num_i / Σ den_i
```

Averaging ratios weights every group equally regardless of size. A group of 1 with
100% and a group of 99 with 0% average to 50%, while the pooled rate is 1%.

## Slowly changing dimensions

- **Type 1**: overwrite; history is lost.
- **Type 2**: new row with validity dates; history is preserved.
- **Type 3**: previous value column; limited history.

Choose deliberately: type 1 makes last month's report change.

## Time zones

Store UTC. Report in the business zone. Fix the day boundary explicitly, because a
"day" of sales that crosses midnight UTC reconciles differently from one that
crosses local midnight.

## Conformed dimensions

Shared keys and meanings across facts. Without them, a join on "customer" silently
compares two different customer definitions.

## Versioning definitions

A metric definition is code. Version it, review it, and announce a change before
the numbers move.
