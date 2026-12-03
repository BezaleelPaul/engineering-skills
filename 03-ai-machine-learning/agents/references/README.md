# References

- Yao et al., *ReAct* — interleaving reasoning and tool actions.
- Anthropic, *Building effective agents* — when a workflow beats an agent.
- `ai.nlp-llms` — the model and prompt layer.
- `se.testing` — fixtures and regression suites.
- `application-security` — permissions and untrusted input.

## Tool limits

`traj.py` grades a trajectory against an expected one. It does not execute tools,
call a model, or judge whether the final answer is correct — it measures the path.
A path can be clean and the answer wrong; pair it with a correctness check.
