# References

- Sennrich et al. (2016) — BPE for subword units.
- Vaswani et al. (2017) — the transformer.
- Karpathy, *nanoGPT* — training reference.
- `ai.deep-learning` — the model the tokens feed.
- `ai.agents` — using the model as a tool-using agent.

## Tool limits

`bpe.py` is a teaching implementation: no normalisation, no byte fallback, no
special tokens, and merges are learned from the supplied text only. It shows the
mechanism and its cost implications; it is not a drop-in tokenizer for a
production model.
