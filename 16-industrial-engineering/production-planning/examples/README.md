# Example: the buffer is the service promise

```sh
python3 tools/planning.py eoq --demand 10000 --order-cost 50 --holding 2
# EOQ 707.1  orders/year 14.1  cycle 25.8 days
```

Order about 707 units every 26 days. That is cycle stock: it minimises ordering
plus holding, and it says nothing about variability.

```sh
python3 tools/planning.py rop --daily-demand 40 --lead-days 5 \
  --demand-sd 8 --service 0.95
# reorder point 229.4  (lead demand 200.0 + safety 29.4)
```

The 200 units cover the lead time; the 29 cover the variability at 95%. At 99%:

```sh
python3 tools/planning.py safety --demand-sd 8 --lead-days 5 --service 0.99
# safety stock 41.1
```

Twelve more units for the last four points of service. Whether that is worth it
depends on the item — which is why the service level is set per class, not
globally.

## The square root

Safety stock grows with `sqrt(L)`, not with `L`. Doubling the lead time raises the
buffer by about 41%, not 100%, because independent periods partially cancel. This
is also why lengthening lead times increases risk less than linearly and why
reducing them helps less than intuition suggests.
