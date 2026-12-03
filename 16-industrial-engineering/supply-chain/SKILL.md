---
name: supply-chain
description: See why demand amplifies upstream - bullwhip variance ratios, lead time and review period, ABC segmentation and inventory positioning, with a runnable calculator. Use when orders swing more than sales, when every tier holds more stock than the last, or when a segmentation is needed before a policy.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A supply chain is a sequence of decisions made with delayed, distorted
information. This skill quantifies the amplification and segments the inventory so
the policy matches the item.

Taxonomy subdomain: `ind.supply-chain` (prerequisite `ind.operations-research`).

# 2. Prerequisite knowledge

- Demand and lead time
- Inventory policy
- Statistics of variance
- Contracts and incentives

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Measure the bullwhip ratio for a link |
| 2 Intermediate | Segment by ABC/criticality; position inventory; reduce lead time |
| 3 Advanced | Multi-echelon optimisation, contracts, resilience design |
| 4 Expert | Network designs with measured service and cost gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/supply.py    bullwhip amplification, ABC classification
tests/test_supply.py
```

Order-up-to model for bullwhip; cumulative-share ABC. Real networks have multiple
products, correlated demand and contract terms; the tool gives the mechanism and
the magnitude.

# 5. Engineering methodology

1. **Measure demand and orders** at each tier; the ratio is the amplification.
2. **Reduce the causes**: lead time, batch size, forecast distortion, shortage
   gaming.
3. **Segment** by value and criticality before setting a policy.
4. **Position inventory** where it absorbs the most variability for the least cost.
5. **Share information** where it shortens the effective lead time.

# 6. Practical implementation procedures

1. Compute the amplification for a lead time and review period:

   ```sh
   python3 tools/supply.py bullwhip --lead 2 --review 1
   # variance amplification 13.00x  (L/T 2.00)
   ```

2. Halve the lead time and recompute; the ratio falls sharply.
3. Segment inventory:

   ```sh
   python3 tools/supply.py abc --values "100,50,30,10,5,5"
   # A 2  B 2  C 2
   ```

4. Set service levels per class; A items justify buffer, C items usually do not.
5. Reduce batch sizes and review periods to cut amplification.
6. Test the network on a demand shock, not only on steady state.

**Acceptance:** amplification measured, causes named, segmentation done, inventory
position justified.

**Stop condition:** the amplification is driven by a commercial incentive (batch
discount, quarterly targets) — stop; a technical fix will not remove it.
**Rollback:** keep the previous network and policy until the new one is measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Orders swing more than sales | bullwhip | shorter lead time, smaller batches |
| Every tier blames the next | no shared demand data | share POS data |
| Shortage then glut | shortage gaming | allocate on history, not orders |
| Same policy for all items | no segmentation | ABC and criticality |
| Inventory pushed upstream | cost-only decision | total landed cost |
| Supplier failure stops the line | single source | dual source or buffer |
| Metrics per tier | local optima | measure the chain |

# 8. Real-world examples

With a two-period lead time and a one-period review, the order-up-to policy
amplifies demand variance by `1 + 2·2 + 2·4 = 13×`. A retailer sees mild variation;
the supplier sees a swing thirteen times larger. Shortening the lead time to one
period gives `1 + 2 + 2 = 5×`; shortening further approaches 1×.

That is the mechanism behind "the factory is much more volatile than the shop". It
is arithmetic plus delay, not a character flaw in the buyer.

# 9. Safety and reliability considerations

- Critical spares need service levels set by consequence, not cost.
- Concentration risk (single source, single region) is a supply-chain property.
- Counterfeit and provenance risk grow with tier depth.
- Contracts can create the behaviour the chain then suffers from.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a network, the learner computes amplification and proposes the lever.
- A demand shock test shows how the policy behaves.

# 11. Sources and attribution

- Lee, Padmanabhan & Whang (1997), *The Bullwhip Effect in Supply Chains*.
- Chen et al. (2000), *Quantifying the Bullwhip Effect*.
- Chopra & Meindl, *Supply Chain Management* — segmentation and positioning.
- `ind.production-planning` — the single-item policy.

# 12. Competency requirements for progression

- **L1:** measure amplification.
- **L2:** segmentation, positioning, lead-time reduction.
- **L3:** multi-echelon and contracts.
- **L4:** network designs with measured gains.
