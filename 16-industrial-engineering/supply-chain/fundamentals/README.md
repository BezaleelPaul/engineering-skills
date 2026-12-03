# Fundamentals

## Bullwhip

A small change in retail demand becomes a large change in factory orders. Causes:

1. **Demand signal processing**: each tier forecasts from its own orders.
2. **Order batching**: large discrete orders.
3. **Price variation**: forward buying and promotions.
4. **Shortage gaming**: ordering more than needed when supply is tight.

The order-up-to model with lead time `L` and review period `T` gives

```
variance amplification = 1 + 2L/T + 2(L/T)²
```

Longer lead time or longer review amplifies; both are design choices.

## ABC segmentation

Sort items by annual value; A items are the few that carry most of the value.
Service level and review frequency follow the class:

| Class | Share of items | Policy |
|---|---|---|
| A | ~20% | frequent review, tight control |
| B | ~30% | periodic review |
| C | ~50% | simple, larger batches |

Cumulative-share rule: an item is class A while cumulative share is at or below the
A cut, B to the B cut, C beyond. A single item that alone exceeds the A cut lands in
B under this convention — a known artifact worth knowing when the distribution is
skewed.

## Inventory positioning

Put inventory where it absorbs variability for the least cost: finished goods near
the customer, components where postponement is possible, raw material where lead
times are long. The decision is total landed cost and service, not unit cost.

## Lead time

Lead time increases both inventory and amplification. Reducing it (supplier
proximity, faster changeover, information sharing) is usually the highest-leverage
lever.

## Contracts

Quantity discounts and returns change ordering behaviour. A contract that rewards
large orders creates the bullwhip it then blames on forecasting.

## Resilience

Concentration (one supplier, one port, one region) is a risk that looks like
efficiency until it is not. Dual sourcing and strategic buffers are insurance with
a measurable premium.
