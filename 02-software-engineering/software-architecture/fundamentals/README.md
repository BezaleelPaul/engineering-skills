# Fundamentals

## Coupling and cohesion, operationally

- **Coupling**: how many reasons a change in A forces a change in B. Import
  cycles are the extreme case: every change touches both.
- **Cohesion**: how strongly the contents of one module belong together. A
  module named `utils` is the opposite of cohesive.

## Dependency direction

A dependency is a promise: "I may use your interface; you may not use mine."
Layering is the practice of keeping those promises one-way. The import graph is
the only honest record of whether you did.

## Fan-in and fan-out

- High fan-out: a module knows about many others; changes ripple outward.
- High fan-in: many modules depend on it; every change is a compatibility event.
- Both are fine in moderation. The outlier is the signal.

## Cycles

A cycle means the two modules are one design unit. Sometimes that is intentional
(a recursive data structure, a plugin pair). Usually it is an accident that
accumulated through shortcuts. The report cannot tell intent — the ADR must.

## What the graph does not show

- Runtime calls through interfaces, DI containers, or events
- Dynamic imports and string-keyed registries
- Data coupling through a shared database

Combine the static report with a code review; neither alone is architecture.
