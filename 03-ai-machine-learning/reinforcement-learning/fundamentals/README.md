# Fundamentals

## The MDP

A tuple `(S, A, P, R, γ)`: states, actions, transition probabilities, reward and
discount. If any of those is undefined, the learner is optimising something else.

## Return

```
G_t = r_{t+1} + γ r_{t+2} + γ² r_{t+3} + ...
```

`γ` sets the horizon. At `γ=0.9`, a reward four steps away is worth `0.9³ = 0.729`
at the start — which is exactly the value the grid-world reports.

## Value functions

```
V(s)  = E[G_t | S_t = s]
Q(s,a) = E[G_t | S_t = s, A_t = a]
```

`Q` is what tabular methods learn; the policy is `argmax_a Q(s,a)`.

## Q-learning update

```
Q(s,a) ← Q(s,a) + α [ r + γ max_a' Q(s',a') − Q(s,a) ]
```

Off-policy: it bootstraps from the best next action, not the one taken. `α`
controls how fast old estimates are replaced.

## Exploration

- **ε-greedy**: random action with probability ε.
- **Optimistic initialisation**: start high so unvisited actions look attractive.
- **Softmax**: sample proportional to value.

Without tie-breaking or exploration, an untrained table can lock onto the first
action forever.

## On-policy versus off-policy

Q-learning is off-policy and can learn from random data. SARSA is on-policy and
learns the value of the policy actually followed, which is safer near cliffs.

## Deep RL

Replace the table with a network `Q(s,a; θ)` and minimise the TD error. The
failure modes are the same, plus instability from correlated samples and moving
targets — hence replay buffers and target networks.
