---
name: sustainability
description: Compare options on lifecycle energy and carbon with an explicit boundary - functional unit, emission factors, operational versus embodied impact and carbon payback, with a runnable calculator. Use when comparing designs or equipment, writing an environmental claim, or checking whether an efficiency upgrade pays back in carbon.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An environmental claim is only as good as its boundary. This skill fixes the
functional unit, states what is included, and computes the comparison so a reader
can check it.

Taxonomy subdomain: `xd.sustainability` (prerequisite `xd.systems-thinking`).

# 2. Prerequisite knowledge

- Lifecycle assessment phases (ISO 14040/14044)
- Functional unit and system boundary
- Emission factors and their sources
- Embodied vs operational impact

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Estimate energy and carbon for a product with a stated factor |
| 2 Intermediate | Compare options on a functional unit; compute carbon payback |
| 3 Advanced | Full LCA, circularity and trade-off analysis with uncertainty |
| 4 Expert | Methods or designs with verified impact reduction |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/carbon.py    emissions, comparison, carbon payback
tests/test_carbon.py
```

Arithmetic with user-supplied factors. It does not contain a database; the factor
and its source are part of the claim.

# 5. Engineering methodology

1. **Define the functional unit**: "one hour of operation", "one delivered
   package", "one year of service".
2. **Draw the boundary**: operational only, or cradle-to-grave.
3. **Use a sourced factor**, with region and year.
4. **Compare like with like**; embodied impact is a one-off, operational is
   per-year.
5. **Report the payback** when embodied impact buys operational savings.
6. **State what is excluded** (transport, disposal, rebound effects).

# 6. Practical implementation procedures

1. Write the functional unit and boundary.
2. Estimate annual energy and apply the factor:

   ```sh
   python3 tools/carbon.py emissions --kwh 1200 --factor 0.71
   # 852.0 kg CO2e for 1200 kWh at 0.71 kg/kWh
   ```

3. Compare options:

   ```sh
   python3 tools/carbon.py compare --a 1200 --b 800 --factor 0.71
   # A 852.0 kg  B 568.0 kg  saved 284.0 kg
   ```

4. If the efficient option has embodied impact, compute payback:

   ```sh
   python3 tools/carbon.py payback --embodied 500 --annual 180
   # carbon payback 2.78 years
   ```

5. State the factor source, region, year and boundary in the claim.

**Acceptance:** functional unit and boundary stated, sourced factor, like-for-like
comparison, payback where relevant.

**Stop condition:** the comparison boundary differs between options — stop; the
numbers are not comparable. **Rollback:** none; keep the calculation with the
claim.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "Zero emissions" | operational boundary only | state boundary; include embodied |
| Factor without source | arbitrary number | cite source, region, year |
| Grid factor too low | old or optimistic data | use current regional factor |
| Efficient option "wins" immediately | ignored embodied impact | compute carbon payback |
| Rebound effect missing | efficiency lowers cost, raises use | note it or model it |
| Units mixed | kWh vs MWh | convert before multiplying |

# 8. Real-world examples

Two devices: 1200 kWh/year vs 800 kWh/year at 0.71 kg CO2e/kWh:

```
A 852 kg   B 568 kg   saved 284 kg/year
```

If B carries 500 kg of extra embodied carbon, its payback is 500/284 ≈ 1.76
years. Over a 10-year life the saving is real; over a 1-year replacement cycle it
is not. The boundary and lifetime decide the answer.

# 9. Safety and reliability considerations

- Environmental claims can be regulated; avoid "carbon neutral" without offsets
  and evidence.
- Use regional grid factors and state the year.
- Include transport and end-of-life when the claim implies cradle-to-grave.
- Rebound effects can erase savings; mention them for policy-relevant claims.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given two options, the learner states unit, boundary, factor source and payback.
- A reviewer can recompute the numbers from the stated inputs.

# 11. Sources and attribution

- ISO 14040/14044 — LCA principles and requirements.
- GHG Protocol — corporate and product accounting.
- McDonough & Braungart, *Cradle to Cradle* — circularity framing.

# 12. Competency requirements for progression

- **L1:** estimate with a stated factor.
- **L2:** compare on a functional unit and compute payback.
- **L3:** full LCA and uncertainty.
- **L4:** verified impact reduction.
