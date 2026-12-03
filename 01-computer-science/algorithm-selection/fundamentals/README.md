# Fundamentals

Complexity classes describe how work grows with input size, not how fast a
specific machine is. The constants matter below the crossover; the exponent
matters above it.

| Class | Growth | Typical source |
|---|---|---|
| O(1) | flat | hash lookup, array index |
| O(log n) | slow | balanced tree, binary search |
| O(n) | linear | single scan, counting |
| O(n log n) | linearithmic | comparison sort, divide and conquer |
| O(n²) | quadratic | all-pairs, naive string matching |
| O(2ⁿ) | exponential | subset enumeration, brute-force search |

Fitting `log t = k log n + c` gives `k`, the empirical exponent. A slope of 2.0
means quadratic in the measured range; 1.1 suggests a log factor is present
(linearithmic) or that constants dominate.

## Amortised vs worst case

A dynamic array append is O(1) amortised, O(n) worst case. Benchmarks at one
size show neither; benchmarks across sizes show the amortised trend, targeted
tests catch the worst case.

## Space

Count peak memory as well as time. An O(n) algorithm with a 10× constant can
exceed the machine's RAM at a smaller n than an O(n log n) in-place one.
