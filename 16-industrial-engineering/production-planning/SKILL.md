---
name: production-planning
description: Plan inventory and production with numbers - EOQ, reorder point, safety stock from a service level, MRP and capacity, with a runnable calculator. Use when stockouts and excess stock happen together, when a reorder point is a guess, or when a service-level target has no inventory behind it.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Production planning balances three quantities: what customers need, what is in
stock, and what the line can make. This skill computes the inventory policy and
connects it to capacity.

Taxonomy subdomain: `ind.production-planning` (prerequisite
`ind.operations-research`).

# 2. Prerequisite knowledge

- Demand and lead time
- Holding and ordering costs
- Statistics: standard deviation, normal quantile
- Capacity and bills of material

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute a reorder point and explain safety stock |
| 2 Intermediate | EOQ, service-level safety stock, MRP and capacity check |
| 3 Advanced | Multi-echelon, stochastic lead times, S&OP |
| 4 Expert | Planning systems with measured service and cost gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/planning.py    EOQ, safety stock, reorder point
tests/test_planning.py
```

Single-item, stationary demand. Real planning has seasonality, promotions,
supplier variability and multi-level BOMs; the fundamentals name them, and the
calculator gives the baseline.

# 5. Engineering methodology

1. **Separate deterministic and stochastic**: cycle stock from EOQ, buffer stock
   from variability.
2. **State the service level** and where it comes from.
3. **Use lead-time demand variability**, not daily variability alone.
4. **Check capacity** against the plan; an unbuildable plan is fiction.
5. **Review the policy on evidence**: stockouts and excess together mean the
   policy, not the forecast, is wrong.

# 6. Practical implementation procedures

1. Compute the economic order quantity:

   ```sh
   python3 tools/planning.py eoq --demand 10000 --order-cost 50 --holding 2
   # EOQ 707.1  orders/year 14.1  cycle 25.8 days
   ```

2. Compute safety stock for a service level:

   ```sh
   python3 tools/planning.py safety --demand-sd 8 --lead-days 5 --service 0.95
   # safety stock 29.4  z 1.645
   ```

3. Compute the reorder point:

   ```sh
   python3 tools/planning.py rop --daily-demand 40 --lead-days 5 \
     --demand-sd 8 --service 0.95
   # reorder point 229.4  (lead demand 200.0 + safety 29.4)
   ```

4. Check the plan against capacity; level, chase or mix.
5. Review service and inventory together; improve the policy, not just the forecast.
6. Record demand window, lead time and service assumption.

**Acceptance:** EOQ, safety stock and ROP computed; capacity checked; assumptions
recorded.

**Stop condition:** the required service level cannot be met within the capacity or
cash constraint — stop and change the lead time or the service promise.
**Rollback:** keep the previous policy until the new one is measured over a full
cycle.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Stockouts and excess together | wrong mix, not wrong total | ABC and policy per class |
| Service level missed | safety stock on daily, not lead-time demand | σ over lead time |
| Inventory too high | service level too high for the class | tiered service |
| EOQ ignores supplier minimum | model omits constraint | add the minimum order |
| Forecast improved, inventory unchanged | policy not updated | review ROP and EOQ |
| Plan not buildable | capacity ignored | capacity check |
| One supplier causes all stockouts | single source | dual source or buffer |

# 8. Real-world examples

Annual demand 10,000, order cost 50, holding 2 per unit-year:

```
EOQ = sqrt(2 × 10000 × 50 / 2) ≈ 707 units, 14 orders a year
```

Daily demand 40 with lead time 5 and daily SD 8 at 95% service:

```
safety = 1.645 × 8 × √5 ≈ 29.4
ROP = 40×5 + 29.4 ≈ 229.4
```

The 29 units are the price of the 95% promise. At 99% the same inputs need about 41
units — the service level is a cost decision, not a free setting.

# 9. Safety and reliability considerations

- Stockouts of critical spares stop production; classify by consequence.
- Long lead times increase both inventory and risk; shorten where possible.
- Supplier concentration is a planning risk, not just a purchasing one.
- Forecasts are wrong; the safety stock is what makes the plan robust.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given demand and lead time, the learner computes EOQ, safety stock and ROP.
- The policy is measured over a cycle against service and inventory targets.

# 11. Sources and attribution

- Silver, Pyke & Thomas, *Inventory and Production Management* — EOQ and service levels.
- Hopp & Spearman, *Factory Physics* — variability and buffers.
- `ind.operations-research` — optimisation foundation.
- `ind.lean-manufacturing` — flow and pull.

# 12. Competency requirements for progression

- **L1:** reorder point and safety stock concept.
- **L2:** EOQ, service-level stock, capacity check.
- **L3:** multi-echelon and stochastic lead times.
- **L4:** planning systems with measured gains.
