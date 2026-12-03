# 18 — Research Methodology

Turning a question into defensible knowledge: literature review, experiment design, statistics, reproducibility, writing and peer review. This division is what separates a claim from a finding.

| Subdomain | Level | Competency |
|---|---|---|
| `res.literature-review` | L1 Basic | Search a database with keywords, distinguish primary from secondary sources, and summarise a paper accurately. |
| `res.literature-review` | L2 Intermediate | Build a structured review with inclusion criteria, extract claims and evidence, and identify the gap you will address. |
| `res.literature-review` | L3 Advanced | Conduct a systematic review, assess bias and quality, and synthesise conflicting evidence honestly. |
| `res.literature-review` | L4 Expert | Produce a review that changes how a field frames a problem, with a reproducible protocol. |
| `res.experiment-design` | L1 Basic | State a hypothesis, define variables and controls, and describe what would falsify the claim. |
| `res.experiment-design` | L2 Intermediate | Design a controlled experiment with randomisation and blocking, and choose sample sizes from a power calculation. |
| `res.experiment-design` | L3 Advanced | Design factorial or sequential experiments, handle confounders, and pre-register the analysis. |
| `res.experiment-design` | L4 Expert | Develop experimental designs or instruments that enable questions previously unanswerable. |
| `res.statistics` | L1 Basic | Compute mean, variance and confidence intervals, and interpret a p-value and effect size correctly. |
| `res.statistics` | L2 Intermediate | Choose and run the right test, check assumptions, correct for multiple comparisons, and report uncertainty. |
| `res.statistics` | L3 Advanced | Apply Bayesian, hierarchical or causal methods, and design analyses robust to model misspecification. |
| `res.statistics` | L4 Expert | Develop statistical methods or correct a widespread inferential error with demonstrated impact. |
| `res.reproducibility` | L1 Basic | Record environment, versions and commands so another person can rerun the work. |
| `res.reproducibility` | L2 Intermediate | Package code, data and configuration with a one-command reproduction, and archive it with a DOI. |
| `res.reproducibility` | L3 Advanced | Design reproducible pipelines for large experiments, and audit a result for hidden dependencies. |
| `res.reproducibility` | L4 Expert | Build reproducibility infrastructure or policy adopted by a community. |
| `res.scientific-writing` | L1 Basic | Write an abstract, methods and results section that a reader can follow without the code. |
| `res.scientific-writing` | L2 Intermediate | Write a paper with a clear contribution, honest limitations and figures that carry the argument. |
| `res.scientific-writing` | L3 Advanced | Frame a contribution for the right venue, respond to reviewers substantively, and handle authorship and conflicts. |
| `res.scientific-writing` | L4 Expert | Author work that changes practice, and mentor others through publication. |
| `res.peer-review` | L1 Basic | Review a paper for clarity, correctness and whether the evidence supports the claim. |
| `res.peer-review` | L2 Intermediate | Write a structured review with major/minor issues and a defensible recommendation. |
| `res.peer-review` | L3 Advanced | Evaluate statistical validity, reproducibility and novelty, and detect overclaiming. |
| `res.peer-review` | L4 Expert | Serve as an editor or method reviewer, and improve standards for a venue or field. |

## Prerequisites and sources

### Literature Review (`res.literature-review`)

- **Prerequisites:** none
- **Source (standard):** [Cochrane Handbook for Systematic Reviews of Interventions](https://training.cochrane.org/handbook)
- **Source (textbook):** They Say / I Say (Graff, Birkenstein) — argument framing

### Experiment Design (`res.experiment-design`)

- **Prerequisites:** `res.statistics`
- **Source (textbook):** Design and Analysis of Experiments (Montgomery)
- **Source (textbook):** Statistics for Experimenters (Box, Hunter, Hunter)

### Statistics and Inference (`res.statistics`)

- **Prerequisites:** `ai.math-foundations`
- **Source (textbook):** Statistical Inference (Casella, Berger)
- **Source (textbook):** All of Statistics (Wasserman)

### Reproducibility and Open Science (`res.reproducibility`)

- **Prerequisites:** `res.experiment-design`, `tool.git`
- **Source (open-book):** [The Turing Way — reproducible research handbook](https://the-turing-way.netlify.app/)
- **Source (standard):** [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current)

### Scientific Writing and Publishing (`res.scientific-writing`)

- **Prerequisites:** `res.literature-review`
- **Source (textbook):** Writing Science (Schimel)
- **Source (standard):** [ICMJE Recommendations — authorship and reporting](https://www.icmje.org/recommendations/)

### Peer Review and Evaluation (`res.peer-review`)

- **Prerequisites:** `res.literature-review`, `res.statistics`
- **Source (standard):** [COPE Ethical Guidelines for Peer Reviewers](https://publicationethics.org/guidance/Guidelines)
- **Source (reference):** Nature Peer Review — principles and practice
