# Example: audit a draft review

```markdown
# Summary
The paper presents a cache design and evaluates three benchmarks with a clear method.

# Strengths
Section 3 describes the pipeline well and Figure 2 compares the baselines.

# Weaknesses
Line 210 lacks variance across runs, which weakens the speedup claim.

# Recommendation
Major revision.
```

```sh
python3 tools/review_check.py audit review.md
# completeness 95/100  words 47  locations 3
# recommendation: major revision
#   warning recommendation   section is very short; expand the reasoning
```

## What to fix

The recommendation is a verdict without a path. Add what would change it:
"Major revision: rerun Section 4 with five seeds and report variance; if the
speedup survives, the contribution is publishable."

## What the tool cannot tell you

It cannot judge whether the cache design is sound or whether the baseline is
fair. It only confirms the review is structured, grounded and civil — the
mechanical part that is easy to get wrong under time pressure.
