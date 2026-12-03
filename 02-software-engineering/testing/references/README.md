# References

- Myers, Sandler & Badgett, *The Art of Software Testing* — designing tests from
  failure modes rather than from code.
- Python `unittest` documentation — assertions, fixtures, discovery.
- `pytest` documentation — `raises`, markers, parametrisation, plugins.
- `coverage.py` and `mutmut`/`cosmic-ray` — the tools that complement this
  static check; neither is bundled here.

## Tool limits

`testcheck.py` finds tests with no assertion and no expected-exception context.
It cannot judge whether an assertion is *meaningful*; that requires mutation
testing or review. Report it that way.
