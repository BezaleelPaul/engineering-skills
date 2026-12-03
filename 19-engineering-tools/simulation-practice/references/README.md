# References

- Roache, *Verification and Validation in Computational Science and Engineering*
  — the GCI formulation and its caveats.
- ASME V&V 10/20 — verification, validation and uncertainty quantification.
- `res.statistics` — comparing validated results with experiment.

## Tool limits

The analyser assumes uniform refinement and a single dominant error term. It
cannot detect oscillatory convergence, multiple error sources, or a wrong model.
Those need a verification case with a known answer.
