---
name: nlp-llms
description: Work with language models from tokens outward - byte-pair tokenisation, embeddings, attention and context windows, pretraining versus fine-tuning, and evaluation with perplexity and task metrics, with a runnable BPE trainer. Use when explaining why a model splits a word oddly, estimating context or cost, or choosing between prompting, fine-tuning and retrieval.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A language model is a tokenizer, a sequence model and a training objective. This
skill starts at the tokenizer, because context limits, cost and many failures are
token-level facts before they are model-level ones.

Taxonomy subdomain: `ai.nlp-llms` (prerequisite `ai.deep-learning`).

# 2. Prerequisite knowledge

- Embeddings and vector similarity
- Attention and the transformer block
- Gradient descent and regularisation
- Probability and cross-entropy

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain tokens, embeddings and next-token prediction |
| 2 Intermediate | Train/tokenise with BPE; fine-tune; evaluate with task metrics |
| 3 Advanced | Architecture and data-mixture choices under a compute budget |
| 4 Expert | New objectives, architectures or capabilities with ablations |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/bpe.py    learns merges from a corpus and tokenises with them
tests/test_bpe.py
```

Toy-scale BPE. Production tokenizers add normalisation, byte fallback and special
tokens; the merge algorithm is the same.

# 5. Engineering methodology

1. **Look at the tokens first**: vocabulary, splitting of domain terms, context
   length.
2. **Estimate context and cost** from tokens, not characters.
3. **Choose the intervention**: prompt, retrieval, fine-tune or pretrain, in
   increasing cost.
4. **Evaluate on a held-out task**, with a metric that matches the use.
5. **Check failure modes**: hallucination, prompt injection, truncation.

# 6. Practical implementation procedures

1. Inspect tokenisation:

   ```sh
   python3 tools/bpe.py train --text "low lower lowest" --merges 8
   # merges 6  vocab 13
   # tokens 3 from 14 characters
   ```

2. Count tokens before sending: `tokens ≈ characters / 4` is a rough English
   estimate, not a rule; code and non-English text differ.
3. Compute context fit: prompt + retrieved context + output must fit the window.
4. Prefer retrieval over fine-tuning when the knowledge changes.
5. Evaluate with exact match, F1 or a judged rubric, and record the prompt.
6. Test with adversarial input (injection, long context, empty input).

**Acceptance:** token budget stated, intervention justified, held-out evaluation
recorded, failure modes tested.

**Stop condition:** the task needs knowledge that changes faster than retraining —
stop and use retrieval. **Rollback:** keep the previous prompt/model/prompt-version
until the new one is evaluated.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Context overflow | counted characters | count tokens |
| Odd word splits | rare domain terms | add tokens or accept subwords |
| Cost surprise | output tokens uncounted | budget prompt + completion |
| Fine-tune forgets | small data, high LR | fewer steps, lower LR, mix data |
| Good benchmark, bad product | metric mismatch | evaluate the real task |
| Prompt injection | untrusted context | separate instructions from data |
| Non-determinism confuses tests | sampling | temperature 0 for evaluation |

# 8. Real-world examples

Training BPE on `low lower lowest` with 8 requested merges learns 6:

```
vocab 13 = 7 characters + 6 merges
tokens 3 for the three words
```

The first merge joins the most frequent adjacent pair. That is why `the` and
common suffixes become single tokens while a product code shatters into
characters — and why a prompt full of codes can cost several times the token
estimate.

# 9. Safety and reliability considerations

- Untrusted text in the context can carry instructions; keep a trust boundary.
- Models hallucinate; retrieve and cite where the answer must be checkable.
- Log prompts and versions; without them a regression is unreproducible.
- Context windows are not memory; long inputs degrade attention and cost.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a corpus, the learner reports token counts and a context budget.
- A held-out evaluation and an injection test are recorded.

# 11. Sources and attribution

- Sennrich et al., *Neural Machine Translation of Rare Words with Subword Units* — BPE.
- Vaswani et al., *Attention Is All You Need* — the transformer.
- Karpathy, *nanoGPT* — minimal training reference.
- `ai.deep-learning` — the model the tokens feed.

# 12. Competency requirements for progression

- **L1:** tokens, embeddings, next-token prediction.
- **L2:** tokenisation, fine-tuning, task evaluation, injection testing.
- **L3:** architecture/data choices under a budget.
- **L4:** new methods with ablations.
