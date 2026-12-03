# Fundamentals

## First-order plus dead time

```
G(s) = K e^(−θs) / (τs + 1)
```

`K` process gain, `τ` time constant, `θ` dead time. Fit it from a step test.

## Dead-time ratio

```
θ / (θ + τ)
```

Small means easy control; large means the loop must be slow or the disturbance
must be handled elsewhere. No tuning rule removes dead time.

## Ziegler-Nichols (reaction curve)

```
P:   Kc = τ/(Kθ)
PI:  Kc = 0.9 τ/(Kθ), Ti = 3.3θ
PID: Kc = 1.2 τ/(Kθ), Ti = 2θ,   Td = 0.5θ
```

Aggressive by design: fast response, modest robustness. A starting point, not a
final answer.

## IMC

```
Kc = τ / (K(λ + θ)),  Ti = τ
```

`λ` sets the closed-loop speed. Larger `λ` is slower and more robust; the tuning is
one explicit knob instead of a rule's opinion.

## Anti-windup

When the output saturates, stop integrating (or back-calculate). Without it, the
controller accumulates error and overshoots when the valve recovers.

## Cascade and feedforward

- **Cascade**: an inner fast loop rejects disturbances before the outer loop sees
  them.
- **Feedforward**: measure the disturbance and act before the error appears.

Both beat retuning when the problem is structural.

## Sampling

Sample fast enough relative to `τ` and `θ` — a common rule is at least 5–10 samples
per dead time. A slow scan makes a good controller look bad.

## Valve characteristics

Equal-percentage and linear valves have different gain at different lifts. A loop
tuned at mid-lift can oscillate at low lift.
