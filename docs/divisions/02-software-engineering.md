# 02 — Software Engineering

Building software that other people can change safely: architecture, design, testing, debugging, version control, API contracts, security and delivery. The discipline is defined by evidence — a change is done when a check proves it, not when it compiles.

| Subdomain | Level | Competency |
|---|---|---|
| `se.architecture` | L1 Basic | Separate concerns into modules with clear responsibilities and explain coupling and cohesion in a small codebase. |
| `se.architecture` | L2 Intermediate | Design a layered or modular system with documented boundaries, data ownership and failure behaviour, and defend it in review. |
| `se.architecture` | L3 Advanced | Make architectural trade-offs under real constraints (latency, cost, team topology, migration risk) and record decisions as ADRs. |
| `se.architecture` | L4 Expert | Define architectures that survive scale and organisational change, or publish an evaluated pattern with measured outcomes. |
| `se.design-patterns` | L1 Basic | Apply naming, small functions, error handling and the single-responsibility principle to new code. |
| `se.design-patterns` | L2 Intermediate | Refactor duplicated or tangled code safely behind tests, and choose patterns only where they remove a demonstrated pressure. |
| `se.design-patterns` | L3 Advanced | Set code-quality standards for a team, design extension points, and remove accidental complexity without breaking consumers. |
| `se.design-patterns` | L4 Expert | Develop new design techniques or empirically show which practices reduce defect and change cost in a given context. |
| `se.testing` | L1 Basic | Write unit tests with arrange/act/assert, cover edge cases, and run them in CI. |
| `se.testing` | L2 Intermediate | Design a test pyramid with integration and end-to-end layers, isolate flaky sources, and use coverage as a signal rather than a goal. |
| `se.testing` | L3 Advanced | Design property-based, mutation and performance tests, and decide what not to test based on risk and cost. |
| `se.testing` | L4 Expert | Develop testing methods or tooling that find real defects in production-scale systems, with measured detection rates. |
| `se.debugging` | L1 Basic | Read a stack trace, reproduce a bug reliably, and use logging or a debugger to locate the failing line. |
| `se.debugging` | L2 Intermediate | Form and falsify hypotheses systematically, bisect regressions, and isolate environment, data and concurrency causes. |
| `se.debugging` | L3 Advanced | Diagnose production incidents from partial evidence (metrics, traces, profiles), and design observability that shortens time-to-cause. |
| `se.debugging` | L4 Expert | Create debugging methodologies or tooling that materially reduce mean time to resolution across teams. |
| `se.version-control` | L1 Basic | Commit coherent changes, write useful messages, branch and merge without losing work. |
| `se.version-control` | L2 Intermediate | Rebase and resolve conflicts deliberately, review diffs for correctness and scope, and keep history bisectable. |
| `se.version-control` | L3 Advanced | Design branching and release strategies for a team, recover from history mistakes safely, and automate policy checks. |
| `se.version-control` | L4 Expert | Build tooling or workflows adopted across projects that measurably reduce integration failures. |
| `se.api-design` | L1 Basic | Expose a function or endpoint with clear inputs, outputs and error cases, and validate untrusted input. |
| `se.api-design` | L2 Intermediate | Design a versioned REST or RPC interface with consistent errors, pagination and idempotency, and write a usable reference. |
| `se.api-design` | L3 Advanced | Design contracts for backward compatibility and evolution, choose sync vs async boundaries, and model failure and rate limits explicitly. |
| `se.api-design` | L4 Expert | Define interface standards adopted beyond one product, with measured developer-experience and reliability outcomes. |
| `se.application-security` | L1 Basic | Avoid injection, XSS and hard-coded secrets; hash passwords with a modern KDF and validate input at trust boundaries. |
| `se.application-security` | L2 Intermediate | Threat-model a feature, apply authentication/authorisation correctly, and handle dependency and supply-chain risk. |
| `se.application-security` | L3 Advanced | Design secure multi-tenant systems, audit for authorisation bypass and injection at depth, and run a vulnerability response process. |
| `se.application-security` | L4 Expert | Find and responsibly disclose novel classes of vulnerability, or build security tooling with measured detection impact. |
| `se.delivery-devops` | L1 Basic | Build reproducibly, run the test suite in CI, and deploy a change with a documented rollback. |
| `se.delivery-devops` | L2 Intermediate | Automate build/test/deploy pipelines, manage configuration and secrets, and instrument logs, metrics and health checks. |
| `se.delivery-devops` | L3 Advanced | Design progressive delivery (canaries, feature flags), capacity and failure-domain strategy, and measurable SLOs. |
| `se.delivery-devops` | L4 Expert | Define delivery platforms or reliability practices that change how an organisation ships, with measured lead time and error-budget outcomes. |

## Prerequisites and sources

### Software Architecture (`se.architecture`)

- **Prerequisites:** `cs.data-structures`, `cs.algorithms`
- **Source (textbook):** Fundamentals of Software Architecture (Richards, Ford)
- **Source (article):** Documenting Architecture Decisions (Nygard)

### Design and Code Quality (`se.design-patterns`)

- **Prerequisites:** `se.architecture`
- **Source (textbook):** A Philosophy of Software Design (Ousterhout)
- **Source (textbook):** Refactoring (Fowler, 2nd ed.)

### Testing and Verification (`se.testing`)

- **Prerequisites:** `se.design-patterns`
- **Source (textbook):** The Art of Software Testing (Myers, Sandler, Badgett)
- **Source (article):** Google Testing Blog — test sizes and the test pyramid

### Debugging and Diagnosis (`se.debugging`)

- **Prerequisites:** `se.testing`
- **Source (textbook):** Debugging (Agans)
- **Source (open-book):** [Google SRE Book — effective troubleshooting](https://sre.google/sre-book/table-of-contents/)

### Version Control and Collaboration (`se.version-control`)

- **Prerequisites:** none
- **Source (open-book):** [Pro Git (Chacon, Straub)](https://git-scm.com/book/en/v2)
- **Source (standard):** [Conventional Commits specification](https://www.conventionalcommits.org/en/v1.0.0/)

### API and Interface Design (`se.api-design`)

- **Prerequisites:** `se.architecture`
- **Source (guide):** [Google API Design Guide](https://cloud.google.com/apis/design)
- **Source (reference):** [Stripe API reference — idempotency and error design](https://docs.stripe.com/api)

### Application Security (`se.application-security`)

- **Prerequisites:** `se.api-design`, `cs.cryptography`
- **Source (standard):** [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
- **Source (standard):** [OWASP Top 10](https://owasp.org/www-project-top-ten/)

### Delivery and Operations (`se.delivery-devops`)

- **Prerequisites:** `se.testing`, `se.version-control`
- **Source (textbook):** Accelerate (Forsgren, Humble, Kim)
- **Source (open-book):** [Google SRE Workbook — SLOs and error budgets](https://sre.google/workbook/table-of-contents/)
