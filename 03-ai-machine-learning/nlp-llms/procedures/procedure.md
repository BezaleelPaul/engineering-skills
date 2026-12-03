# Procedure: apply a language model

1. Inspect tokenisation on representative inputs, especially domain terms.
2. Compute the token budget: prompt, context, output.
3. Define the task metric and a held-out set.
4. Choose the intervention: prompt → retrieval → fine-tune → pretrain.
5. Build a baseline with the simplest option.
6. Evaluate on the held-out set; compare with the baseline.
7. Test adversarial inputs: injection, empty, overlong, off-topic.
8. Record model, prompt version, token budget and results.

**Acceptance:** token budget stated, intervention justified, held-out and
adversarial evaluation recorded.

**Stop:** the task needs knowledge that changes faster than retraining.

**Rollback:** keep the previous prompt/model until the new one is evaluated.
