# References

- Sutton & Barto, *Reinforcement Learning* — learning foundations.
- Zhao et al., *ACT/ALOHA* — imitation for fine manipulation.
- Wilson (1927) — the score interval used by the tool.
- `res.statistics` — power, intervals and experimental design.
- `ai.reinforcement-learning` — the learner behind the policy.
- `rob.dynamics-control` — the controller the policy commands.

## Tool limits

`eval.py` computes a Wilson interval and a two-proportion difference interval. It
does not design the experiment, does not correct for multiple comparisons, and
cannot tell whether the trials are independent. Those decisions decide whether the
number means anything.
