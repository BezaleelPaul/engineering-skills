# Fundamentals

## Verification and validation

- **Verification**: are we solving the equations right? (code correctness,
  discretisation error)
- **Validation**: are we solving the right equations? (model vs reality)

A simulation can be verified and still wrong about the world.

## Order of accuracy

For a scheme of order `p`, error scales as `C h^p`. Halving `h` reduces error by
`2^p`: 2× for first order, 4× for second.

## Three-grid estimate

With uniform refinement ratio `r` and errors `e_coarse`, `e_fine`:

```
p ≈ ln(e_coarse / e_fine) / ln(r)
```

The tool applies this to the last three solutions.

## Richardson extrapolation

```
v_exact ≈ v_fine + (v_fine − v_mid) / (r^p − 1)
```

The extrapolated value is the best estimate; it is not a measurement.

## GCI

The Grid Convergence Index turns the change between grids into an uncertainty:

```
GCI = Fs · |(v_fine − v_mid) / v_fine| / (r^p − 1)
```

`Fs = 1.25` for a three-grid study. Report it alongside the value.

## Asymptotic range

The estimate assumes the grids are fine enough that the leading error term
dominates. If `p` disagrees with theory, refine further before concluding.
