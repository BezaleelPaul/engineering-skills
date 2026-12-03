# Example: a grid world with one blocked cell

```sh
python3 tools/qlearn.py train --grid "S.#\n..#\n..G" --episodes 600
# steps 4  start value 0.729
# (0,0) -> (1,0) -> (2,0) -> (2,1) -> (2,2)
```

`γ=0.9` and four steps give `0.9³ = 0.729`. The reward arrives on the transition
into the goal, so the exponent is `steps − 1`, not `steps`. Getting that wrong in
a test is a common off-by-one.

## A real detour

```sh
python3 tools/qlearn.py train --grid ".G.\n##.\nS.." --episodes 800
# steps 5
```

The direct route is blocked, so the shortest path is five steps and the start
value falls to `0.9⁴ = 0.656`. The policy is not wrong because it is longer; it is
optimal for this map.

## Two failures that look like tuning

- **All values zero.** The goal was never reached: check the terminal test, the
  step limit and the reward assignment.
- **The agent never moves.** Ties in an untrained table are broken by index, so
  the first action may be a wall. Break ties randomly.

Neither is fixed by more episodes, which is why the failure mode must be read
before the hyperparameters are touched.
