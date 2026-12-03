# Fundamentals

## Divisibility

`a | b` means b = k·a for some integer k. `gcd(a, b)` is the largest common
divisor; Euclid's algorithm computes it in O(log min(a,b)) steps by repeated
remainder.

`lcm(a, b) = |a·b| / gcd(a, b)`.

## Modular arithmetic

`a ≡ b (mod m)` means m divides a − b. The integers modulo m form a ring; they
form a field only when m is prime.

- `modpow` is repeated squaring: O(log e) multiplications.
- `modinv(a, m)` exists iff gcd(a, m) = 1, via the extended Euclidean algorithm.
- Division by a non-coprime value is undefined, not "approximately possible".

## Counting

| Quantity | Formula |
|---|---|
| subsets of an n-set | 2ⁿ |
| permutations of n | n! |
| k-permutations | n!/(n−k)! |
| k-combinations | C(n,k) = n!/(k!(n−k)!) |
| unordered pairs | C(n,2) = n(n−1)/2 |

The birthday bound: with N equally likely values, a collision is likely after
about √N draws. For a 32-bit space, √(2³²) = 2¹⁶ = 65 536.

## Why exactness matters

Floating point loses the last digits exactly where modular arithmetic and
counting decisions live. Every operation here is integer-exact.
