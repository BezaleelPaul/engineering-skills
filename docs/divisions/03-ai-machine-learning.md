# 03 — AI and Machine Learning

Systems that improve from data or experience: the mathematics that makes learning possible, the model families, the evaluation that keeps claims honest, and the operations that keep them running. Emphasis on measured generalisation, not benchmark theatre.

| Subdomain | Level | Competency |
|---|---|---|
| `ai.math-foundations` | L1 Basic | Use vectors, matrices, derivatives and probability distributions to describe a model and compute a simple gradient. |
| `ai.math-foundations` | L2 Intermediate | Derive backpropagation for a feed-forward network, apply Bayes' rule and maximum likelihood, and reason about variance and bias. |
| `ai.math-foundations` | L3 Advanced | Work with measure-theoretic probability, information theory, optimisation convergence and the linear algebra of attention. |
| `ai.math-foundations` | L4 Expert | Develop new theoretical tools or prove properties (generalisation bounds, convergence, identifiability) that change practice. |
| `ai.classical-ml` | L1 Basic | Train and evaluate linear/logistic regression, decision trees and k-NN, and explain overfitting and a train/test split. |
| `ai.classical-ml` | L2 Intermediate | Build a leakage-free pipeline with cross-validation, class imbalance handling and the right metric for the task. |
| `ai.classical-ml` | L3 Advanced | Choose and tune ensembles, calibrate probabilities, and diagnose failures from learning curves and error slices. |
| `ai.classical-ml` | L4 Expert | Contribute new estimators or evaluation methods, or show a rigorous result about when a family of methods fails. |
| `ai.deep-learning` | L1 Basic | Implement a small network from scratch, train it with SGD, and explain epochs, batches, loss and activation functions. |
| `ai.deep-learning` | L2 Intermediate | Build and train CNNs/RNNs/transformers with regularisation, mixed precision and correct data augmentation, and read learning curves. |
| `ai.deep-learning` | L3 Advanced | Design architectures and training regimes for a constrained budget, diagnose instability, and reason about scaling laws and compute trade-offs. |
| `ai.deep-learning` | L4 Expert | Propose new architectures, objectives or training methods that improve measured capability, with ablations and released code. |
| `ai.nlp-llms` | L1 Basic | Explain tokenisation, embeddings, attention and next-token prediction, and call a hosted or local model safely. |
| `ai.nlp-llms` | L2 Intermediate | Fine-tune or prompt a model for a task, build retrieval augmentation, and evaluate outputs with task-specific metrics and human review. |
| `ai.nlp-llms` | L3 Advanced | Design training/fine-tuning pipelines (LoRA, preference optimisation), control hallucination and cost, and evaluate robustness and safety. |
| `ai.nlp-llms` | L4 Expert | Advance the field through new objectives, architectures, evaluation methods or interpretability results that replicate. |
| `ai.computer-vision` | L1 Basic | Load and preprocess images, train a small classifier, and explain convolution, pooling and augmentation. |
| `ai.computer-vision` | L2 Intermediate | Build detection/segmentation pipelines with transfer learning, handle domain shift, and evaluate with the correct IoU/mAP metrics. |
| `ai.computer-vision` | L3 Advanced | Design real-time or embedded vision systems under latency/power budgets, and diagnose failure modes with slice analysis. |
| `ai.computer-vision` | L4 Expert | Create new architectures, self-supervised objectives or evaluation benchmarks that are adopted by others. |
| `ai.reinforcement-learning` | L1 Basic | Explain states, actions, rewards, policies and value functions, and run a tabular Q-learning agent on a small environment. |
| `ai.reinforcement-learning` | L2 Intermediate | Implement policy-gradient and actor-critic methods, tune exploration and reward shaping, and evaluate with multiple seeds. |
| `ai.reinforcement-learning` | L3 Advanced | Design training for continuous control or sparse rewards, handle sim-to-real and distribution shift, and report variance honestly. |
| `ai.reinforcement-learning` | L4 Expert | Produce new algorithms or benchmarks, or demonstrate a capability previously out of reach in a real environment. |
| `ai.agents` | L1 Basic | Explain the loop of observation, reasoning, action and verification, and run a tool-calling agent with bounded steps. |
| `ai.agents` | L2 Intermediate | Design tool schemas, context management and retries, and evaluate task success rate rather than response quality in isolation. |
| `ai.agents` | L3 Advanced | Design multi-step autonomous systems with sandboxing, budgets, memory and independent verification gates; measure cost per successful task. |
| `ai.agents` | L4 Expert | Define new agent architectures or evaluation methods whose gains survive adversarial and production conditions. |
| `ai.mlops` | L1 Basic | Version data and code, log experiments, and serve a trained model behind a health-checked endpoint. |
| `ai.mlops` | L2 Intermediate | Build reproducible training pipelines, model registries and monitored deployments with drift detection. |
| `ai.mlops` | L3 Advanced | Design retraining, evaluation gates and rollback for production models, and control inference cost and latency under load. |
| `ai.mlops` | L4 Expert | Define platform practices or tooling that measurably improve reliability and iteration speed across model teams. |

## Prerequisites and sources

### Mathematical Foundations (`ai.math-foundations`)

- **Prerequisites:** `cs.discrete-mathematics`
- **Source (open-textbook):** [Mathematics for Machine Learning (Deisenroth, Faisal, Ong)](https://mml-book.github.io/)
- **Source (textbook):** Deep Learning (Goodfellow, Bengio, Courville) — Part I

### Classical Machine Learning (`ai.classical-ml`)

- **Prerequisites:** `ai.math-foundations`
- **Source (textbook):** The Elements of Statistical Learning (Hastie, Tibshirani, Friedman)
- **Source (documentation):** [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html)

### Deep Learning (`ai.deep-learning`)

- **Prerequisites:** `ai.math-foundations`, `cs.algorithms`
- **Source (textbook):** Deep Learning (Goodfellow, Bengio, Courville)
- **Source (repository):** [nanoGPT (Karpathy) — minimal GPT training reference](https://github.com/karpathy/nanoGPT)

### NLP and Large Language Models (`ai.nlp-llms`)

- **Prerequisites:** `ai.deep-learning`
- **Source (paper):** Attention Is All You Need (Vaswani et al.)
- **Source (documentation):** [Hugging Face Transformers documentation](https://huggingface.co/docs/transformers)

### Computer Vision (`ai.computer-vision`)

- **Prerequisites:** `ai.deep-learning`
- **Source (textbook):** Deep Learning for Vision Systems (Elgendy)
- **Source (repository):** [torchvision reference examples](https://github.com/pytorch/vision)

### Reinforcement Learning (`ai.reinforcement-learning`)

- **Prerequisites:** `ai.math-foundations`, `ai.deep-learning`
- **Source (open-textbook):** [Reinforcement Learning: An Introduction (Sutton, Barto)](http://incompleteideas.net/book/the-book-2nd.html)
- **Source (course):** [Spinning Up in Deep RL (OpenAI)](https://spinningup.openai.com/)

### Agents and Tool Use (`ai.agents`)

- **Prerequisites:** `ai.nlp-llms`, `se.testing`
- **Source (paper):** ReAct: Synergizing Reasoning and Acting in Language Models
- **Source (article):** [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)

### MLOps and Model Operations (`ai.mlops`)

- **Prerequisites:** `ai.classical-ml`, `se.delivery-devops`
- **Source (textbook):** Designing Machine Learning Systems (Huyen)
- **Source (documentation):** [MLflow documentation](https://mlflow.org/docs/latest/index.html)
