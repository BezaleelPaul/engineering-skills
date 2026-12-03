---
name: discrete-mathematics
description: Exact integer and counting primitives for engineering checks - gcd/lcm, modular exponentiation and inverses, binomial coefficients, and set/permutation counts. Use when sizing a hash space, checking a modular inverse, counting combinations or subsets, or verifying a divisibility claim before relying on it.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Discrete mathematics is the correctness layer under algorithms, cryptography and
complexity. This skill covers the primitives that engineers use directly, with
exact integer arithmetic and a checkable result instead of a mental estimate.

Taxonomy subdomain: `cs.discrete-mathematics` — the root prerequisite for
`cs.algorithms`, `cs.data-structures` and `cs.cryptography`.

# 2. Prerequisite knowledge

- Divisibility, primes, modular arithmetic
- Sets, functions, permutations and combinations
- Binary representation and powers of two
- Proof by induction (for the identities, not required to use the tools)

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute gcd/lcm, modular powers, binomial counts correctly |
| 2 Intermediate | Use these to model a problem (hash sizes, collision counts) and prove the bound |
| 3 Advanced | Apply generating functions, recurrences and combinatorial proofs |
| 4 Expert | Contribute new combinatorial or algebraic results |

This skill is written at **level 1** (precision over depth).

# 4. Tools and dependencies

```
tools/discrete.py     gcd, lcm, modpow, modinv, binom, counts
tests/test_discrete.py
```

Python integers are arbitrary precision, so no overflow caveats — but keep
inputs within the domain (the tool rejects negative exponents and oversized set
counts).

# 5. Engineering methodology

1. **Name the structure**: is the question about divisibility, cyclic groups,
   or counting?
2. **Use exact arithmetic**, never floats, for anything that gates correctness.
3. **Check the preconditions**: `modinv` exists only when gcd(a, m) = 1.
4. **Estimate the magnitude first** (e.g. 2¹²⁸ ≈ 3.4 × 10³⁸) so a wrong exponent
   is obvious.
5. **State the model**: what the number counts, and what it does not.

# 6. Practical implementation procedures

1. Compute the primitive:

   ```sh
   python3 tools/discrete.py gcd 48 18
   # 6

   python3 tools/discrete.py modinv 3 11
   # 4      (because 3 × 4 ≡ 1 mod 11)
   ```

2. For hash-space sizing, compute the modulus and the collision bound:

   ```sh
   python3 tools/discrete.py modpow 2 32 1000000007
   python3 tools/discrete.py binom 1000 2
   ```

3. For subset/permutation counts:

   ```sh
   python3 tools/discrete.py counts 20
   ```

4. State the precondition and the interpretation in the same sentence as the
   number (e.g. "32-bit space, birthday collision expected near 2¹⁶ items").
5. If the result drives a security or capacity decision, recompute with an
   independent formula.

**Acceptance:** exact result, preconditions verified, and the count's meaning
stated (what is being counted).

**Stop condition:** `modinv` fails (non-coprime) — stop; the algebraic structure
does not support the operation. **Rollback:** none; a rejected computation is a
valid finding.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| `modinv` error | modulus not coprime with the value | choose a prime modulus or check gcd |
| Collision estimate off by 2× | used n²/2 instead of n(n-1)/2 | `binom n 2` |
| Float rounding in a gate | used `/` instead of integer division | use integer ops |
| "2³² ≈ 4 billion" but the code uses 2³¹ | signed range vs bit width | state the width explicitly |
| Off-by-one in combinations | counted ordered pairs | permutations vs combinations |
| Texture/hash size assumed uniform | model, not arithmetic | state the assumption |

# 8. Real-world examples

Sizing a 32-bit hash table and estimating collisions:

```sh
python3 tools/discrete.py modpow 2 32 1000000007
# 294967268  (2^32 mod 1e9+7)

python3 tools/discrete.py counts 16
# subsets 65536; pairs 120
```

The birthday bound says collisions become likely around √(2³²) ≈ 65 536 items —
the same number as `counts 16` subsets, not a coincidence: both are 2¹⁶.

# 9. Safety and reliability considerations

- Never hand-roll modular inverse for cryptographic use without test vectors.
- `modinv` failing is information: the values are not coprime, so the division
  is undefined in that ring.
- Counting arguments assume uniform distribution; state it when used for
  capacity planning.
- Keep integers within the tool's stated limits; 2^64 permutations is not a
  useful printed number.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a hashing or capacity question, the learner produces the exact count and
  the model assumption.
- A reviewer can reproduce every number with one command.

# 11. Sources and attribution

- Lehman, Leighton & Meyer, *Mathematics for Computer Science* — the standard
  CS treatment of these primitives.
- Graham, Knuth & Patashnik, *Concrete Mathematics* — identities and sums.
- Python `math` and `pow` documentation — exact integer semantics.

# 12. Competency requirements for progression

- **L1:** compute the primitives and state their meaning.
- **L2:** model a real sizing/collision problem and prove the bound.
- **L3:** use recurrences and generating functions.
- **L4:** contribute new combinatorial results.
