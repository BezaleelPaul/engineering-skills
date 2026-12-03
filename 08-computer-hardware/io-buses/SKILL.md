---
name: io-buses
description: Size and reason about interconnects - PCIe lanes, generations and encoding, effective bandwidth after protocol overhead, latency versus bandwidth, and topology, with a runnable calculator. Use when a link is claimed to be "fast enough", when a lane count is chosen, or when measured throughput is below the theoretical number.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An interconnect is a serial link with a protocol on top. The wire rate is not the
payload rate: encoding, headers and flow control take a share. This skill computes
what arrives.

Taxonomy subdomain: `hw.io-buses` (prerequisites `hw.computer-architecture`,
`el.signal-integrity`).

# 2. Prerequisite knowledge

- Serial links and differential pairs
- Encoding and line coding
- Packet switching and latency
- Topology and switching

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute raw and payload bandwidth for a link |
| 2 Intermediate | Apply encoding and overhead; choose lanes and generation |
| 3 Advanced | Topology, switching, QoS and protocol analysis |
| 4 Expert | New interconnect designs with measured efficiency |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/bus.py    PCIe payload bandwidth, effective bandwidth after overhead
tests/test_bus.py
```

Link arithmetic. It does not model equalisation, retries, congestion or software
stack overhead; those appear as measured efficiency.

# 5. Engineering methodology

1. **Start from the requirement**: bytes per second and latency.
2. **Compute payload bandwidth** after encoding.
3. **Subtract protocol overhead** from measurement, not assumption.
4. **Check latency separately**: a wide link is not a low-latency one.
5. **Choose topology** for fan-out and isolation, not only bandwidth.

# 6. Practical implementation procedures

1. Payload bandwidth:

   ```sh
   python3 tools/bus.py pcie --lanes 16 --gt 16
   # 31.51 GB/s  (raw 32.00, efficiency 98.5%)
   ```

2. Effective after overhead:

   ```sh
   python3 tools/bus.py effective --ideal-gbs 31.5 --overhead 0.10
   # effective 28.35 GB/s
   ```

3. Compare with the device's real throughput; the gap is the stack.
4. For latency-sensitive links, measure round-trip, not bandwidth.
5. Check the topology: shared switch bandwidth, oversubscription, isolation.
6. Record generation, lanes, encoding and measured efficiency.

**Acceptance:** payload bandwidth computed, overhead measured, latency checked
separately.

**Stop condition:** the required bandwidth needs more lanes than the package or
connector allows — stop and change the topology or the requirement.
**Rollback:** keep the previous link configuration.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Measured below theoretical | protocol/software overhead | measure efficiency, account |
| "PCIe 4.0" without lanes | generation ≠ bandwidth | multiply by lanes |
| Wide link, high latency | store-and-forward | smaller packets, bypass |
| Link trains at lower width | signal integrity | check channel and retries |
| Oversubscribed switch | shared upstream | topology redesign |
| Encoding ignored | 8b/10b vs 128b/130b | use the right ratio |

# 8. Real-world examples

PCIe 4.0 x16 runs at 16 GT/s per lane. With 128/130 encoding:

```
16 lanes × 16 GT/s × 128/130 / 8 = 31.5 GB/s per direction
```

The raw 32 GB/s is not achievable payload; 31.5 is the encoded ceiling, and the
measured number will be lower again after TLP headers and software.

## Latency is separate

A x1 link and a x16 link of the same generation have similar per-packet latency; the
x16 has sixteen times the bandwidth. Choosing the wider link for a latency problem
is the wrong lever.

# 9. Safety and reliability considerations

- Hot-plug and surprise removal need protocol support and driver handling.
- Link errors are detectable (CRC, replay); monitor correctable errors.
- Shared links create interference between tenants.
- Power and thermal budgets scale with lane count.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a requirement, the learner chooses generation and lanes.
- A measurement shows payload throughput and latency on the target.

# 11. Sources and attribution

- PCI-SIG specifications — generations, encoding, protocol.
- Hennessy & Patterson, *Computer Architecture* — I/O systems.
- `el.signal-integrity` — the channel that carries the link.
- `sys.networking` — packet and topology concepts.

# 12. Competency requirements for progression

- **L1:** raw and payload bandwidth.
- **L2:** encoding, overhead, lane choice.
- **L3:** topology and QoS.
- **L4:** new interconnect designs.
