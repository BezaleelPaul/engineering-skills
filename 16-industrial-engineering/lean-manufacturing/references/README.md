# References

- Womack & Jones, *Lean Thinking* — the five principles.
- Rother & Shook, *Learning to See* — value-stream mapping.
- Nakajima, *Introduction to TPM* — OEE.
- `ind.production-planning` — inventory and scheduling.
- `ind.operations-research` — optimisation behind balancing.

## Tool limits

`lean.py` computes takt, a first-fit balance and OEE from supplied factors. It does
not model variation, breakdowns, changeovers or operator availability, and first-fit
is not an optimal balance. It makes the pace and the loss visible; the line still
has to be measured.
