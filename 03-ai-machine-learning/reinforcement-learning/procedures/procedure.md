# Procedure: learn a policy

1. Define the MDP: state, action, reward, discount, terminal.
2. Implement a random baseline and record its success rate.
3. Choose the learner (tabular Q-learning first).
4. Set α, γ, ε and the episode/step budget.
5. Train; log the return and success rate per episode, not only the final policy.
6. Greedy-rollout on a held-out start or map.
7. Repeat across at least three seeds.
8. Report the score, the range and the compute used.

**Acceptance:** policy reaches the goal, baseline beaten, multiple seeds reported.

**Stop:** success only on the training map.

**Rollback:** keep the baseline and seed set.
