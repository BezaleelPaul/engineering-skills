# References

- Lee, Padmanabhan & Whang (1997) — the bullwhip effect.
- Chen et al. (2000) — quantifying it under order-up-to.
- Chopra & Meindl, *Supply Chain Management* — segmentation and positioning.
- `ind.production-planning` — the single-item policy.
- `ind.lean-manufacturing` — flow and pull.

## Tool limits

`supply.py` computes the order-up-to amplification and a cumulative-share ABC
classification. It does not model multi-product networks, correlated demand,
capacity constraints, contract terms or stochastic lead times. It names the
mechanism and its magnitude; the network still needs measurement.
