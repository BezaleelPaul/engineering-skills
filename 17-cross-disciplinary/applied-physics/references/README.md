# References

- *The Feynman Lectures on Physics*, Vol. I (mechanics, energy) and Vol. II
  (electromagnetism) — the reasoning style this skill follows.
- NIST SI Brochure, 9th edition — authoritative unit definitions and prefixes.
- NIST SP 811 — practical unit conversion guidance.
- Any component datasheet — the only authority for absolute maximum ratings,
  which dimensional analysis cannot check.

## Tool scope

`tools/quantities.py` knows a deliberately small unit set (SI base, common
derived, and the imperial units engineers actually meet). It has no currency,
log units (dB, pH) or temperature offsets; those need explicit treatment, not a
factor.
