# 01 — Computer Science

The theory and practice of computation: how problems are modelled, which algorithms and data structures solve them within which resource bounds, and what can and cannot be computed efficiently. This division supplies the mathematical spine that software, systems, AI and hardware all depend on.

| Subdomain | Level | Competency |
|---|---|---|
| `cs.algorithms` | L1 Basic | Trace and implement core algorithms (linear/binary search, sorting, traversal, recursion) and state their time and space complexity in Big-O. |
| `cs.algorithms` | L2 Intermediate | Select and adapt algorithms for a stated problem, prove correctness on edge cases, and justify the complexity trade-off against a simpler alternative. |
| `cs.algorithms` | L3 Advanced | Design problem-specific algorithms and data structures, prove asymptotic bounds, and analyse worst-case and amortised behaviour under production constraints. |
| `cs.algorithms` | L4 Expert | Publish new algorithmic techniques or lower bounds with proofs and reproducible experimental evaluation against the best known methods. |
| `cs.data-structures` | L1 Basic | Implement arrays, linked lists, stacks, queues, hash tables and binary trees, and choose one for a simple task. |
| `cs.data-structures` | L2 Intermediate | Implement balanced trees, heaps, tries and graphs, reason about locality and cache behaviour, and measure the real cost of an operation. |
| `cs.data-structures` | L3 Advanced | Design concurrent, persistent or cache-oblivious structures, and justify invariants and failure behaviour under real workloads. |
| `cs.data-structures` | L4 Expert | Invent new structures or prove lower bounds for dynamic operations, validated by implementation and benchmark. |
| `cs.discrete-mathematics` | L1 Basic | Use sets, relations, functions, propositional logic, proof by induction and basic counting correctly. |
| `cs.discrete-mathematics` | L2 Intermediate | Apply graph theory, recurrences, generating functions and modular arithmetic to model concrete engineering problems. |
| `cs.discrete-mathematics` | L3 Advanced | Build rigorous proofs of combinatorial bounds, probabilistic arguments and algebraic structures used in cryptography and verification. |
| `cs.discrete-mathematics` | L4 Expert | Contribute new combinatorial or algebraic results, or apply them to establish previously unknown limits of a computational method. |
| `cs.complexity-theory` | L1 Basic | Distinguish P, NP, NP-complete and undecidable problems and explain what a reduction demonstrates. |
| `cs.complexity-theory` | L2 Intermediate | Construct polynomial-time reductions, classify a new problem, and recognise when approximation or heuristics are the honest answer. |
| `cs.complexity-theory` | L3 Advanced | Work with parameterised, average-case and communication complexity, and use hardness results to rule out architectures before building them. |
| `cs.complexity-theory` | L4 Expert | Prove new separations, tight bounds or unconditional lower bounds, or resolve an open problem in the field. |
| `cs.programming-languages` | L1 Basic | Read and write idiomatic code in at least two paradigms, and explain static vs dynamic typing, scope and memory ownership. |
| `cs.programming-languages` | L2 Intermediate | Implement a parser, interpreter or type checker for a small language, and justify language design choices against use cases. |
| `cs.programming-languages` | L3 Advanced | Design type systems or IRs, reason about semantics and soundness, and evaluate language/runtime trade-offs for a production domain. |
| `cs.programming-languages` | L4 Expert | Create a language, formal semantics or verification technique adopted beyond a toy, with proofs or measured productivity gains. |
| `cs.concurrency` | L1 Basic | Explain threads, processes, races, deadlock and atomicity, and use a mutex or channel correctly in a small program. |
| `cs.concurrency` | L2 Intermediate | Build a correct producer/consumer or worker pool, reason about memory ordering, and test for races under load. |
| `cs.concurrency` | L3 Advanced | Design lock-free or wait-free structures, prove linearisability, and diagnose contention and false sharing on real hardware. |
| `cs.concurrency` | L4 Expert | Develop new concurrency models or verification tools, demonstrated on systems where existing approaches fail. |
| `cs.cryptography` | L1 Basic | Explain hashing, symmetric/asymmetric encryption, signatures and MACs, and use a vetted library without inventing primitives. |
| `cs.cryptography` | L2 Intermediate | Apply authenticated encryption, key derivation, TLS and signature verification correctly, and identify common misuse. |
| `cs.cryptography` | L3 Advanced | Analyse protocols for replay, downgrade and side-channel weaknesses, and design threat models for a real system. |
| `cs.cryptography` | L4 Expert | Prove security of a construction, break a deployed scheme, or contribute a primitive or protocol with peer-reviewed analysis. |

## Prerequisites and sources

### Algorithms (`cs.algorithms`)

- **Prerequisites:** `cs.discrete-mathematics`, `cs.data-structures`
- **Source (textbook):** CLRS, Introduction to Algorithms (4th ed.)
- **Source (course):** MIT OCW 6.006 Introduction to Algorithms

### Data Structures (`cs.data-structures`)

- **Prerequisites:** `cs.discrete-mathematics`
- **Source (open-textbook):** [Open Data Structures (Morin)](https://opendatastructures.org/)
- **Source (course):** MIT OCW 6.006 Introduction to Algorithms

### Discrete Mathematics (`cs.discrete-mathematics`)

- **Prerequisites:** none
- **Source (open-textbook):** [Mathematics for Computer Science (Lehman, Leighton, Meyer)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/)
- **Source (textbook):** Concrete Mathematics (Graham, Knuth, Patashnik)

### Complexity Theory (`cs.complexity-theory`)

- **Prerequisites:** `cs.discrete-mathematics`, `cs.algorithms`
- **Source (textbook):** Introduction to the Theory of Computation (Sipser)
- **Source (textbook):** Computational Complexity: A Modern Approach (Arora, Barak)

### Programming Languages (`cs.programming-languages`)

- **Prerequisites:** `cs.discrete-mathematics`
- **Source (open-textbook):** [Crafting Interpreters (Nystrom)](https://craftinginterpreters.com/)
- **Source (textbook):** Types and Programming Languages (Pierce)

### Concurrency and Parallelism (`cs.concurrency`)

- **Prerequisites:** `cs.data-structures`
- **Source (textbook):** The Art of Multiprocessor Programming (Herlihy, Shavit)
- **Source (textbook):** Java Concurrency in Practice (Goetz et al.)

### Cryptography (`cs.cryptography`)

- **Prerequisites:** `cs.discrete-mathematics`, `cs.complexity-theory`
- **Source (textbook):** Serious Cryptography (Aumasson)
- **Source (standard):** NIST FIPS 140-3 and SP 800-57
