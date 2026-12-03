# Example: from wire rate to payload

```sh
python3 tools/bus.py pcie --lanes 16 --gt 16
# 31.51 GB/s  (raw 32.00, efficiency 98.5%)
```

PCIe 4.0 x16: 16 GT/s per lane, 16 lanes, 128/130 encoding. The encoded ceiling is
31.5 GB/s per direction.

```sh
python3 tools/bus.py effective --ideal-gbs 31.5 --overhead 0.10
# effective 28.35 GB/s
```

Ten percent of protocol and software overhead brings it to 28.4 GB/s. The measured
number will be lower again on a real stack, which is why the overhead is measured
rather than assumed.

## The lane mistake

"PCIe 4.0" says nothing about bandwidth without a lane count. A x1 link carries
1.97 GB/s encoded; a x16 carries 31.5. Choosing a generation without a width is a
specification with a missing number.

## Latency

The same x16 link does not reduce the round-trip time of a small request. If the
requirement is latency, the answer is a different path (on-package, shared memory,
CXL), not more lanes.
