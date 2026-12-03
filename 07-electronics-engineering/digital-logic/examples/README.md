# Example: proving a carry function

Full-adder carry-out, two correct forms:

```sh
python3 tools/logic.py check "(A & B) | (Cin & (A ^ B))" \
                             "(A & B) | (B & Cin) | (A & Cin)"
# EQUIVALENT
```

Both describe the majority function of `A`, `B`, `Cin`.

A faulty candidate that drops an input:

```sh
python3 tools/logic.py check "(A & B) | (B & Cin)" \
                             "(A & B) | (B & Cin) | (A & Cin)"
# NOT EQUIVALENT

python3 tools/logic.py table "((A & B) | (B & Cin)) ^ ((A & B) | (B & Cin) | (A & Cin))"
```

The table shows the disagreement on the rows where only `A` and `Cin` are high:
the faulty form outputs 0 where the carry should be 1.

## Finding a counterexample directly

```sh
python3 tools/logic.py satisfy \
  "((A & B) | (B & Cin)) ^ ((A & B) | (B & Cin) | (A & Cin))"
# A=1 B=0 Cin=1
```

That single row is enough to reject the implementation; the table explains why.

## Sum-bit check

```sh
python3 tools/logic.py check "A ^ B ^ Cin" "(A ^ B) ^ Cin"
# EQUIVALENT  (XOR is associative)

python3 tools/logic.py check "A ^ B" "A ^ B ^ Cin"
# NOT EQUIVALENT  (Cin ignored: wrong for half the rows)
```

## One-hot enumeration

For a one-hot bus of three lines, the allowed rows are the all-zero row plus one
per line. List them rather than asserting a tautology:

```sh
python3 tools/logic.py satisfy "~((A & B) | (A & C) | (B & C))"
# A=0 B=0 C=0
# A=0 B=0 C=1
# A=0 B=1 C=0
# A=1 B=0 C=0
```
