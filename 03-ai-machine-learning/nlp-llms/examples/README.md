# Example: what BPE keeps together

```sh
python3 tools/bpe.py train --text "low lower lowest" --merges 8
# merges 6  vocab 13
# tokens 3 from 14 characters
#   low: low
#   lower: lower
#   lowest: lowest
```

Six merges turn three related words into three tokens. On a corpus of product
codes the same algorithm produces the opposite:

```
"AX-4471-B" → ["A","X","-","44","7","1","-","B"]
```

Eight tokens for nine characters — no compression, and every code costs the
context budget of a short sentence.

## Why this changes an estimate

A prompt that "looks like 1,000 words" may be 1,300 tokens in English, 2,000 in
code, and more again with non-Latin scripts. Counting characters and dividing by
four is an English heuristic, not a guarantee. Measure on the real input before
committing to a context window or a price.

## Choosing the fix

- Rare terms in a fixed domain: add tokens or accept subwords.
- Changing knowledge: retrieval, not fine-tuning.
- Wrong format: fine-tune on demonstrations.
