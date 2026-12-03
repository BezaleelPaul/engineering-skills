# Fundamentals

## AMAT

```
AMAT = hit time + miss rate × miss penalty
```

The product is what makes a small miss rate expensive: 1% of 200 cycles is 2
cycles per access.

## Two levels

```
AMAT = L1 hit + L1 miss × (L2 hit + L2 miss × memory)
```

The L2 helps when its hit time plus the reduced memory traffic beats the memory
penalty it filters.

## Miss types

- **Compulsory**: first access; unavoidable unless prefetched.
- **Capacity**: the working set exceeds the cache.
- **Conflict**: too few ways for the access pattern.
- **Coherence**: another core invalidated the line.

The fix differs by type, which is why "make the cache bigger" is not a diagnosis.

## Associativity

Direct-mapped is simple and fast but conflict-prone. Set-associative reduces
conflicts at the cost of a comparator and access latency.

## DRAM

Row activation, column access, refresh. Bandwidth is high; latency is tens of
nanoseconds. Many outstanding requests (memory-level parallelism) are needed to
reach peak bandwidth.

## HBM

Stacked DRAM with a wide interface: high bandwidth per package, higher cost and
integration complexity.

## Coherence

Multiple caches must agree. Protocols (MESI and relatives) keep a single writer;
false sharing makes independent variables contend for one line.

## Prefetching

Hides latency when access patterns are predictable. Wrong prefetches consume
bandwidth and cache space.

## TLB

Address translation is cached too. A large working set can miss the TLB; huge pages
reduce the number of entries needed.
