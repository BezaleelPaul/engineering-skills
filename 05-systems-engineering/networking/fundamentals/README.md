# Fundamentals

## CIDR

`a.b.c.d/n` means the first `n` bits are the network; the rest address hosts
within it. `n = 24` gives 256 addresses; two are reserved (network and
broadcast), leaving 254 usable.

| Prefix | Addresses | Usable |
|---|---:|---:|
| /24 | 256 | 254 |
| /25 | 128 | 126 |
| /26 | 64 | 62 |
| /27 | 32 | 30 |
| /28 | 16 | 14 |
| /29 | 8 | 6 |
| /30 | 4 | 2 |
| /31 | 2 | 2 (point-to-point, RFC 3021) |
| /32 | 1 | 1 (host route) |

## VLSM

Variable-length subnetting allocates differently sized blocks from one range.
Allocate **largest first**: a /25 placed at the start leaves contiguous space for
smaller blocks. Small-first allocation fragments the range.

## Overlap

Two ranges overlap if one network address falls inside the other. Overlaps
between sites, VPN pools and container networks are a common source of
"intermittent" routing failures.

## MTU

Ethernet MTU is 1500 bytes; a tunnel may reduce it. If PMTUD is blocked, large
packets vanish while small ones work. Test with `ping -M do -s 1472` (1472 + 28
bytes of IP/ICMP headers = 1500).

## Diagnosis order

Link → local → path → MTU → capture. Jumping to `tcpdump` first is slow; the
lower layers explain most loss.
