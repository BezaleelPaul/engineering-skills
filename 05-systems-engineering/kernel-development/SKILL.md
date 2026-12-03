---
name: kernel-development
description: Write kernel code that unwinds correctly - module lifecycle and reverse-order error paths, atomic context and locking, copy_from_user boundaries and ABI stability, with a runnable unwind checker. Use when a module leaks a resource on probe failure, when a lock is held across a sleep, or when a patch must not break userspace.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Kernel code has no safety net: a bad pointer is a panic, a leaked lock is a hang.
This skill focuses on the two disciplines that prevent most of it — error-path
unwinding and context rules — and makes the first checkable.

Taxonomy subdomain: `sys.kernel-development` (prerequisite
`sys.linux-administration`).

# 2. Prerequisite knowledge

- C, pointers and memory layout
- Processes, interrupts and schedulers
- Locking primitives
- The user/kernel boundary

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build and load a module; printk and a simple char device |
| 2 Intermediate | Correct probe/remove unwind, locking, user copies, ABI care |
| 3 Advanced | Subsystems, concurrency at scale, performance-sensitive paths |
| 4 Expert | Maintainer-level changes adopted upstream |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/module.py    reverse-order unwind check for acquire/release pairs
tests/test_module.py
```

Static checking of a declared resource order. It does not parse C or prove
correctness; it catches the ordering mistake that static review often misses.

# 5. Engineering methodology

1. **List every resource** acquired in probe: memory, locks, registrations, IRQs.
2. **Unwind in reverse order** on every failure path, including the partial ones.
3. **Respect context**: no sleeping in atomic context; no sleeping lock in an ISR.
4. **Never trust userspace pointers**; copy at the boundary and validate.
5. **Keep the ABI**: syscalls and ioctls are contracts.

# 6. Practical implementation procedures

1. Write the acquire order.
2. Write the release order and check it:

   ```sh
   python3 tools/module.py check --init "alloc,lock,register" \
     --exit "deregister,unlock,free"
   # valid unwind  deregister <- unlock <- free
   ```

3. On probe failure at step `k`, release steps `k-1 … 0` in reverse.
4. Audit every `goto` label for the resources it assumes are held.
5. Check sleeping calls against the context (`in_atomic()`, spinlock held).
6. Validate user input with `copy_from_user` and range checks.
7. Test with fault injection and `KASAN`/`lockdep` enabled.

**Acceptance:** every error path unwinds in reverse, context rules documented,
user copies validated, ABI unchanged or versioned.

**Stop condition:** the fix needs a lock ordering change across subsystems — stop
and coordinate; ad-hoc ordering is how deadlocks ship. **Rollback:** keep the
previous module and its test evidence; a kernel oops is not a rollback.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Leak on probe failure | missing unwind step | reverse-order cleanup |
| Hang under load | sleeping with a spinlock | defer work, use a mutex |
| Oops in an ISR | blocking call in atomic context | move work to a thread |
| User pointer dereference | no `copy_from_user` | copy at the boundary |
| ABI break | struct layout change in ioctl | version or pad |
| Double free | two error labels free the same thing | single owner per resource |
| Intermittent corruption | missing barrier or lock | document the ordering |

# 8. Real-world examples

Probe acquires `alloc`, then `lock`, then `register`. If `register` fails, the
correct unwind is `unlock` then `free`; the common bug is `free` first, which
releases memory still referenced by the lock's bookkeeping, or forgets `unlock`
entirely.

```sh
python3 tools/module.py check --init "alloc,lock" --exit "free,unlock"
# INVALID unwind
#   - position 1: expected 'unlock', found 'free'
```

The checker is deliberately small. Its value is that the order is written down and
tested, rather than reconstructed at 3 a.m. from a stack trace.

# 9. Safety and reliability considerations

- A kernel bug is a system bug: no process boundary contains it.
- Lock ordering must be global and documented; enforce it with lockdep.
- User input is hostile; validate every length, index and pointer.
- ABI stability is a promise to every program on the machine.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a probe with several resources, the learner writes every unwind path.
- The module passes with lockdep and KASAN under fault injection.

# 11. Sources and attribution

- Love, *Linux Kernel Development* — modules, locking, memory.
- Corbet, Rubini & Kroah-Hartman, *Linux Device Drivers* — probe/remove, user copies.
- The kernel's `Documentation/` — ABI and locking rules.
- `sys.linux-administration` — the system the module runs on.

# 12. Competency requirements for progression

- **L1:** build, load, printk, char device.
- **L2:** unwind, locking, user boundary, ABI.
- **L3:** subsystems and concurrency at scale.
- **L4:** upstream maintainer-level work.
