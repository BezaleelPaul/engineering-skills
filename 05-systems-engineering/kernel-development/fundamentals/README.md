# Fundamentals

## Module lifecycle

```
insmod → init/probe → (running) → remove/exit → rmmod
```

Every acquisition in `init` must have a release in `exit`, and every partial
failure in `init` must release what it already holds.

## Reverse-order unwind

If the acquire order is `A, B, C`, the failure path after `C` releases `C, B, A`.
Reverse order is not stylistic: releasing a lock before the object it protects, or
freeing memory before deregistering it, is a use-after-free.

## Context

| Context | May sleep? | Locks |
|---|---|---|
| process | yes | mutex, semaphore |
| softirq/tasklet | no | spinlock |
| hard IRQ | no | spinlock, IRQ-safe |
| atomic section | no | spinlock |

A mutex taken in atomic context is a deadlock waiting for a schedule point.

## Lock ordering

Global order prevents ABBA deadlocks. Document it; `lockdep` enforces it at
runtime. A lock held across a call that takes another lock is the usual source.

## User/kernel boundary

Never dereference a user pointer directly. `copy_from_user`/`copy_to_user` handle
faults and SMAP. Validate lengths and indices after copying.

## ABI

Syscalls, ioctls and sysfs attributes are contracts. Adding a field at the end is
usually safe; changing a type, order or size is not. Version or pad instead.

## Debugging

- `dmesg` for the oops; the fault address and the call trace.
- `ftrace`/`perf` for where time goes.
- `KASAN`, `KCSAN`, `lockdep`, `kmemleak` for classes of bug.
- A crash is data; keep the trace with the change.

## Memory

Kernel allocation has no overcommit safety net. `kmalloc` for small, `vmalloc` for
large non-contiguous, per-CPU for hot counters. Free exactly once.
