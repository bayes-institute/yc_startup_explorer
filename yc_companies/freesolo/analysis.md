# Investment Memo: Freesolo

**Batch:** P25 (Spring 2025)  
**Stage:** Early  
**Sector:** AI / Reinforcement Learning / B2B Model Infrastructure  
**Location:** San Francisco, CA  
**Team Size:** 4  
**YC Partner:** Pete Koomen

---

## 1. Industry Reality and Underlying Pain

Companies deploying AI agents and LLM-powered products are hitting a well-documented wall: general-purpose frontier models are expensive, slow, and often mediocre at domain-specific tasks. The reflex solution of prompt engineering, RAG, or naive fine-tuning delivers marginal gains. The harder problem is that user-trajectory data (the sequence of actions a user takes, the intermediate steps of an agent's reasoning, the correction signals from real workflow completions) is the richest signal for improving model behavior, but it is almost universally wasted. It sits in product logs, session replays, and human feedback queues that no one has the tooling to convert into model improvements efficiently.

Meanwhile, the model training ecosystem is fragmented and hostile to product teams. Fine-tuning requires GPU clusters, ML engineering talent, and expertise in distributed training, resources that belong to research labs, not application companies. The gap between wanting a model that excels at a specific task and having a deployable adapter that outperforms the frontier model at a fraction of the cost is enormous and mostly involves glue code, infrastructure wrangling, and painful iteration loops.

---

## 2. Why This Problem Deserves a Company Now

Three things are true simultaneously that were not true two years ago. First, LoRA and QLoRA have made fine-tuning small adapters on top of large base models dramatically cheaper and faster, such that a specialized adapter can match a larger general model on a narrow task at 10-100x lower inference cost. Second, reinforcement learning algorithms like GRPO (Group Relative Policy Optimization) have made it practical to reward-train models on tasks where you can score outputs but cannot write the ideal answer, meaning product teams can improve model behavior from their own product signals without labeled datasets. Third, the proliferation of agentic products has created a new asset: user trajectory data. Products that run AI agents against real user workflows generate dense sequences of actions, outcomes, and implicit feedback that are training gold for task-specific adapters, if you have the infrastructure to use it.

Freesolo is positioned exactly at this intersection: tooling that converts user-trajectory data into specialized adapters via a managed training-and-serving pipeline, accessible via CLI.

---

## 3. What Customers Did Before

Before Freesolo, a company wanting to fine-tune a model on its proprietary workflow data had to hire ML engineers with experience in distributed training frameworks (PyTorch with FSDP or DeepSpeed), provision GPU clusters (AWS, GCP, or Lambda Labs), build or buy dataset pipelines to format proprietary data into training-ready formats, choose and implement a fine-tuning algorithm (SFT, DPO, RLHF, PPO) with limited documentation on what works for their task type, set up serving infrastructure for the resulting adapter (vLLM, TGI, custom inference), and maintain all of this as base models iterate. Most companies simply did not do this. They either stayed on expensive frontier APIs and accepted mediocre task performance, or they hired consultants for one-time fine-tuning projects that immediately went stale.

---

## 4. Product Mechanics

Freesolo's core product is "Flash," a CLI-based training-and-serving platform for LoRA adapters. The workflow: write a TOML config file defining the base model, training algorithm, and dataset; run `flash train config.toml`; Freesolo handles all infrastructure (GPU provisioning, training loop, checkpointing); the resulting adapter is deployed to managed serving behind an OpenAI-compatible API endpoint.

Three training algorithms are supported. SFT (Supervised Fine-Tuning) learns from prompt/answer pairs; appropriate when you have examples of desired output. GRPO (Group Relative Policy Optimization) is RL training using a reward function that scores the model's own completions; the key fit for agentic product teams who can evaluate outputs but cannot hand-write ideal answers. OPD (On-policy Distillation) uses a managed teacher model (GLM 5.2 by default) to grade the student model's completions token-by-token; appropriate when a large model already does the task and you want a smaller one to match it without labeled data.

Pricing is transparent and pre-flight estimated (the --cost flag). Training is priced per run. Serving is priced per token. The OpenAI-compatible API means zero integration lift for teams already calling frontier models.
---

## 5. Key Wedge and Differentiation

The wedge is the GRPO/environment-based training path targeting AI-native product companies. These companies have exactly the asset Freesolo is designed to exploit: a product that generates scored outputs (task completed/failed, user rating, downstream conversion) that can serve as a reward signal. Traditional ML infrastructure does not make this easy. Freesolo's environments abstraction, where the product defines the reward function and Flash handles the RL loop, is the core innovation that turns product signals into model improvements without requiring a dataset of labeled examples.

The prior product (Clado: Deep Research for People, also launched under Freesolo) suggests the team originally built for itself before pivoting to infrastructure. That pattern of dog-fooding your own training infrastructure on a consumer product gives the team ground truth on what is actually painful, which is a meaningful advantage over infra companies that never deployed production agents.

The OpenAI-compatible serving API is a strong adoption mechanic: it requires near-zero code change for teams to experiment with a Freesolo-trained adapter versus their existing frontier model API call.

---

## 6. Customer Profile

Primary customers are AI-native product companies, typically 5-50 engineer companies, that have shipped an LLM-powered feature or agent and are hitting cost or quality ceilings with frontier APIs. Specifically: companies whose products generate scored or evaluable outputs (search, code generation, document processing, customer support routing, data extraction) and who have enough production traffic to generate meaningful training signal. Secondary customers are ML teams at larger companies who want to fine-tune models on proprietary data without managing GPU infrastructure. Enterprise teams with sensitive data are a natural expansion given the OpenAI-compatible API and the potential for private deployment.

---

## 7. Business Model and Pricing

Usage-based pricing on two dimensions: training run cost (quoted pre-flight, priced to steps completed) and inference token cost (pay-per-token on managed serving). This is a clean model for a developer infrastructure company: no seats, no minimums, costs track directly with value delivered (models trained, tokens served). The per-token inference margin should improve at scale as Freesolo can batch adapters on shared GPU infrastructure more efficiently than a single-tenant customer could. Potential expansion: enterprise contracts with SLA guarantees, private VPC deployment, reserved capacity, and professional services for companies with complex custom environments. The managed teacher model (GLM 5.2) suggests there may also be a cost arbitrage play: Freesolo likely procures inference from commodity providers and wraps it with their training loop.

---

## 8. Competitive Landscape

- **Managed fine-tuning APIs** (OpenAI fine-tuning, Together AI, Fireworks AI): Offer SFT fine-tuning on hosted infrastructure; limited or no RL training support; no environment/reward-function abstraction; no trajectory-native workflow.
- **MLOps platforms** (Modal, Replicate, RunPod): Provide GPU compute and some model serving; no training algorithm abstraction; require ML engineering expertise to use.
- **Full ML platforms** (AWS SageMaker, Google Vertex AI, Azure ML): Enterprise-grade, full lifecycle; massive complexity overhead; priced for enterprises; not developer-first.
- **Open-source training libraries** (Axolotl, LLaMA-Factory, trl): Free but require self-managed infrastructure, ML expertise, and substantial integration work.
- **Specialized RL training companies** (emerging, pre-product): A few research-adjacent startups exploring RLHF/RLVR tooling, but none with a comparable developer-first CLI and managed serving in one product.

Freesolo's differentiation is the combination of developer simplicity (one CLI, one TOML config), RL training support (GRPO plus environments), and end-to-end managed infrastructure including serving. No current competitor bundles all three.

---

## 9. Expansion Path

Phase 1: Grow adoption among AI-native startups through the YC network and developer communities; focus on GRPO use cases where the feedback loop advantage is most defensible. Phase 2: Build out the environments library with pre-built reward functions for common task types (code execution, web agent, document extraction, customer support), lowering the barrier for companies without ML engineers to define custom rewards. Phase 3: Enterprise offering with private deployment, SSO, audit logging, and SLA-backed serving for regulated industries. Phase 4: Model marketplace where companies can share or sell adapters trained on non-proprietary data, making Freesolo a distribution layer for specialized models. Phase 5: Expand to multi-modal and agent-native fine-tuning as the agent ecosystem matures.
---

## 10. What Is Missing from Public Data

- Customer traction: number of paying companies, ARR, training runs completed, token volume on managed serving. The infrastructure is described clearly but there is no signal on adoption.
- Base model support breadth: The TOML config references a supported base model list, but which models are supported? Llama, Mistral, Qwen, Gemma? This determines whether ML teams can use their preferred open-weight model or are locked into Freesolo's choices.
- The Clado pivot story: The team previously launched Clado: Deep Research for People. Understanding whether that product was killed, spun off, or became internal training data for Freesolo's own methodology matters for assessing pivot risk and the team's ability to commit.
- Training cost economics: What is the gross margin on a training run? Inference margin? GPU procurement strategy (spot instances vs. reserved)?
- Security and data handling: Fine-tuning customers are uploading potentially sensitive proprietary datasets. SOC 2, data residency, and deletion guarantees are not described.
- Competitive moat depth: Is the GRPO implementation proprietary or wrapping trl/veRL? The environment abstraction is the real IP, and how much of it is built versus assembled from open source matters for defensibility.

---

## 11. Founder Interview Questions

1. You launched as Clado: Deep Research for People before Freesolo. Walk me through that pivot. Did you use Clado's own agent workflows to dog-food Flash, and what did that experience teach you about what product teams actually need?
2. The GRPO/environments abstraction is your core wedge. Can you show me a concrete example of a customer's reward function and training loop, and what performance improvement they saw versus the base model they were calling before?
3. What base models do you currently support, and what is your strategy as new open-weight models release (Llama 4, Qwen 3, etc.)? How quickly can you add support for a new base?
4. Who are your first paying customers, what task are they training for, and how did you find them?
5. Fine-tuning requires customers to upload their proprietary training data to your infrastructure. How are you handling data security, isolation between customers, and deletion guarantees? Is a self-hosted option on the roadmap?
6. What is your gross margin on a training run, and what does the economics look like at different scales of training volume?
7. The OpenAI-compatible API for serving is a smart adoption mechanic. Are you seeing customers A/B test Freesolo adapters against frontier models, and what does the quality/cost tradeoff look like in practice?
8. How are you thinking about the environment/reward-function library? Are you building pre-built environments for common task types, and which ones are you prioritizing?
9. What is the boundary between what Freesolo handles and what the customer must build themselves when defining a custom GRPO environment? Where does complexity still leak through to the customer?
10. Pete Koomen (Optimizely co-founder) is your YC partner. How are you leveraging his background in product analytics and A/B testing for your go-to-market, particularly the argument that model fine-tuning is essentially the next evolution of product experimentation?
