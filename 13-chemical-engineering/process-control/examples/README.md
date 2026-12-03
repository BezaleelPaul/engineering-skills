# Example: two tunings, one loop

```sh
python3 tools/control.py zn --k 2 --tau 10 --dead 2 --mode pid
# Kc 3  Ti 4  Td 1  (pid)
```

Ziegler-Nichols from `K = 2`, `τ = 10`, `θ = 2`. Fast, with a derivative term that
will amplify measurement noise unless the signal is filtered.

```sh
python3 tools/control.py imc --k 2 --tau 10 --dead 2 --lambda 1 --mode pi
# Kc 1.667  Ti 10
```

IMC with a 1 s closed-loop time constant. About half the gain, no derivative, and a
much gentler response — the difference between "fast on paper" and "stable on the
plant".

## The dead-time ratio

Here `θ/(θ+τ) = 0.17`: moderate. Increase the dead time to 8 s and the ratio is
0.44. ZN would still produce gains, and the loop would oscillate. The correct move
is feedforward, cascade or a slower product specification — not a third attempt at
tuning.

## What the calculator cannot see

Valve stiction, sensor noise, changing process gain and sampling rate. Each can turn
a textbook tuning into a bad loop, which is why the step response is measured before
it is trusted.
