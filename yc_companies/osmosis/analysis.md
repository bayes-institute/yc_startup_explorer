# Osmosis -- Investment Memo

**Batch:** W25 | **Stage:** Early | **Location:** San Francisco, CA
**Tagline:** Reinforcement Learning for AI Agents
**Website:** https://osmosis.ai

---

## 1. Industry Reality and Underlying Pain

The explosion of AI agent deployment in 2024-2025 has exposed a fundamental infrastructure gap: there is no good way to make an LLM-based agent reliably improve at a specific task over time. The dominant workflow for teams building AI agents today is manually adjusting prompts, adding examples to context, and iterating on system messages whenever the model makes an error. This works up to a point -- but it is inherently brittle, does not generalize, and does not accumulate learning. Each new edge case requires another manual intervention.

The problem compounds in multi-step agentic workflows. If a model has a 95 percent success rate per step and a task requires 10 sequential steps, the end-to-end success rate drops below 60 percent. At 20 steps, the math becomes untenable. And unlike a prompt tweak that improves one step, there is no simple fix for this compounding failure -- you need a model that actually learns to be reliable at the task.

The existing options are unsatisfying. Fine-tuning on supervised data requires large labeled datasets that do not exist for most domain-specific tasks. Prompt engineering has a ceiling. Retrieval augmentation helps with knowledge but not with reasoning and decision quality. What is missing is a principled way to use reinforcement learning -- the technique that produced the most dramatic capability improvements in game-playing AI and recently in LLM reasoning -- to improve AI agents on specific real-world tasks.

---

## 2. Why This Problem Deserves a Company Now

Several infrastructure realities have aligned to make this tractable in 2024-2025:

**RL for language is now proven.** RLHF was the key technique behind ChatGPT usability, and more recently, RL over chain-of-thought reasoning has shown dramatic improvements in mathematical and coding tasks. The techniques exist; the gap is that they are locked inside major foundation model labs and not accessible to companies building on top of those models.

**Agentic AI is exploding, but improvement tooling is primitive.** Thousands of companies are now building LLM-powered workflows -- code agents, research agents, customer service agents, financial analysis agents. Every single one of them needs a way to make those agents more reliable over time. The current state of the art is still mostly prompt engineering.

**Compute costs have dropped enough to make RL training economically viable at smaller scale.** RL training is compute-intensive, but the drop in GPU costs and the availability of spot compute have made short training runs on domain-specific tasks economical for a growing set of companies.

Osmosis is building the infrastructure layer that allows any company to apply RL post-training to their specific agentic use case without needing the internal expertise that only foundation model labs currently have.

---

## 3. What Customers Did Before

Companies building AI agents before Osmosis have relied on a limited toolkit:

- **Prompt engineering and few-shot examples:** Effective for initial deployment but cannot systematically improve reliability over time and breaks with edge cases.
- **Supervised fine-tuning on labeled data:** Requires expensive human annotation and large datasets that do not exist for most domain-specific tasks. Difficult to update continuously.
- **RAG and context stuffing:** Addresses knowledge gaps but does not improve the agent s reasoning or decision-making quality.
- **Model switching and ensembling:** Teams try different base models hoping one works better for their use case, but this is trial and error rather than systematic improvement.
- **Accepting high failure rates:** For many agentic applications, teams have simply accepted that their agent will fail on 20-40 percent of tasks and built human-in-the-loop fallback systems.

None of these approaches allow an agent to actually learn from its experiences in a domain-specific way.

---

## 4. Product Mechanics

Osmosis is a post-training platform delivered as a CLI-based tool designed to be used by developers and AI agents themselves. Key components:

- **Compute orchestration:** Manages the compute infrastructure required for RL training runs, handling job scheduling, GPU allocation, and scaling automatically.
- **Reward modeling:** Helps teams define and implement reward signals for their specific tasks -- arguably the hardest part of applying RL, since you need to specify what good looks like for the agent s behavior in a given domain.
- **Training run observability:** Provides visibility into training runs -- metrics, convergence signals, evaluation results -- so developers can understand whether a training run is working and when to stop or adjust.
- **Tool-use training:** The platform can sync agentic tools from GitHub and train models to become expert at using a specific tool set, increasingly important as agents take actions in the world through APIs and code execution.
- **Deployment flexibility:** Trained models can be served on Osmosis single-tenant compute or exported for self-hosting. Full on-prem/VPC deployment is supported for enterprises with data sensitivity requirements.
- **Model self-improvement:** The platform supports continuous improvement based on automatic triggers such as time interval or evaluation score, enabling models to update on new data in as little as every hour.
- **Data and weight ownership:** Osmosis explicitly commits that customers own their fine-tuned models -- serve with Osmosis or export to self-host.

The CLI-first interface is a deliberate positioning choice: this is a developer tool, not a no-code platform.

## 5. Key Wedge and Differentiation

The core wedge is making RL post-training accessible and practical for teams without ML research expertise.

Applying RL to language models is genuinely hard. The reward hacking problem (models learning to game the reward signal), training instability, and the difficulty of specifying a reward function for open-ended tasks have made RL impractical for most engineering teams. Osmosis value proposition is that it handles the hard parts -- compute orchestration, reward modeling tooling, observability -- so that a product engineering team can improve their agent without needing a research team.

Additional differentiators:
- **Forward-deployed model:** Osmosis works directly with customers through each step from dataset curation to finished model. This is a high-touch GTM that builds deep understanding of use cases and generates the feedback needed to improve the platform.
- **Real-time learning thesis:** The company vision is agents that learn from experience in something close to real time, updating on new data as frequently as every hour. This is qualitatively different from periodic fine-tuning.
- **Data and model ownership:** In an era where enterprises are increasingly concerned about data sovereignty, the commitment to full model ownership and VPC/on-prem deployment is a meaningful differentiator.

