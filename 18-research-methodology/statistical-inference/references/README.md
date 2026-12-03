# References

- Casella & Berger, *Statistical Inference* — estimation, hypothesis tests,
  intervals. The theory behind every step.
- Wasserstein & Lazar, *The ASA Statement on p-Values* — six principles for
  reporting; used to justify CI-first reporting.
- `statsmodels` documentation — practical implementations of t-tests, proportion
  tests and power analysis for verification.
- Kohavi, Tang & Xu, *Trustworthy Online Controlled Experiments* — industrial
  practice for A/B tests, sample-ratio mismatch and guardrail metrics.

## Note on the tool

`tools/power.py` uses the normal approximation. For small n or proportions near
0/1, verify with an exact test (Fisher) or a simulation before committing budget.
