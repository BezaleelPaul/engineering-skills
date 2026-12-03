# References

- IPC-2221 (generic) and IPC-2222 (rigid boards) — design requirements,
  including controlled impedance.
- IPC-2141 — the impedance formulas used here (approximations; field solvers
  differ).
- KiCad documentation — stackup editor, design rules, fabrication outputs.
- Bogatin, *Signal and Power Integrity — Simplified* — return path and
  transmission-line intuition.

## Verify before fabrication

Ask the fabricator for: stackup drawing with measured dielectric thickness, εr at
the test frequency, etch compensation, and a TDR coupon report. A controlled
impedance note without a coupon is unverifiable.
