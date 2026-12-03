# Fundamentals

## Gradient descent

```
θ ← θ − η · ∇L(θ)
```

`η` is the learning rate. Too small: slow, may look flat. Too large: the update
overshoots and the loss grows until it overflows.

## Why scaling matters

For a linear model, the gradient with respect to `w` scales with the magnitude of
the features. Features spanning 0–1000 produce gradients a thousand times larger
than features spanning 0–1, so one global learning rate cannot suit both. Divide
by the standard deviation (and subtract the mean) to put every feature on the
same footing.

## Reading the curve

| Shape | Meaning | Action |
|---|---|---|
| steep drop, then flat | healthy convergence | stop or tune capacity |
| flat from the start | LR too small or no signal | raise LR, check data |
| decreasing, then rising | LR too high | lower LR |
| spikes then NaN | numerical instability | lower LR, check loss |
| train ↓, validation ↑ | overfitting | regularise, more data |

## Divergence

A run is divergent when the loss is non-finite or exceeds a large threshold
(1e12 here). The tool stops and returns exit 1 rather than reporting the resulting
weights as a model.

## Determinism

Fixed data, fixed initialisation (zeros here), fixed order of operations. Real
deep learning adds randomness; then seed and record it, or the result is not
reproducible.
