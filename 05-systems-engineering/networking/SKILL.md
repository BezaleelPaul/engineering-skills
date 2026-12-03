---
name: networking
description: Plan and troubleshoot IPv4 networks without arithmetic mistakes - CIDR math, overlap checks, subnet splitting and size-first VLSM allocation, plus the MTU/loss checklist. Use when designing an address plan, checking whether two ranges collide, sizing subnets, or diagnosing packet loss on a LAN.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Most LAN failures are address-plan or MTU problems disguised as "the network is
slow". This skill makes the arithmetic exact and gives a short, ordered
diagnosis for loss.

Taxonomy subdomain: `sys.networking` (prerequisite `sys.linux-administration`).

# 2. Prerequisite knowledge

- IPv4 addresses, masks, CIDR notation
- Network vs broadcast address, usable host range
- Routing, ARP, DNS, NAT
- `ping`, `traceroute`, `ss`, `tcpdump` basics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read CIDR, compute network/broadcast/host range |
| 2 Intermediate | Design a non-overlapping plan, split and allocate, diagnose loss |
| 3 Advanced | Tune congestion control, analyse TLS/QUIC, design for failure |
| 4 Expert | Protocol or measurement research with deployed impact |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/subnet.py    info / overlap / split / plan (size-first VLSM)
tests/test_subnet.py
```

Standard-library `ipaddress` does the bit math; the tool adds reporting and
allocation. Runtime diagnosis still needs `ping`, `traceroute`, `ss`, `tcpdump`.

# 5. Engineering methodology

1. **Count hosts, not addresses.** `/24` = 254 usable; `/30` = 2; `/31` = 2
   (point-to-point); `/32` = 1 (host route).
2. **Allocate largest first.** VLSM fragmentation comes from allocating small
   subnets early.
3. **Never overlap.** An overlap is a routing ambiguity, not a style issue.
4. **Reserve growth** in each block; document the plan.
5. **For loss, check MTU before blaming the application.**

# 6. Practical implementation procedures

1. Inspect a range:

   ```sh
   python3 tools/subnet.py info 192.168.1.10/24
   # network 192.168.1.0  broadcast 192.168.1.255  usable 254
   ```

2. Check two ranges before assigning:

   ```sh
   python3 tools/subnet.py overlap 10.0.0.0/24 10.0.1.0/24
   # DISJOINT
   ```

3. Split a block evenly:

   ```sh
   python3 tools/subnet.py split 192.168.0.0/24 --parts 4
   ```

4. Allocate by host count:

   ```sh
   python3 tools/subnet.py plan 10.0.0.0/24 --hosts 100,50,20
   # 10.0.0.0/25  100 hosts
   # 10.0.0.128/26 50 hosts
   # 10.0.0.192/27 20 hosts
   ```

5. Run the loss checklist (below) in order, and record the result of each step.

**Acceptance:** allocation covers every request without overlap, fits the block,
and the plan is documented.

**Stop condition:** the block cannot fit the requests — stop and resize the
block; do not squeeze by reducing the host count silently.
**Rollback:** address plans are hard to roll back after assignment; change the
plan before devices are configured.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| One host "not on the network" | address is the broadcast or network address | allocate from the host range |
| Two teams, intermittent failures | overlapping subnets | `overlap` check before assignment |
| Subnet too small later | allocated small first | size-first `plan` |
| Large packets fail, small work | MTU black hole | lower MTU or fix PMTUD |
| Loss to one host only | duplex/speed mismatch or cable | check `ethtool`, replace cable |
| Everything slow at peak | congestion, not loss | measure queues and retransmits |

## Loss checklist (in order)

1. Link: `ip -br link`, speed/duplex, CRC errors.
2. Local: ping gateway, ping neighbour.
3. Path: `traceroute`, per-hop loss.
4. MTU: `ping -M do -s 1472` (1500-byte payload).
5. Capture: `tcpdump` for retransmits and ICMP fragmentation-needed.

# 8. Real-world examples

Planning a `/24` for three services:

```sh
python3 tools/subnet.py plan 10.0.0.0/24 --hosts 100,50,20
# 10.0.0.0/25      requested 100  usable 126
# 10.0.0.128/26    requested  50  usable  62
# 10.0.0.192/27    requested  20  usable  30
```

The next request fits in `10.0.0.224/27` (30 usable). If the small subnet had
been allocated first, the 100-host request would no longer fit.

# 9. Safety and reliability considerations

- Changing an address plan is a coordinated change; a wrong mask can isolate a
  management interface.
- Do not disable PMTUD to "fix" MTU issues; clamp at the tunnel or fix the path.
- Overlapping ranges with a VPN or a second site cause subtle, intermittent
  failures; check before assigning.
- Document reservations; an undocumented static address is a future conflict.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given host counts and a block, the learner produces a non-overlapping plan that
  fits.
- Given a loss report, the learner runs the checklist in order and names the
  layer where it fails.

# 11. Sources and attribution

- Stevens, *TCP/IP Illustrated, Volume 1* — addressing and routing.
- Python `ipaddress` documentation — the arithmetic implemented.
- RFC 1918 (private addressing) and RFC 3021 (/31 point-to-point).

# 12. Competency requirements for progression

- **L1:** compute network, broadcast and host ranges.
- **L2:** design a non-overlapping VLSM plan; diagnose loss by layer.
- **L3:** congestion control, TLS/QUIC analysis, HA design.
- **L4:** protocol or measurement research.
