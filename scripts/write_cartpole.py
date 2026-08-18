import os
path = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies\cartpole\analysis.md"
content = """# Cartpole \u2014 VC Analyst Investment Memo

**YC Batch:** P25 | **Location:** San Francisco, CA | **Category:** AI Infrastructure / Reinforcement Learning / Data for Frontier Models
**Team:** 2 (founder: Mateo Perez, PhD @ CU Boulder) | **Founded:** 2025 | **Website:** https://cartpole.com

**Data Confidence:** Low \u2014 The website crawl returned only a homepage with minimal content. The YC company listing provides the core description (RL environments for frontier model training). The YC launch entry for Jazzberry (AI bug finding with real code execution) provides the only product-level detail. No traction metrics, customers, revenue, or pricing are publicly available. This memo is necessarily inference-heavy relative to the others in this set.

---

## Industry Reality and Underlying Pain

The quality of frontier AI models is now determined more by post-pretraining processes \u2014 reinforcement learning from human feedback (RLHF), reinforcement learning from AI feedback (RLAIF), and process reward modeling \u2014 than by raw pretraining data volume. Pretraining scales with compute; post-training quality scales with the quality of the environments, reward signals, and evaluation frameworks that guide it.

The bottleneck has shifted: building high-quality RL environments for specific domains (code, math, multi-step reasoning, agentic tasks) is now one of the hardest problems in AI development. A good RL environment must expose the model to realistic, verifiable tasks; provide ground-truth correctness signals (not just LLM-as-judge); cover edge cases and adversarial inputs; and scale to millions of rollouts without human intervention at each step.

Frontier model labs build proprietary environments internally, but this work is expensive, specialized, and distracts from core research. Smaller but growing model companies have neither the resources nor the ML infrastructure expertise to build these environments themselves. Academic RL environments (OpenAI Gym, MuJoCo, the original CartPole balance problem) are too simple to be useful for frontier-scale training.

## Why This Problem Deserves a Company Now

The post-pretraining era has arrived definitively. OpenAI o1/o3, reasoning model variants from Anthropic, and DeepSeek R1 demonstrated that RL-based training produces qualitatively different reasoning capabilities than pretraining alone. Every model lab now has a post-training research team, and every post-training team needs environments. Three specific timing factors make 2025-2026 the right moment:

1. **RL is no longer experimental for language models.** The success of RLHF at scale and the breakthrough of reasoning models through extended chain-of-thought RL has made post-training RL a standard pipeline stage \u2014 creating sustained professional demand for environments.

2. **Code and software engineering are the highest-value RL domains.** Software engineering benchmarks (SWE-bench, HumanEval) are now primary evaluation metrics for frontier models. Building RL environments where a model can actually execute code, run tests, and receive binary correctness signals (the code either passes the test suite or it does not) is the highest-priority infrastructure problem for labs improving coding capability.

3. **The cost of building environments internally is rising.** As the task space expands to include agents, multi-step reasoning, tool use, and long-horizon planning, the engineering complexity of environment building grows faster than the ML teams building them. Outsourcing to a specialist becomes increasingly rational.

## What Customers Did Before

- **Internal environment engineering teams:** Dedicated engineers who build task generators, sandboxed execution environments, and reward functions. Expensive and slow to scale across domains.
- **Academic gym frameworks:** OpenAI Gym, Gymnasium, and predecessor environments designed for robotics and game-playing agents. Not designed for LLM-scale tasks or code evaluation.
- **Human labeling at scale (Scale AI, Surge AI, Turing):** For RLHF, human raters provide preference signals. This works for subjective quality (helpfulness, safety) but cannot scale to domains requiring verifiable correctness (math proofs, code that runs).
- **LLM-as-judge:** Using a stronger model to evaluate a weaker model outputs. Introduces systematic biases and cannot ground correctness in actual execution results.
- **Synthetic data generation:** Creating training examples programmatically. Requires careful design to avoid reward hacking and distributional artifacts.

None of these approaches provide the combination of task realism, execution-grounded correctness, and scalable environment variety that frontier post-training requires.

## Product Mechanics

Public product information is minimal. Based on the YC description and the Jazzberry launch:

**Core product \u2014 RL environments for frontier models:** Cartpole builds evaluation and training environments where AI agents complete real tasks with verifiable outcomes. The real code execution framing implies that the agent writes or modifies code that is actually executed in a sandboxed environment, and correctness is determined by test suite pass/fail rather than an LLM evaluator.

**Jazzberry \u2014 AI bug finding with real code execution:** The only publicly launched product. An AI system that receives a codebase and identifies bugs, where identified bugs are verified by actual code execution rather than pattern matching or LLM judgment. This serves dual purpose: as a standalone product for engineering teams (commercial revenue) and as a demonstration environment where models can be trained on bug-finding tasks with ground-truth correctness signals.

## Key Wedge and Differentiation

**Real code execution as ground truth:** The defining technical choice is grounding evaluation in actual execution rather than LLM judgment. This is expensive to build (requiring safe sandboxed execution at scale) but produces correctness signals that are unambiguous and manipulation-resistant. A model cannot game a test suite the way it can game an LLM-as-judge prompt.

**PhD-level RL expertise in a small team:** Mateo Perez PhD from CU Boulder in a relevant ML discipline provides domain credibility for a product whose technical depth is its primary selling point. RL environment design is genuinely specialized \u2014 not all ML engineers understand the distributional consequences of poorly designed reward functions.

**Infrastructure position in the AI stack:** If Cartpole establishes itself as the environment provider for even one or two frontier labs, it occupies a strategic chokepoint in the post-training pipeline. The relationship with a frontier lab creates both revenue stability and a data flywheel \u2014 more environments lead to more models trained, which leads to more data on what environments produce better model behavior, which leads to better environment design.

## Customer Profile

Primary customers would be:

1. **Frontier AI labs** (Anthropic, OpenAI, Google DeepMind, Meta AI, xAI) \u2014 highest-value customers, though they have large internal teams and are selective about external dependencies.
2. **Second-tier model companies** (Cohere, Mistral, AI21, Databricks, Snowflake AI, and others building domain-specific models) \u2014 more likely to outsource environment building due to smaller internal ML teams.
3. **Enterprise AI teams** fine-tuning foundation models for specific domains (financial services, legal, biomedical) where domain-specific RL environments are needed and internal ML expertise is scarce.

The Jazzberry product likely targets a broader set of engineering teams as an entry point, generating revenue and customer relationships while establishing Cartpole reputation in code-focused AI evaluation.

## Business Model and Pricing

No pricing is publicly available. Likely models:

- **Environment licensing:** License RL environments to model labs for a fixed fee or per-rollout fee. Comparable to data licensing deals.
- **API and infrastructure access:** A scalable environment execution API billed by compute consumption.
- **Data contracts:** Sell curated datasets of (task, model output, correctness signal) tuples to labs for offline training.
- **Product SaaS (Jazzberry):** Subscription or per-analysis fee for the bug-finding product targeting engineering teams.

The most defensible model is likely a hybrid: environment licensing to model labs (high-value, low-volume contracts) combined with a self-serve product (Jazzberry) generating revenue and surface area with a broader customer base.

## Competitive Landscape

- **Scale AI:** Dominant in AI data labeling including RLHF human preference data. Expanding into automated evaluation and benchmark construction. Well-funded and distribution-advantaged through existing lab relationships.
- **Bespokelabs:** Builds synthetic data and evaluation pipelines for language model post-training. Closer direct competitor to Cartpole RL environment work.
- **Braintrust / Arize / LangSmith:** LLM evaluation platforms. Overlap on the evaluation side but not on the RL training environment side.
- **Internal lab infrastructure:** At scale, frontier labs prefer proprietary environments for competitive reasons. The opportunity is at second-tier labs and enterprise teams.
- **Academic environments (ARC-AGI, SWE-bench, HumanEval, MATH):** Public benchmarks used for evaluation but not training. Cartpole opportunity is in training-quality environments rather than public evaluation benchmarks.

## Expansion Path

Near-term: establish Jazzberry as a working product with engineering team customers, using it as a proof-of-concept for Cartpole code execution infrastructure and as a source of initial revenue.

Medium-term: expand RL environment coverage from code to math reasoning, multi-step agentic tasks, and tool use. Package environments as a catalog \u2014 labs can select environments relevant to their specific training objectives.

Long-term: become the environment layer for frontier model post-training \u2014 a comprehensive library of RL environments covering the full post-training task space. A well-curated environment library becomes a standard infrastructure component, similar to how pretraining relies on curated data corpora.

Potential strategic outcome: acquisition by a frontier lab internalizing environment infrastructure, or by Scale AI adding RL-native execution capabilities.

## What Is Missing from Public Data

- Almost everything: no revenue, customers, team structure, or product demos are publicly available.
- Mateo Perez PhD research area \u2014 the specific RL sub-field matters significantly for credibility assessment.
- Whether the second team member is a co-founder, research collaborator, or early hire.
- Whether Cartpole has any lab partnerships or LOIs \u2014 without at least one lab relationship there is no evidence of product-market fit.
- Technical architecture of the execution environment \u2014 sandboxed containers, WebAssembly, cloud execution, and the latency and cost profile at scale.
- Whether Jazzberry has launched publicly and has any paying users.
- Status 12+ months after the P25 YC batch \u2014 what has been built and validated?

## Founder Interview Questions

1. Mateo, what is your PhD research specifically in, and what problem in RL environment design did your dissertation work expose that convinced you it was a company-sized opportunity?
2. Jazzberry is described as AI bug finding with real code execution. What is the actual product, who are the first users, and is it a standalone commercial tool or primarily an environment demonstration for lab conversations?
3. Do you have any lab partnerships, pilot agreements, or letters of intent from frontier model labs or second-tier model companies? If not, what does your path to a first lab customer look like?
4. The hardest technical problem in RL environment building for code is reward hacking \u2014 models learning to satisfy the reward function without actually solving the task. How do you design environments that are robust to this failure mode?
5. Scale AI is the obvious large competitor in AI training data and infrastructure. How do you think about competing with or working alongside them?
6. What is the correct business model for selling RL environments \u2014 per-environment license, per-rollout compute fee, or data contracts \u2014 and which of these are labs actually asking about?
7. You named the company after the CartPole balance problem, the Hello World of reinforcement learning. Is this a statement about your market position (infrastructure fundamentals) or is there intentional irony in building production-scale environments under that name?
8. Real code execution is expensive to run at scale \u2014 sandboxing, compute, and security requirements are significant. What do the unit economics of providing this infrastructure to a lab running millions of training rollouts look like?
9. Who is the second person on your team and what is their background?
10. Eighteen months from now, what does Cartpole look like if everything goes right \u2014 one large lab customer, a product catalog of environments, or something else entirely?
"""
with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print(f"Written: {path} ({len(content)} chars)")
