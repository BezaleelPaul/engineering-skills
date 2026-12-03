# Fundamentals

## The loop chain

```
sense → condition → convert → compute → drive → actuate
```

Every stage adds latency and noise. The budget is the sum, plus jitter.

## Sampling

The control period should be at least ~10× faster than the closed-loop bandwidth
as a starting rule. Slower sampling adds phase lag and destabilises the loop.

## Jitter

Average latency is not enough. A loop that is usually 4 ms but occasionally 15 ms
misses deadlines. Measure worst case with a GPIO toggle.

## Noise and grounding

Motor currents and digital edges couple into analog sensing. Single-point
grounding, separate power rails, bulk capacitance and shielded sensor cables are
the standard mitigations.

## Safe state

Watchdog expiry, overcurrent and loss of sensor must each lead to a defined safe
state — usually outputs disabled, brakes engaged.
