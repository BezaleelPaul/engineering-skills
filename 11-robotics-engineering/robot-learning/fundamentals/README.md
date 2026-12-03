# Fundamentals

## Imitation versus reinforcement

| Approach | Signal | Strength | Failure |
|---|---|---|---|
| behaviour cloning | demonstrations | fast, stable | compounding error, no recovery data |
| RL | reward | can exceed demos | sample cost, reward hacking |
| hybrid | both | demos bootstrap, RL refines | complexity |

Compounding error is the core problem of cloning: a small mistake moves the policy
off the demonstration distribution, where it has no training signal.

## Success rate

```
p̂ = k / n
```

A point estimate without `n` is not a measurement. With 10 trials, 9/10 has a 95%
interval of roughly [0.60, 0.98] — compatible with a much worse policy.

## Wilson interval

Preferred over the normal approximation for rates near 0 or 1:

```
centre = (p̂ + z²/2n) / (1 + z²/n)
half   = z √(p̂(1−p̂)/n + z²/4n²) / (1 + z²/n)
```

## Comparing two policies

Use the difference and its interval. If the interval excludes zero, the difference
is established at that confidence; if it includes zero, the honest answer is
"not established", not "B is better".

## Seeds versus trials

- **Seeds** measure training stability: same data, different initialisation.
- **Trials** measure policy performance: same policy, different starts/objects.

Mixing them hides both.

## Sim-to-real

Randomise what varies in reality (lighting, friction, mass, latency), calibrate
what can be measured, and test on real hardware before quoting a rate. The
simulator's success rate is a property of the simulator until then.
