# Fundamentals

## Bayes update

```
posterior ∝ likelihood × prior
```

For Gaussians this reduces to a weighted average, and the weight is the Kalman
gain.

## Kalman gain (1D)

```
K = P / (P + R)
x̂ = x + K(z − x)
P̂ = (1 − K)P
```

`P` is prediction uncertainty, `R` measurement uncertainty. K near 1 trusts the
measurement; near 0 trusts the prediction.

## Process noise

`Q` is added to `P` each predict step. Too small → lag; too large → jitter.

## Consistency

The normalised innovation `(z − x)/√(P + R)` should have variance ≈ 1 over many
samples. A value far from 1 means Q or R is wrong.

## Sensors

Encoders give relative motion and drift; IMUs give rates and bias; cameras give
bearing and rich features. Each needs calibration and a noise model.
