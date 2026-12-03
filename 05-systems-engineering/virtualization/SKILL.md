---
name: virtualization
description: Reason about the cost of running one machine on another - trap-and-emulate exits, nested paging and shadow page tables, virtio and device models, and live migration, with a runnable overhead calculator. Use when a VM is slow for no obvious reason, when choosing between a VM and a container, or when estimating the cost of virtualising an I/O-heavy workload.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Virtualisation is emulation plus hardware assist plus a cost. This skill quantifies
the cost — exits and page-table memory — so the architecture choice is made with a
number rather than a feeling.

Taxonomy subdomain: `sys.virtualization` (prerequisite `sys.kernel-development`).

# 2. Prerequisite knowledge

- Privilege levels and traps
- Paging and TLBs
- Device I/O and interrupts
- Processes versus machines

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Create and run a VM; explain a hypervisor |
| 2 Intermediate | Reason about exits, memory overhead, virtio, migration |
| 3 Advanced | Tune a hypervisor or design a virtualised platform |
| 4 Expert | Hypervisor-level contributions or new isolation models |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/virt.py    exit overhead and shadow page-table memory
tests/test_virt.py
```

First-order models. Real overhead comes from the workload's exit mix, cache
behaviour and device model; the tool gives the magnitude and the dominant term.

# 5. Engineering methodology

1. **Classify the workload**: CPU-bound, memory-bound, I/O-bound, syscall-heavy.
2. **Count the exits** the workload would cause; that is the overhead driver.
3. **Choose the device path**: virtio or passthrough for I/O-heavy work.
4. **Account for memory**: page tables and the host's own footprint.
5. **Test with the real workload**, not a synthetic benchmark.

# 6. Practical implementation procedures

1. Estimate the exit overhead:

   ```sh
   python3 tools/virt.py overhead --exits 50000 --cost-us 2 --workload-ms 1000
   # overhead 10.00%
   ```

2. Estimate shadow page-table memory:

   ```sh
   python3 tools/virt.py shadow --guest-gb 4 --page-kb 4 --pte-bytes 8 --levels 4
   # shadow tables 32.0 MiB for 4 GB guest
   ```

3. If overhead dominates, reduce exits (batch I/O, avoid trap-heavy syscalls) or
   use hardware assist and virtio.
4. If memory dominates, use huge pages to cut page-table entries.
5. Plan live migration bandwidth from dirty-page rate, not from disk size.
6. Measure with the real workload on the target host.

**Acceptance:** workload classified, exits and memory estimated, device path chosen,
measured on the target.

**Stop condition:** the workload's exit rate makes the overhead exceed the budget —
stop and change the device path or run it on bare metal. **Rollback:** keep the
previous VM configuration and its measurement.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| VM slow on I/O | emulated device exits | virtio or passthrough |
| High CPU in host | exit storm | batch, poll, or hardware assist |
| Memory overhead unexpected | page tables and host cache | huge pages, right-size |
| Migration never converges | dirty rate above bandwidth | throttle guest or pre-copy |
| Time drifts in guest | no paravirtual clock | enable it |
| Nested virtualisation slow | two levels of exits | avoid or use assist |
| Same benchmark, different result | host contention | pin vCPUs, isolate |

# 8. Real-world examples

A workload causing 50,000 exits per second at 2 µs each spends 100 ms of every
second in the hypervisor: 10%. At 5 µs it is 25%, and no amount of guest tuning
recovers it — the exits are the cost.

A 4 GB guest with 4 KB pages and four levels of page tables needs about 32 MiB of
shadow tables in the worst case. With 2 MB huge pages the same guest needs a
fraction of that, which is why huge pages are a virtualisation optimisation as
well as a TLB one.

# 9. Safety and reliability considerations

- A hypervisor escape is a host compromise; keep the host minimal.
- Device passthrough reduces isolation; weigh it against the performance need.
- Live migration copies memory to another host; protect it in transit.
- Time and entropy need explicit paravirtual devices, not assumptions.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a workload, the learner estimates overhead and picks a device path.
- A measurement on the target host confirms the estimate's order of magnitude.

# 11. Sources and attribution

- Smith & Nair, *Virtual Machines* — trap-and-emulate and architecture.
- Kivity et al., *KVM: the Linux Virtual Machine Monitor*.
- `sys.kernel-development` — the guest and host kernel.
- `sys.containers` — the lighter-weight alternative.

# 12. Competency requirements for progression

- **L1:** run a VM and explain a hypervisor.
- **L2:** exits, memory overhead, virtio, migration.
- **L3:** hypervisor tuning and platform design.
- **L4:** hypervisor-level contributions.
