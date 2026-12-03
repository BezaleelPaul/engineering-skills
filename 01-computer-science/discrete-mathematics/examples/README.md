# Example: hash-space sizing

A 32-bit identifier space, 1 000 000 stored items.

```sh
python3 tools/discrete.py modpow 2 32 1000000000
# 294967296  (2^32 modulo 1e9)

python3 tools/discrete.py binom 1000000 2
# 499999500000
```

Interpretation: there are 2³² ≈ 4.29 × 10⁹ identifiers and about 5 × 10¹¹
unordered pairs. The birthday bound puts likely collisions near
√(2³²) ≈ 65 536 items, so a million items will collide many times in a 32-bit
space. The exact pair count makes the scale concrete; the birthday bound makes
the design decision.

## Checking an inverse

```sh
python3 tools/discrete.py modinv 17 3120
# 2753

python3 tools/discrete.py modpow 17 1 3120   # sanity: 17
```

A non-coprime case fails loudly, which is the correct behaviour:

```sh
python3 tools/discrete.py modinv 6 9
# error: 6 has no inverse modulo 9 (gcd=3)
```
