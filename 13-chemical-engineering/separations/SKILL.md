---
name: separations
description: Choose and size a separation - relative volatility, distillation stages with Fenske, reflux and energy, absorption, extraction and membranes, with a runnable calculator. Use when a separation is specified without a stage count, when a column is energy-bound, or when choosing between distillation and an alternative.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Separation is the largest energy consumer in most chemical plants. This skill
computes the minimum stages from relative volatility and frames the energy trade
before the column is drawn.

Taxonomy subdomain: `chem.separations` (prerequisites `chem.thermodynamics`,
`chem.transport-phenomena`).

# 2. Prerequisite knowledge

- Vapour-liquid equilibrium
- Relative volatility and reflux
- Mass transfer and stage efficiency
- Energy balances

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain relative volatility and a theoretical stage |
| 2 Intermediate | Fenske stages, reflux and energy, method selection |
| 3 Advanced | Rigorous simulation, azeotropes, hybrid separations |
| 4 Expert | New separation schemes with measured energy gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/separations.py    Fenske minimum stages, required relative volatility
tests/test_separations.py
```

Shortcut methods. Real columns need stage efficiency, pressure drop, reflux policy
and rigorous VLE; the tool sets the scale and the feasibility.

# 5. Engineering methodology

1. **Check the relative volatility**; below about 1.1 distillation is expensive.
2. **Compute the minimum stages** at total reflux.
3. **Choose the reflux ratio** above the minimum; energy rises with it.
4. **Compare alternatives**: extraction, adsorption, membranes, crystallisation.
5. **Check azeotropes and pressure sensitivity** before committing.

# 6. Practical implementation procedures

1. Minimum stages:

   ```sh
   python3 tools/separations.py fenske --xd 0.95 --xb 0.05 --alpha 2.5
   # minimum stages 6.43  (ratio 361.0)
   ```

2. Required volatility for a stage count:

   ```sh
   python3 tools/separations.py alpha --stages 10 --xd 0.95 --xb 0.05
   # required alpha 1.8077
   ```

3. If α is near 1, distillation energy explodes; consider another method.
4. Add stages for the real reflux ratio (typically 1.2–1.5 × minimum).
5. Check the condenser and reboiler duties.
6. Compare total cost including energy over the plant life.

**Acceptance:** volatility and stage count stated, reflux and energy estimated,
alternative considered.

**Stop condition:** α is too close to 1 for distillation to be economic — stop and
evaluate an alternative. **Rollback:** keep the previous separation scheme until the
new one is simulated and costed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Column too short | Fenske used without reflux margin | add stages or reflux |
| Energy higher than expected | reflux too high | optimise reflux and stages |
| Product off-spec | azeotrope | pressure-swing or entrainer |
| Column floods | hydraulic limit | diameter and internals |
| Stages counted as trays | efficiency ignored | overall efficiency |
| Distillation chosen by default | alternatives not evaluated | compare energy and cost |

# 8. Real-world examples

Separating 95% from 5% with `α = 2.5` needs at least 6.4 theoretical stages at total
reflux. A real column runs at 1.3× minimum reflux and 1.2× minimum stages — eight
trays with an efficiency factor.

Drop α to 1.2 and the minimum stages rise to about 32. The reboiler duty rises with
reflux, and distillation stops being the obvious choice.

# 9. Safety and reliability considerations

- Flammable products need inerting, grounding and relief.
- Vacuum columns need attention to air ingress.
- Azeotropes can produce off-spec product silently.
- Energy failure (steam, cooling) is a design case.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a feed and product, the learner computes stages and compares methods.
- A rigorous simulation confirms the shortcut estimate.

# 11. Sources and attribution

- Seader, Henley & Roper, *Separation Process Principles*.
- McCabe, Smith & Harriott, *Unit Operations of Chemical Engineering*.
- `chem.thermodynamics` — VLE.
- `chem.transport-phenomena` — mass transfer.

# 12. Competency requirements for progression

- **L1:** relative volatility and stages.
- **L2:** Fenske, reflux, method selection.
- **L3:** rigorous simulation and hybrid schemes.
- **L4:** new schemes with measured energy gains.
