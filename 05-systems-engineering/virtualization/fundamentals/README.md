# Fundamentals

## Hypervisor types

- **Type 1** (bare metal): runs on hardware, guests above it. KVM, Xen, ESXi.
- **Type 2** (hosted): runs as a process on an OS. VirtualBox, QEMU with TCG.

Type 1 is the default for servers; type 2 is for development.

## Trap and emulate

A privileged instruction in the guest traps to the hypervisor, which emulates it
and returns. Each trap is a **VM exit** and back is a **VM entry** — expensive
compared with a normal instruction.

```
overhead ≈ exits/sec × exit cost / workload time
```

Hardware assist (VT-x/AMD-V) removes the need to emulate most privileged
instructions, but exits remain for I/O, interrupts and certain MSRs.

## Memory virtualisation

- **Shadow page tables**: the hypervisor maintains guest→host mappings, one entry
  per guest page per level. Memory cost grows with guest size.
- **Nested paging (EPT/NPT)**: hardware walks two levels; no shadow tables, but
  each TLB miss is more expensive.

Huge pages reduce both table size and TLB pressure.

## Devices

- **Emulated**: every access exits. Simple, slow.
- **Virtio**: a shared ring; batching reduces exits. The standard choice.
- **Passthrough**: the guest drives the device directly. Fast, less isolated.

## Live migration

Copy memory while the guest runs, then stop-and-copy the remainder. It converges
only if the dirty-page rate is below the migration bandwidth; otherwise it never
finishes.

## Time

Guests need a paravirtual clock and a stable TSC; otherwise time drifts and
timeouts misbehave.

## VM versus container

A VM virtualises hardware and runs a kernel; a container shares the host kernel
and isolates with namespaces and cgroups. VMs give stronger isolation; containers
give lower overhead and faster start.
