# References

- Cullity & Stock, *Elements of X-ray Diffraction* — Bragg geometry, indexing,
  strain and instrumental effects.
- Leng, *Materials Characterization* — SEM, EDS, thermal analysis.
- ICDD/COD databases — reference patterns for identification.
- `mat.crystal-structure` — the structure the pattern reflects.

## Tool limits

`xrd.py` computes geometry for cubic crystals. It does not identify phases,
handle non-cubic symmetry, or quantify phase fractions; those require databases,
expert analysis, and often Rietveld refinement.
