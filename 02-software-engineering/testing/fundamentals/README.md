# Fundamentals

## A test is a claim plus a check

```
arrange  ->  act  ->  assert
```

If the assert can pass while the act does nothing, the test is decoration.

## The three questions

1. What mistake would this test catch?
2. If I delete the implementation, does it fail?
3. If I refactor without changing behaviour, does it still pass?

Yes / yes / yes is a healthy test.

## The pyramid

| Layer | Share | Speed | What it proves |
|---|---|---|---|
| unit | ~70% | ms | logic and edge cases |
| integration | ~20% | 100 ms–s | wiring, contracts, DB |
| end-to-end | ~10% | s–min | the critical user path |

Inverted pyramids are slow and flaky, and still miss edge cases.

## Coverage is not correctness

Coverage measures lines executed, not outcomes checked. A 95%-covered module can
have zero assertions. Mutation testing is the honest complement: change the code
slightly and see whether the suite notices.

## Flakiness

A test that fails 1 in 50 runs is a defect. Causes: real time, shared state,
network, ordering assumptions, unseeded randomness. Fix or delete; do not retry
until green.
