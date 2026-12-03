# References

- Erickson & Maksimovic, *Fundamentals of Power Electronics* — topologies, duty,
  losses.
- Mohan, Undeland & Robbins, *Power Electronics* — devices and converters.
- TI/ADI application notes — thermal and layout practice.
- `ee.magnetics` — inductor design and loss.

## Tool limits

`converter.py` computes ideal duty and first-order conduction/switching loss. It
does not model diode recovery, gate charge, core loss, dead time, control-loop
behaviour or layout parasitics.
