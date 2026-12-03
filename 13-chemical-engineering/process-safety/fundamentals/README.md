# Fundamentals

## Layers of protection

In order of preference:

1. **Inherent safety**: eliminate or reduce the hazard.
2. **Passive**: containment, relief, fire protection.
3. **Active**: trips, interlocks, control.
4. **Procedural**: procedures, training.

Each layer reduces the frequency or the consequence; the first is the most reliable
because it cannot fail.

## LOPA

```
mitigated frequency = initiating frequency × Π PFD_i
```

Independent protection layers each have a probability of failure on demand. The
scenario meets the target when the product is at or below it.

## Independence

A layer is independent when its failure is not coupled to the initiating event or to
another layer. Shared sensors, shared power, shared software and shared impulse
lines break independence.

## SIL

| SIL | PFD | RRF |
|---|---|---|
| 1 | 1e-1–1e-2 | 10–100 |
| 2 | 1e-2–1e-3 | 100–1,000 |
| 3 | 1e-3–1e-4 | 1,000–10,000 |
| 4 | 1e-4–1e-5 | 10,000–100,000 |

The PFD is only credible with the proof-test interval and diagnostics that support
it.

## Proof testing

A safety function is only as good as its test. Test the sensor, logic and final
element, and record the result.

## Relief

Size for the worst credible scenario: runaway, blocked outlet, external fire, utility
failure. The relief case is a scenario, not a flow rate.

## HAZOP

A structured review of deviations (no, more, less, reverse, as well as, part of,
other than) against guide words. It finds the scenarios that LOPA then quantifies.

## Management of change

Any change to the process, equipment or control invalidates the analysis until it is
reviewed. Most serious incidents involve a change that was not assessed.
