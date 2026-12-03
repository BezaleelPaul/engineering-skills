# Fundamentals

## Two kinds of stock

- **Cycle stock**: the average inventory from ordering in batches.
- **Safety stock**: the buffer against variability.

They have different drivers and different fixes. EOQ sets the cycle; the service
level sets the buffer.

## EOQ

```
EOQ = sqrt(2 D S / H)
```

`D` annual demand, `S` cost per order, `H` holding cost per unit per year. The
optimum balances ordering and holding; it is flat near the minimum, so a rough
estimate is usually good enough.

## Safety stock

```
SS = z × σ_d × sqrt(L)
```

`z` from the service level, `σ_d` the demand standard deviation per period, `L`
the lead time in periods. The square root assumes independent periods; correlated
demand needs the full variance.

## Reorder point

```
ROP = d × L + SS
```

The level that triggers an order so it arrives before the buffer is consumed.

## Service level

The probability of not stocking out during a cycle. 95% means one cycle in twenty
short; 99% costs much more buffer. Choose per item class, not globally.

## MRP and capacity

MRP explodes demand through the bill of materials and offsets by lead time. The
result must be checked against capacity: an unbuildable plan is a forecast with a
schedule attached.

## Aggregate planning

Level (constant output, inventory absorbs), chase (output follows demand) or mix.
The choice trades inventory, overtime and hiring.

## Variability

Queueing and inventory are both variability buffers. Reducing variability (lead
time, demand, yield) reduces the stock needed for the same service.
