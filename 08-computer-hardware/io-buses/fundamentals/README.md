# Fundamentals

## Serial link

A lane is a pair of differential pairs (one each direction). Bits are encoded for
DC balance and clock recovery, so the payload rate is below the wire rate.

## Encoding

| Encoding | Efficiency |
|---|---|
| 8b/10b | 80% |
| 64b/66b | 97% |
| 128b/130b | 98.5% |

The ratio is part of the specification; using 8b/10b on a modern link understates
the bandwidth by 18%.

## Bandwidth

```
GB/s = lanes × GT/s × (encoded bits / total bits) / 8
```

`GT/s` is transfers per second, not bytes. Each transfer carries one encoded bit
per lane.

## Protocol overhead

Transactions carry headers, checksums and flow-control credits. The gap between
encoded bandwidth and measured payload is the protocol and software stack; measure
it on the target.

## Latency

Serial links have a fixed per-packet latency plus store-and-forward delay. A wide
link multiplies bandwidth, not reduces latency.

## Topology

Root complex, switches, endpoints. A switch's upstream link is shared by its
downstream ports; oversubscription is a design choice with a queueing cost.

## CXL and cache-coherent links

CXL carries memory semantics over PCIe physical layers, enabling shared memory
between hosts and accelerators. Coherence changes what software must do.

## Other buses

USB and SATA are protocols with their own encodings and overheads; the same
raw-versus-payload distinction applies. For board-level buses, signal integrity
sets the achievable rate.
