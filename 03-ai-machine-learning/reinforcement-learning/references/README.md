# References

- Sutton & Barto, *Reinforcement Learning: An Introduction* — the reference text.
- OpenAI Spinning Up — practical deep RL, PPO/SAC baselines.
- `ai.deep-learning` — networks for function approximation.
- `res.statistics` — seeds, intervals and honest reporting.
- `rob.robot-learning` — applying policies to physical systems.

## Tool limits

`qlearn.py` is tabular and discrete, with a hand-written grid world. It is a
teaching and verification artifact: it proves the update and the exploration logic
are correct, not that a deep RL stack will train. Continuous control, replay
buffers and sim-to-real are outside it.
