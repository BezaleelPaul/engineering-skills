# Fundamentals

## Tokenisation

Text becomes a sequence of integer ids. Byte-pair encoding starts from characters
and repeatedly merges the most frequent adjacent pair:

```
["l","o","w"] → ["lo","w"] → ["low"]
```

The vocabulary is the set of characters plus the learned merges. Common words and
suffixes become single tokens; rare domain terms split into pieces.

## Why tokens matter

- **Context** is measured in tokens, not characters.
- **Cost** is per token, input and output separately.
- **Failure** often starts at the split: a model cannot reason cleanly about a
  code that fragments into six pieces.

## Embeddings

Each token id maps to a vector. Similar contexts pull vectors together, which is
why vector search works for retrieval but does not guarantee factual accuracy.

## Attention

```
Attention(Q,K,V) = softmax(QKᵀ/√d) V
```

Every position attends to every other within the window; cost grows with the
square of the sequence length in the naive form. That is why long context is
expensive even when it fits.

## Pretraining versus fine-tuning

| Stage | Data | Changes |
|---|---|---|
| pretraining | large unlabelled corpus | general next-token ability |
| fine-tuning | task demonstrations | behaviour and format |
| retrieval | external documents | knowledge at inference time |

Prefer the cheapest intervention that fixes the failure. Retrieval for changing
knowledge, fine-tuning for behaviour, pretraining almost never.

## Evaluation

Perplexity measures surprise on held-out text. It is a language-model metric, not
a task metric. Use exact match, F1, or a judged rubric for the actual use, and
record the prompt and model version.

## Prompt injection

Instructions and data share one channel. Text retrieved from the web can contain
commands; a trust boundary and output validation are the mitigations.
