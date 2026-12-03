# References

- Sedra & Smith, *Microelectronic Circuits* — configurations, GBW, slew.
- Horowitz & Hill, *The Art of Electronics* — practical design and pitfalls.
- TI/ADI application notes — stability, noise, capacitive loads.
- `ee.circuit-fundamentals` — the passive network around the op-amp.

## Tool limits

`opamp.py` uses ideal gain and first-order bandwidth. It does not model offset,
bias current, noise, output swing limits or stability; each needs datasheet data
and often a bench measurement.
