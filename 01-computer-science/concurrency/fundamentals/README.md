# Fundamentals

## The three hazards

1. **Race**: two accesses to shared state, at least one a write, not ordered.
2. **Deadlock**: each thread holds one resource and waits for another, in a cycle.
3. **Livelock/starvation**: threads progress but never complete; one waits
   forever.

## Lock order

Assign every lock a rank. Every thread acquires in ascending rank. This makes a
cycle impossible: a cycle would require an edge from a higher rank to a lower one.

The static check builds `holds -> waits for` edges from each thread's acquisition
sequence and looks for cycles. It is the same argument as the rank, applied to the
code you wrote down.

## Atomics and visibility

A lock gives mutual exclusion *and* visibility (happens-before). An atomic gives
visibility for one variable; it does not make a group of updates consistent.
`volatile` in Java/C# gives visibility, not atomicity. Data races are undefined
behaviour in C++ and Go.

## Bounded queues

A producer/consumer queue needs: a capacity, a blocking policy (block, drop,
error), and a shutdown rule. "Unbounded" is a memory leak with extra steps.

## Testing concurrency

Deterministic tests beat probabilistic ones: inject a scheduler, test the state
machine single-threaded, and use a race detector for the rest. A test that sleeps
and hopes is a flaky test, not a concurrency test.
