# References

- Stevens, *TCP/IP Illustrated, Volume 1* — addressing, routing, ICMP.
- RFC 1918 — private address ranges.
- RFC 3021 — /31 point-to-point links.
- Python `ipaddress` documentation — the arithmetic used by the tool.
- `ping(8)`, `traceroute(8)`, `tcpdump(8)` — the diagnosis commands.

## Tool limits

`tools/subnet.py` does IPv4 address arithmetic and allocation. It does not read
the live routing table, detect duplicate addresses on the wire, or measure loss;
those need `ip`, `arping`, `traceroute` and `tcpdump`.
