---
name: peer-review
description: Write and audit a referee report that is useful and defensible - structured summary/strengths/weaknesses/recommendation, location-grounded claims, tone and confidentiality, with a runnable review checker. Use when reviewing a paper, assessing a colleague's report, or training a group on review standards.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A review is an argument about evidence. This skill makes the structure explicit,
grounds claims in the manuscript, and separates "this is wrong" from "I would
have done it differently".

Taxonomy subdomain: `res.peer-review` (prerequisites `res.literature-review`,
`res.statistics`).

# 2. Prerequisite knowledge

- The paper's field and its standard methods
- Statistical validity and effect sizes (`res.statistics`)
- Publication ethics and confidentiality
- Constructive criticism

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Summarise a paper and state one substantive concern |
| 2 Intermediate | Produce a structured, evidence-grounded review with a recommendation |
| 3 Advanced | Judge statistical validity, reproducibility and novelty; detect overclaiming |
| 4 Expert | Editorial or method-review leadership that raises standards |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/review_check.py    structure, recommendation, locations and tone audit
tests/test_review_check.py
```

Checks form and evidence pointers, not whether the criticism is correct. That
judgement is the reviewer's.

# 5. Engineering methodology

1. **Read for the claim**, then for the evidence that supports it.
2. **Separate three questions**: is it correct, is it novel, is it useful?
3. **Ground every major point in a location** (line, section, figure, table).
4. **Separate required changes from suggestions**, and say which is which.
5. **Keep the tone about the work**, never the authors.
6. **Check conflicts and confidentiality** before reading further.

# 6. Practical implementation procedures

1. Summarise the paper in your own words; if you cannot, read again.
2. List strengths that matter (not politeness).
3. List weaknesses with evidence and a concrete fix.
4. Audit the draft:

   ```sh
   python3 tools/review_check.py audit review.md
   # completeness 95/100  words 47  locations 3
   # recommendation: major revision
   ```

5. Remove absolutes and ungrounded claims.
6. Choose a recommendation consistent with the weaknesses.
7. Submit through the venue's channel; keep the manuscript confidential.

**Acceptance:** all four sections, a recognised recommendation, at least three
location references, no unsupported absolutes.

**Stop condition:** the work is outside your expertise, or a conflict exists —
stop and decline the review. **Rollback:** none; a submitted review cannot be
unsent, so audit before submitting.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "Clearly wrong" with no evidence | opinion, not review | cite the line and the reason |
| Review is a rewrite request | taste, not correctness | separate suggestion from requirement |
| No recommendation | incomplete | state accept/minor/major/reject |
| Personal tone | frustration | critique the work, not the authors |
| Novelty judged by citation count | weak proxy | compare to the nearest prior work |
| Shared manuscript | confidentiality breach | never forward or upload |

# 8. Real-world examples

A review with all four sections, three location references and one very short
section:

```sh
python3 tools/review_check.py audit review.md
# completeness 95/100  words 47  locations 3
# recommendation: major revision
#   warning recommendation   section is very short; expand the reasoning
```

The warning is useful: a one-line recommendation does not tell the authors what
would change your mind. Expanding it is the difference between a verdict and a
review.

# 9. Safety and reliability considerations

- Manuscripts are confidential; do not use tools that upload them.
- Declare conflicts of interest before reading.
- Do not let a student or assistant review in your name without disclosure.
- Reject work you cannot evaluate rather than bluffing.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a paper and a draft review, the learner improves structure, grounding and
  tone, and justifies the recommendation.
- A reviewer can map each weakness to a location.

# 11. Sources and attribution

- COPE Ethical Guidelines for Peer Reviewers — confidentiality and conduct.
- ICMJE Recommendations — authorship and review ethics.
- Nature peer-review guidance — constructive report structure.

# 12. Competency requirements for progression

- **L1:** summarise and identify one concern.
- **L2:** structured, grounded review with a recommendation.
- **L3:** statistical and reproducibility assessment.
- **L4:** editorial standards leadership.
