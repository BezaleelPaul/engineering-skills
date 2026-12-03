# Procedure: address plan and loss triage

## Plan

1. Write host counts per segment and the growth reserve.
2. Choose a block large enough for the sum plus reserve.
3. Allocate largest-first: `tools/subnet.py plan <block> --hosts ...`.
4. Verify no overlap across every existing range.
5. Document the plan and reservations.

## Triage

1. Link: speed, duplex, CRC errors (`ip -br link`, `ethtool`).
2. Local: ping gateway and neighbour.
3. Path: `traceroute`; note the first hop with loss.
4. MTU: `ping -M do -s 1472 <host>`; look for fragmentation-needed.
5. Capture: retransmits and ICMP errors.

**Acceptance:** plan fits with no overlap; triage names the failing layer.

**Stop:** overlapping ranges already deployed — stop and re-plan before adding.

**Rollback:** change plans before configuration; after rollout, schedule a window.
