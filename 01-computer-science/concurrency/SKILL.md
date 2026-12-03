---
name: concurrency
description: Find and fix concurrency hazards before they become production hangs - lock-order inversion analysis, deadlock detection, and the rules for shared state, atomics and bounded queues. Use when designing a multi-threaded component, reviewing lock ordering, diagnosing a hang, or deciding whether a lock is needed at all.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Concurrency bugs are mostly *design* bugs: two components disagree about who may
hold what, or which state is shared. This skill makes lock ordering explicit and
checkable, and gives the rules for the rest.

Taxonomy subdomain: `cs.concurrency` (prerequisite `cs.data-structures`).

# 2. Prerequisite knowledge

- Threads vs processes, shared memory, atomicity
- Mutexes, condition variables, semaphores
- Happens-before and memory visibility (not just "it works on my machine")
- `cs.data-structures` for queues and hash tables under mutation

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain races and deadlock; guard shared state with one lock |
| 2 Intermediate | Establish a global lock order, build a bounded queue, detect inversion statically |
| 3 Advanced | Lock-free/wait-free designs, linearisability arguments, contention tuning |
| 4 Expert | New concurrency models or verification techniques |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/deadlock.py    lock-order graph, cycle detection (potential deadlock)
tests/test_deadlock.py
```

The tool analyses *stated* lock orders, not runtime traces. It cannot see locks
taken inside libraries or through callbacks; document those.

# 5. Engineering methodology

1. **Minimise shared mutable state.** The best lock is the one you don't need.
2. **Write the lock order down** (a numbered list), and acquire in that order
   everywhere. Any violation is a latent deadlock.
3. **Hold locks for the shortest possible region**; never call external code
   while holding one.
4. **Prefer message passing** (bounded queue) over shared memory when the
   boundary is natural.
5. **Prove progress**: every wait has a matching signal and a timeout/exit path.

# 6. Practical implementation procedures

1. List threads and the locks each takes, in order.
2. Run the inversion check:

   ```sh
   python3 tools/deadlock.py check --thread "L1,L2" --thread "L2,L1"
   # 2 thread(s), 2 lock(s), 1 cycle(s)
   #   DEADLOCK RISK: L1 -> L2 -> L1
   # UNSAFE
   ```

3. Fix by ordering: every thread acquires `L1` before `L2`. Re-run until `SAFE`.
4. Review lock scope: is any lock held across I/O, a callback, or a `sleep`?
5. For queues, bound capacity and define the full/empty behaviour.
6. Add a deterministic test (single-threaded state machine or injected
   scheduler) for the ordering rule.

**Acceptance:** zero cycles in the stated lock order, no lock held across I/O or
callbacks, bounded queues with defined blocking behaviour.

**Stop condition:** a cycle involves a library lock you do not control — stop and
change the design (try-lock with backoff, or remove sharing).
**Rollback:** revert to the previous ordering; a partially changed lock order is
worse than either consistent order.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Hang under load, fine in tests | inconsistent lock order | global order + static check |
| Works on x86, fails on ARM | missing memory barrier / data race | atomics or lock, not `volatile` |
| Throughput collapses at 4+ cores | one global lock | shard, or move to a queue |
| Lost wakeups | signal before wait, or no predicate loop | wait in a loop on a predicate |
| Deadlock with a callback | lock held while calling user code | copy data, release, then call |
| Unbounded queue memory blow-up | no backpressure | bounded queue with a policy |

# 8. Real-world examples

Two worker threads updating a shared index:

```
A: L1, L2
B: L2, L1
```

The check reports the cycle. The fix is not a timeout or a retry: it is one
order (`L1` then `L2`) applied to both paths, verified by the same command. A
retry loop would hide the bug and trade a hang for livelock.

# 9. Safety and reliability considerations

- A timeout on a lock converts deadlock into a race; it is not a fix.
- Never call logging, I/O, allocation or user callbacks while holding a lock.
- Document which locks are leaves (no further acquisition) so reviewers can check.
- Test with a race detector (TSan/`-race`) where the language supports it; the
  static check proves ordering, not memory safety.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- The learner produces a lock order, a cycle-free check, and a bounded queue with
  a blocking policy.
- A reviewer can point at any lock acquisition and find it in the order.

# 11. Sources and attribution

- Herlihy & Shavit, *The Art of Multiprocessor Programming* — linearisability and
  lock ordering.
- Goetz et al., *Java Concurrency in Practice* — practical lock and visibility
  rules.
- Python `threading` documentation — primitives used in the examples.

# 12. Competency requirements for progression

- **L1:** guard state correctly with one lock.
- **L2:** establish and verify a global order; build a bounded queue.
- **L3:** lock-free design with a progress argument.
- **L4:** new models or verification techniques.
