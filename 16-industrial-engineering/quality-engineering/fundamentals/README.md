# Fundamentals

## Variation

- **Common cause**: inherent, stable, addressed by changing the process.
- **Special cause**: sporadic, addressed by finding the event.

## Control limits vs specification

Control limits come from the process (mean ± 3σ). Specification limits come from
the customer/design. Confusing them is the classic SPC error.

## Capability

```
Cp  = (USL − LSL) / (6σ)
Cpk = min((USL − μ)/(3σ), (μ − LSL)/(3σ))
```

Cp measures spread; Cpk also penalises off-centre processes. A process can have
Cp 2.0 and Cpk 0.8 if it is far from the target.

| Cpk | Interpretation |
|---|---|
| ≥ 1.67 | capable, comfortable |
| 1.33–1.67 | capable |
| 1.0–1.33 | marginal |
| < 1.0 | not capable |

## Measurement systems

Gauge R&R separates repeatability and reproducibility. If the gauge consumes more
than ~30% of the tolerance, improvement in the process cannot be seen.

## Corrective action

Root cause → action → verification run → standard work. Without the last step the
improvement decays.
