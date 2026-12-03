---
name: transport-phenomena
description: Estimate heat and mass transfer without a simulation - Reynolds, Prandtl and Schmidt numbers, Dittus-Boelter and its mass analogue, boundary layers and correlations, with a runnable calculator. Use when sizing a heat exchanger tube, estimating a drying or absorption rate, or checking whether a correlation applies.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Momentum, heat and mass transport share one set of laws. This skill computes the
dimensionless groups and the transfer coefficients, and states the range where the
correlations hold.

Taxonomy subdomain: `chem.transport-phenomena` (prerequisites
`mech.fluid-mechanics`, `chem.thermodynamics`).

# 2. Prerequisite knowledge

- Viscosity, conductivity, diffusivity
- Laminar and turbulent flow
- Boundary layers
- Heat and mass transfer coefficients

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Define Re, Pr, Sc, Nu and Sh |
| 2 Intermediate | Apply correlations; estimate h and kc; check validity |
| 3 Advanced | Coupled transport, non-Newtonian, packed and multiphase |
| 4 Expert | New correlations or validated models |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/transport.py    Dittus-Boelter heat and mass transfer
tests/test_transport.py
```

Two correlations. They assume fully developed turbulent flow in a smooth circular
tube with moderate property variation; outside that, use the appropriate
correlation.

# 5. Engineering methodology

1. **Compute Re** to establish the regime.
2. **Compute Pr or Sc** for the fluid.
3. **Choose the correlation** for geometry and regime.
4. **Check the validity range** before using the result.
5. **Verify with a measurement** or a known case.

# 6. Practical implementation procedures

1. Heat transfer:

   ```sh
   python3 tools/transport.py heat --re 10000 --pr 7 --k 0.6 --d 0.05
   # Nu 79.4  h 952.7 W/m2K
   ```

2. Mass transfer:

   ```sh
   python3 tools/transport.py mass --re 10000 --sc 1000 --d 0.05 --diff 1e-9
   # Sh ...  kc ...
   ```

3. Check Re > 10,000 and L/D > 10 for Dittus-Boelter.
4. For laminar flow use the Graetz solution, not Dittus-Boelter.
5. For a packed bed use the Ergun pressure drop and the appropriate mass-transfer
   correlation.
6. Record the correlation, its range and the properties used.

**Acceptance:** regime established, correlation and range stated, properties at the
film temperature.

**Stop condition:** no correlation covers the geometry or regime — stop and measure
or simulate; a number from the wrong correlation is worse than none.
**Rollback:** keep the previous estimate until measured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| h far off | laminar flow, wrong correlation | check Re, use Graetz |
| Property variation ignored | large ΔT | evaluate at film temperature |
| Entrance effects | L/D small | entrance correction |
| Rough tube | smooth correlation | roughness correction |
| Packed bed treated as pipe | wrong geometry | Ergun and bed correlations |
| Mass and heat disagree | different Schmidt/Prandtl | use the analogy correctly |

# 8. Real-world examples

Water-like fluid at `Re = 10,000`, `Pr = 7`, `k = 0.6 W/mK`, `D = 50 mm`:
`Nu = 79.4`, `h ≈ 953 W/m²K`. That is a typical turbulent tube coefficient.

Halve the diameter and `h` roughly doubles at the same Re, because `h = Nu k/D`. The
pressure drop rises faster than that, which is the trade in compact exchangers.

# 9. Safety and reliability considerations

- Fouling reduces `h`; design with a fouling factor.
- Hot surfaces and fluids need insulation and labelling.
- Flammable fluids need grounding and compatible materials.
- Correlations outside their range can under-predict, not just mis-predict.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a tube and fluid, the learner computes Re, Nu and h and checks validity.
- A measured coefficient confirms the estimate.

# 11. Sources and attribution

- Bird, Stewart & Lightfoot, *Transport Phenomena* — the unified treatment.
- Incropera & DeWitt, *Heat and Mass Transfer* — correlations.
- `mech.fluid-mechanics` — flow and pressure drop.
- `chem.thermodynamics` — properties.

# 12. Competency requirements for progression

- **L1:** dimensionless groups.
- **L2:** correlations and validity.
- **L3:** coupled and multiphase transport.
- **L4:** new correlations with validation.
