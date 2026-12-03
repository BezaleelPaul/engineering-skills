# Example: a right answer, a dirty trajectory

```sh
python3 tools/traj.py eval --expected "search,calc,answer" \
  --actual "search,calc,calc,answer"
# exact False  P 0.75  R 1.00  F1 0.86
# steps 4/3  loops 1  extra 1
```

The agent searched, calculated twice, and answered. The answer may be correct.
The trajectory shows a loop and an extra call, which means wasted cost and a state
tracking bug that will grow with task length.

## Missing evidence

```sh
python3 tools/traj.py eval --expected "search,calc,answer" \
  --actual "search,answer"
# exact False  P 1.00  R 0.67  F1 0.80
# steps 2/3  loops 0  extra 0
```

Precision is perfect — every step it took was expected — and recall is 0.67. The
agent skipped the calculation and answered from memory. That is the shape of a
hallucination precursor, and only recall reveals it.

## Budget

```sh
python3 tools/traj.py eval --expected "search,calc,answer" \
  --actual "search,calc,calc,answer" --budget 3
# over budget (4 > 3)
```

The harness should return a structured failure here, naming the missing
`answer`, not a guess produced under pressure.
