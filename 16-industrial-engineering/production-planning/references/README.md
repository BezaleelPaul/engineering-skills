# References

- Silver, Pyke & Thomas, *Inventory and Production Management* — EOQ, service levels.
- Hopp & Spearman, *Factory Physics* — variability and buffers.
- `ind.operations-research` — optimisation behind the models.
- `ind.supply-chain` — multi-echelon and bullwhip.
- `ind.lean-manufacturing` — flow and pull.

## Tool limits

`planning.py` computes EOQ, safety stock and ROP for a single item with stationary
demand and independent periods. It does not model seasonality, promotions,
stochastic lead times, quantity discounts or multi-level BOMs. It sets a defensible
baseline; the policy still has to be measured over a cycle.
