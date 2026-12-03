---
name: emc
description: Get a product through EMC - emission and immunity limits, LC filter corners and attenuation, common-mode versus differential noise, grounding and shielding, and compliance margin with distance conversion, with a runnable calculator. Use when a pre-scan fails, when choosing a filter for a switching supply, or when a 3 m result must be compared with a 10 m limit.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

EMC is two requirements: do not emit too much, and survive what arrives. Both are
measured against a limit at a stated distance and bandwidth, and a pass with no
margin is a coin flip in production. This skill makes the margin explicit.

Taxonomy subdomain: `el.emc` (prerequisite `el.signal-integrity`).

# 2. Prerequisite knowledge

- dB, decibels and logarithmic ratios
- Passive filters and resonance
- Grounding, return paths and shielding
- Common-mode and differential signals

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain emissions, immunity and the relevant limits |
| 2 Intermediate | Design a filter, preview margin, plan a pre-compliance scan |
| 3 Advanced | Debug a failing scan; fix layout, shielding and grounding |
| 4 Expert | EMC-by-design methods or compliance strategies across products |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/emc.py    LC corner and attenuation, margin, distance conversion
tests/test_emc.py
```

Arithmetic for planning. Real compliance needs a calibrated test house, the right
antenna and the standard's exact conditions; this tool keeps the budget honest
before the scan.

# 5. Engineering methodology

1. **Identify the standard and the limit**: radiated or conducted, distance,
   detector, bandwidth.
2. **Find the noise source**: switching frequency and its harmonics, clocks,
   edges.
3. **Filter at the source**, close to it, with a short return path.
4. **Keep the margin**: design for 6 dB, not 0 dB; production varies.
5. **Pre-scan early**, then fix the top offender, not everything at once.

# 6. Practical implementation procedures

1. Compute the filter corner:

   ```sh
   python3 tools/emc.py filter --l 10e-6 --c 1e-6 --f 1e6
   # fc 50329.2 Hz
   # attenuation 51.9 dB at 1000000.0 Hz
   ```

2. Check the margin against the limit:

   ```sh
   python3 tools/emc.py margin --limit 40 --measured 45
   # margin -5.0 dB  FAIL
   ```

3. Convert a measurement at 3 m to a 10 m limit:

   ```sh
   python3 tools/emc.py distance --value 45 --from 3 --to 10
   # 45.0 dB at 3 m -> 34.5 dB at 10 m
   ```

4. Choose the filter order from the attenuation needed and the frequency gap.
5. Fix the layout: minimise the high-di/dt loop, keep the return under the trace.
6. Pre-scan; fix the largest offender; repeat.

**Acceptance:** limit and distance stated, filter attenuation sufficient, margin
≥6 dB at pre-scan, layout reviewed.

**Stop condition:** the required attenuation needs a filter whose size or cost is
unacceptable — stop and change the switching topology or the layout.
**Rollback:** keep the last compliant build until the new one pre-scans clean.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Fails at one harmonic | filter corner too close | lower fc or add a notch |
| Pass on the bench, fail in chamber | layout or cable antenna | fix return path, ferrite |
| Margin 1 dB | designed to the limit | 6 dB design margin |
| Filter ineffective | long leads to the filter | place at the source |
| Radiated, not conducted | cable common mode | common-mode choke, shield |
| Immunity failure | no TVS/filter on I/O | protect and filter ports |
| Distance mismatch | 3 m vs 10 m limit | convert before comparing |

# 8. Real-world examples

A 10 µH / 1 µF filter has a corner at 50.3 kHz and gives 51.9 dB at 1 MHz — two
decades above the corner at 40 dB/decade. That is enough to move a 1 MHz harmonic
from failing to passing, provided the filter is at the source and the return path
is short.

A measurement of 45 dBµV/m at 3 m converts to 34.5 dBµV/m at 10 m. Comparing 45
against a 40 dBµV/m limit at 10 m without converting is the wrong comparison in
both directions.

# 9. Safety and reliability considerations

- EMC is a legal requirement in most markets; a pass is evidence, not an opinion.
- Immunity matters for safety: an reset or a spurious actuation under RF is a
  hazard.
- Production variation and ageing can eat the margin; 6 dB is a floor.
- Keep the test report with the build configuration it measured.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a source spectrum and a limit, the learner chooses a filter and states the
  margin.
- A pre-compliance scan confirms the calculation within measurement uncertainty.

# 11. Sources and attribution

- CISPR 32 / CISPR 11 — emission limits for multimedia and industrial equipment.
- IEC 61000-4 series — immunity tests.
- Ott, *Electromagnetic Compatibility Engineering* — filters, grounding, shielding.
- `el.signal-integrity` — return paths and transmission lines.

# 12. Competency requirements for progression

- **L1:** explain emissions, immunity and limits.
- **L2:** filter design, margin, distance conversion, pre-scan.
- **L3:** debug a failing scan and fix layout/grounding.
- **L4:** EMC-by-design across a product line.
