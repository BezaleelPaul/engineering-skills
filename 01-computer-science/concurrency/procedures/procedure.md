# Procedure: lock-order safety review

1. List every thread and the locks it acquires, in order.
2. Write the intended global order.
3. Encode each thread's sequence and run `tools/deadlock.py check`.
4. If a cycle exists, reorder acquisitions to match the global order.
5. Re-run until `SAFE`.
6. Audit lock scope: no I/O, callbacks or sleeps while holding.
7. Add a bounded queue with an explicit full/empty policy where applicable.
8. Add a deterministic test for the ordering rule.

**Acceptance:** `SAFE`, no lock held across external calls, bounded queues.

**Stop:** cycle through a library lock you cannot reorder; change the design.

**Rollback:** restore the previous consistent order; never ship a half-ordered set.
