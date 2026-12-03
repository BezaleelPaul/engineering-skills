---
name: scientific-writing
description: Write a paper whose claims match its evidence - IMRaD structure, abstract discipline, figure-first argument, limitations and authorship, with a runnable manuscript checker. Use when drafting a paper, revising after review, or teaching a group what a defensible claim looks like.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A paper is an argument: claim, evidence, limitation. This skill makes the
structure and the claim discipline checkable before submission.

Taxonomy subdomain: `res.scientific-writing` (prerequisite `res.literature-review`).

# 2. Prerequisite knowledge

- IMRaD structure
- Literature context and gap statement
- Figures and tables as evidence
- Authorship and reporting ethics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write a clear abstract and methods section |
| 2 Intermediate | Structure a full paper, ground claims, state limitations |
| 3 Advanced | Frame a contribution for the right venue; respond to reviewers |
| 4 Expert | Author work that changes practice and mentor others |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/paper_check.py    sections, abstract length, figure refs, absolutes
tests/test_paper_check.py
```

Checks structure and surface claims, not scientific correctness. That is the
reviewers' job.

# 5. Engineering methodology

1. **One sentence claim** before drafting: "X improves Y by Z under conditions C."
2. **Evidence first**: the figure/table that supports the claim, then the prose.
3. **Methods must allow reproduction**: versions, seeds, hardware, data split.
4. **Limitations are part of the contribution**, not an apology.
5. **Title and abstract must not overclaim** beyond the results.

# 6. Practical implementation procedures

1. Draft IMRaD with a limitations section.
2. Write the abstract last; keep it 100–350 words.
3. Ensure every claim maps to a figure, table or citation.
4. Audit the draft:

   ```sh
   python3 tools/paper_check.py audit paper.md
   # 0 error(s), 0 warning(s); abstract 120 words; 2 figure/table ref(s)
   ```

5. Remove absolutes ("proves", "revolutionary") unless literally true.
6. Check authorship against contribution, and disclosures.
7. Re-audit after revisions; keep the response letter evidence-based.

**Acceptance:** all required sections, abstract in range, every major claim
grounded, limitations stated, no unsupported absolutes.

**Stop condition:** the central claim cannot be supported by the results — stop
and narrow the claim, not the evidence. **Rollback:** keep earlier drafts and
reviewer correspondence; they are part of the record.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Reviewer says "overclaimed" | abstract beyond results | state the measured effect and conditions |
| "Cannot reproduce" | missing versions/seeds | complete the methods section |
| Weak contribution | no clear gap statement | rewrite the introduction around the gap |
| Figures unreadable | afterthought | design the figure to carry the claim |
| Missing limitations | fear of weakness | state them; reviewers find them anyway |
| Authorship dispute | no contribution record | agree criteria early (ICMJE) |

# 8. Real-world examples

A manuscript with all sections, a 120-word abstract and two figure references
audits clean. Remove the limitations section and it warns; write "this proves the
design is revolutionary" and the claim check fires.

The tool is deliberately shallow: it cannot tell whether the 12% improvement is
real. It only ensures the paper gives a reviewer the structure and pointers to
find out.

# 9. Safety and reliability considerations

- Do not submit before checking data availability and licence terms.
- Report negative or null results honestly; they are results.
- Disclose conflicts and funding.
- Never include patient-identifiable or restricted data.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a draft, the learner reaches a clean audit and states the central claim in
  one sentence with its evidence.
- A reviewer can map each claim to a figure or citation.

# 11. Sources and attribution

- Schimel, *Writing Science* — story structure and claim discipline.
- ICMJE Recommendations — authorship, disclosures, reporting.
- Nature/venue author guidelines — format and abstract limits.

# 12. Competency requirements for progression

- **L1:** clear abstract and methods.
- **L2:** full structured paper with grounded claims.
- **L3:** venue framing and reviewer response.
- **L4:** work that changes practice.
