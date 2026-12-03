---
name: reinforcement-learning
description: Train an agent from reward instead of labels - MDPs, value functions, tabular Q-learning, exploration versus exploitation, and multi-seed evaluation, with a runnable grid-world learner. Use when explaining why a policy fails to converge, choosing an exploration strategy, or setting up an RL experiment that reports variance.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Reinforcement learning optimises a policy from delayed reward. This skill builds
the smallest working learner so the moving parts — state, action, reward,
discount, exploration — are visible before scaling to deep networks.

Taxonomy subdomain: `ai.reinforcement-learning` (prerequisites `ai.math-foundations`,
`ai.deep-learning`).

# 2. Prerequisite knowledge

- Probability and expectation
- Markov decision processes
- Gradient descent (for the function-approximation step)
- Basic Python and simulation loops

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain state, action, reward, policy, value; run tabular Q-learning |
| 2 Intermediate | Policy gradient/actor-critic; tune exploration; multi-seed evaluation |
| 3 Advanced | Continuous control, sparse rewards, sim-to-real, variance reporting |
| 4 Expert | New algorithms or benchmarks with demonstrated capability |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/qlearn.py    tabular Q-learning on a grid world, deterministic per seed
tests/test_qlearn.py
```

Tabular and discrete. The update rule and the exploration problem are identical
in deep RL; only the function approximator changes.

# 5. Engineering methodology

1. **Define the MDP**: states, actions, transitions, reward, discount.
2. **Choose a baseline** (random or heuristic) before the learner.
3. **Learn the value** with the Bellman update.
4. **Balance exploration and exploitation**; epsilon-greedy is the reference.
5. **Evaluate across seeds**, not on one lucky run.
6. **Report variance and the compute budget** with the score.

# 6. Practical implementation procedures

1. Write the grid and reward:

   ```sh
   python3 tools/qlearn.py train --grid "S.#\n..#\n..G" --episodes 600
   # steps 4  start value 0.729
   # (0,0) -> (1,0) -> (2,0) -> (2,1) -> (2,2)
   ```

2. The update is:

   ```
   Q(s,a) ← Q(s,a) + α [ r + γ max_a' Q(s',a') − Q(s,a) ]
   ```

3. Tune `α` (step size), `γ` (horizon) and `ε` (exploration) separately.
4. Watch the success rate, not only the final policy: a policy can be right and
   the training unstable.
5. Run three seeds and report the range.
6. For continuous or high-dimensional states, replace the table with a network and
   keep the same evaluation discipline.

**Acceptance:** the agent reaches the goal on the test map, the update is correct,
and results are reported across seeds.

**Stop condition:** the policy only works on the training map — stop and test
generalisation before claiming learning. **Rollback:** keep the baseline and the
seed set for comparison.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Agent never reaches goal | exploration too low, ties not broken | raise ε, break ties randomly |
| Values all zero | reward never observed | check the goal test and step limit |
| Policy oscillates | α too high | lower the step size |
| Works on one seed | overfitting to randomness | evaluate multiple seeds |
| Learns the map, not the task | tested on the training layout only | hold out a map |
| Discount misread | γ too low | raise γ for longer horizons |
| Reward hacked | proxy reward exploited | audit the reward function |

# 8. Real-world examples

On a 3×3 grid with one blocked cell, 600 episodes with `α=0.5`, `γ=0.9`,
`ε=0.1`:

```
steps 4, start value 0.729
```

The value is `γ³ = 0.729` for a four-step path, because the reward arrives on the
transition into the goal. If the start value stays at zero, the goal was never
visited — a bug in the reward or the terminal check, not a tuning problem.

## The tie-break bug

An untrained table has equal values for every action. Taking `argmax` always
returns the first action, which may be a wall, so the agent never moves and never
learns. Breaking ties randomly fixed exactly this in the tool.

# 9. Safety and reliability considerations

- Reward is a specification; an exploited proxy can be worse than no policy.
- Training in simulation embeds the simulator's assumptions; validate downstream.
- A stochastic policy in a safety function needs a deterministic fallback.
- Report compute and seeds; an unreproducible result is an anecdote.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given an MDP, the learner implements the update and shows convergence across seeds.
- A held-out map tests generalisation.

# 11. Sources and attribution

- Sutton & Barto, *Reinforcement Learning: An Introduction* — MDPs, Q-learning.
- OpenAI Spinning Up — practical deep RL baselines.
- `ai.deep-learning` — function approximation.
- `res.statistics` — seeds, intervals and variance.

# 12. Competency requirements for progression

- **L1:** explain the MDP and run tabular Q-learning.
- **L2:** policy gradient/actor-critic, exploration tuning, multi-seed evaluation.
- **L3:** continuous control and sim-to-real.
- **L4:** new algorithms or benchmarks.
