# Fundamentals

## Time value

```
NPV = Σ CF_t / (1 + r)^t
```

`r` is the hurdle rate; `CF_0` is usually negative (the investment).

## Decision rules

| Metric | Use | Trap |
|---|---|---|
| NPV | primary, absolute value | needs a defensible rate |
| IRR | communication | can mislead across scales/timing |
| Payback | liquidity/risk intuition | ignores time value and later cash |

When NPV and IRR disagree, NPV wins for value; IRR is a rate, not a size.

## Lifecycle cost

Include capex, energy, maintenance, spares, downtime and end-of-life. The
cheapest purchase is frequently not the cheapest system.

## Horizon

Compare over a common horizon. Different lifetimes need replacement chains or
annualised cost.

## Sensitivity

Identify the input that could flip the decision and vary it. A single NPV number
without sensitivity is a guess with decimal places.