---

## 6. Customer Profile

**Primary:** Fast-growing AI companies -- typically Series A to C -- that have deployed LLM-based agents in production and are hitting the reliability ceiling. These companies have engineering teams that can work with a CLI tool, specific domain tasks where performance matters, and budget to invest in model improvement infrastructure.

**Specific personas:** ML engineers and AI product leads at companies building agents for code review, financial analysis, customer support automation, research workflows, or data extraction. The buyer is technical -- likely the head of AI or VP Engineering -- and the champion is a developer frustrated by the limitations of prompt engineering.

**Secondary:** Larger enterprises deploying AI agents in regulated or high-stakes environments where reliability, auditability, and data sovereignty are requirements. These customers value the VPC deployment option and the full model ownership commitment.

## 7. Business Model and Pricing

Osmosis does not publish pricing publicly. Given the product profile -- compute-heavy, high-touch, enterprise-oriented -- the likely model is a platform subscription fee plus usage-based compute billing for training runs. This is the standard model for ML infrastructure companies like Modal, Replicate, or Together AI. For larger customers with VPC deployment requirements, likely an annual contract with committed usage minimums. The forward-deployed model suggests meaningful services revenue alongside platform ARR, particularly in early customer engagements. Margins are likely initially compressed by compute costs and high-touch onboarding. The path to better margins involves increasing automation of the reward modeling and dataset curation steps currently done with human involvement.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Predibase:** Fine-tuning and serving platform for LLMs. More focused on traditional supervised fine-tuning than RL specifically.
- **Modal, Replicate, Together AI:** Compute and inference infrastructure that can be used for fine-tuning, but without the RL-specific tooling or forward-deployed model.
- **Scale AI (RLHF Data):** Scale provides data annotation and RLHF pipeline services but is a data company, not a training infrastructure company.
- **Internal ML teams at foundation model labs:** OpenAI, Anthropic, Google have the most sophisticated RL post-training capabilities but do not expose them to external customers.

Osmosis differentiation is specifically the combination of RL focus (not just supervised fine-tuning), the forward-deployed customer success model, and the data ownership commitment.

---

## 9. Expansion Path

**Stage 1 (current):** Work with fast-growing AI companies on specific domain-specific agent improvement tasks. Build the playbook for reward modeling, dataset curation, and training run management across multiple use cases.

**Stage 2:** Productize the patterns learned across many customer engagements -- turn the forward-deployed work into reusable platform features that reduce the human involvement needed per customer. Move toward more self-serve for technical teams.

**Stage 3:** Expand into continuous learning infrastructure -- the real-time model update capability. As agents are deployed in production at scale, the ability to update models on new production data every hour or day becomes a critical infrastructure requirement.

**Platform expansion:** The reward modeling toolkit, training run observability, and compute orchestration are all potentially standalone products.

**Vertical depth:** Build deep RL training data and reward model expertise in specific high-value verticals -- financial services, healthcare, legal -- where domain-specific agent reliability is worth a significant premium.

## 10. What Is Missing from Public Data

- **Revenue and customer names:** No disclosed ARR or named customers. Critical question is whether the forward-deployed model is generating meaningful revenue or primarily pilots.
- **Reward modeling methodology:** The hardest problem in applied RL is specifying the reward function. How Osmosis approaches this across diverse use cases is not disclosed.
- **Training run efficiency:** How many GPU-hours does a typical Osmosis training run require, and what is the performance improvement on a benchmark task?
- **Team composition:** At 6 people, what is the split between ML research, engineering, and sales? The forward-deployed model requires significant human time per customer.
- **Compute cost structure:** Whether Osmosis has favorable GPU access through YC networks, direct cloud agreements, or owned hardware significantly affects unit economics.
- **Founder ML research depth:** Kasey is a repeat founder with VC background; Andy was a systems and infrastructure engineer at TikTok. Neither bio emphasizes deep RL research expertise specifically.

---

## 11. Founder Interview Questions

1. Can you walk through a specific customer example -- the task, the baseline agent performance before Osmosis, the reward function you defined together, and the performance improvement after training?

2. Reward modeling is widely considered the hardest part of applied RL. How do you approach defining a reward function for a novel domain-specific task, and how much of that process is manual versus automated?

3. Your forward-deployed model means you work directly with each customer. At what point does that become the bottleneck to growth, and what is the plan to productize the manual work?

4. Who on the team has deep RL research experience -- specifically experience with reward modeling, training stability, and the reward hacking problems that make RL for language models hard in practice?

5. What is a representative training run in terms of compute cost, data size, and wall-clock time to a trained model? How does that compare to the performance improvement a customer actually sees?

6. The data and model ownership commitment is a strong differentiator for enterprise. How many customers have requested VPC or on-prem deployment, and what does that implementation involve?

7. You describe real-time learning with model updates as frequently as every hour. Has any customer actually deployed this in production, and what are the safety and stability implications of continuous model updates?

8. The CLI-first interface is a deliberate choice. What is the target developer profile -- are these customers sophisticated enough to define reward functions and interpret training curves, or do they rely on Osmosis team members for that?

9. Scale AI, Predibase, and others are adjacent. Have you had conversations with any of them about partnership, integration, or acquisition interest?

10. If a foundation model lab -- OpenAI, Anthropic, or Google -- decides to offer RL fine-tuning as a native API capability, how does that change your competitive position, and what is the moat that survives that scenario?
