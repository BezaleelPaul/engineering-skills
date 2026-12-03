# References

- Bushnell & Agrawal, *Essentials of Electronic Testing*.
- Abramovici et al., *Digital Systems Testing and Testable Design*.
- `semi.verification` — functional verification.
- `el.hardware-verification` — board-level test.
- `semi.yield-reliability` — escapes and reliability.

## Tool limits

`dft.py` computes scan test time and a coverage ratio from supplied counts. It does
not run ATPG, model fault coverage or account for compression and diagnosis. It
prices the architecture; the ATPG report and field data supply the evidence.
