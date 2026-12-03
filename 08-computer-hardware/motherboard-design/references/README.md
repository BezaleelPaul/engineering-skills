# References

- Bogatin, *Signal and Power Integrity: Simplified*.
- `el.pcb-design` — layout and impedance.
- `ee.power-electronics` — converters.
- `hw.thermal-mechanical` — thermal path.
- `hw.memory-systems` — routing to memory.

## Tool limits

`board.py` computes VRM per-phase current, margins and a rail power total. It does
not model PDN impedance, transient response, ripple, crosstalk or thermal spreading.
It settles the budget arithmetic; simulation and bench measurement settle the
design.
