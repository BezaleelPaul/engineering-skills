# Fundamentals

## Value and waste

Value is what the customer pays for. Everything else is waste: overproduction,
waiting, transport, over-processing, inventory, motion, defects. Lean removes waste;
it does not remove work the customer values.

## Takt time

```
takt = available time / customer demand
```

The pace the line must keep. It is a requirement, not a measurement: if the work
content exceeds takt, the process must change.

## Line balancing

Assign tasks to stations so each station's load is at or below takt. Metrics:

- stations: how many are needed
- idle time: `stations × takt − total work`
- balance loss: idle ÷ (stations × takt)

First-fit is a fast heuristic; optimal balancing is a bin-packing problem.

## Flow and pull

Push schedules work into the line; pull starts work when downstream consumes it.
A WIP cap turns a queue into a signal and exposes the constraint instead of hiding
it.

## OEE

```
OEE = availability × performance × quality
```

- **Availability**: planned time minus downtime.
- **Performance**: actual rate versus ideal rate.
- **Quality**: good units versus total.

A 95% figure that only counts performance is not OEE. Decompose it before improving
anything, because the factors have different fixes.

## The constraint

Throughput is set by the bottleneck. Improving a non-constraint adds inventory, not
output. Find the constraint, exploit it, subordinate the rest, then elevate it.

## Standard work

The current best method, documented and trained. Without it, improvements revert
and variation returns.

## Changeover

Small batches need fast changeovers. SMED separates internal and external setup and
converts as much as possible to external.

## Little's law

```
WIP = throughput × flow time
```

For a fixed throughput, less WIP means shorter flow time. That is the arithmetic
behind "stop starting, start finishing".
