# References

- PCI-SIG specifications — generations, encoding, protocol.
- Hennessy & Patterson, *Computer Architecture* — I/O.
- `el.signal-integrity` — the channel.
- `sys.networking` — packets and topology.
- `hw.motherboard-design` — routing the lanes.

## Tool limits

`bus.py` computes encoded PCIe bandwidth and applies an overhead fraction. It does
not model equalisation, retries, congestion, switch arbitration or software stack
cost. It settles the raw-versus-payload arithmetic; the target measurement settles
the rest.
