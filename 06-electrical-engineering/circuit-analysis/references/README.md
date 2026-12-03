# References

- Horowitz & Hill, *The Art of Electronics*, 3rd ed. — design rules of thumb,
  loading, power derating.
- MIT OCW 6.002 — nodal/mesh analysis and transient response.
- Component datasheets — the only authority for absolute maximum ratings,
  input leakage and sampling capacitance.

## Verification loop

Hand calculation → `tools/divider.py` → SPICE (optional) → measurement. Any
disagreement is investigated, not averaged away.
