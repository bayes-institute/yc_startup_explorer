# HUD — VC Investment Memo

**Company:** HUD
**Batch:** W25
**Stage:** Seed / Series A candidate
**Location:** San Francisco, CA
**Team Size:** 15
**Industries:** Artificial Intelligence, Reinforcement Learning
**Website:** hud.ai

---

## 1. Industry Reality and Underlying Pain

The frontier of AI capability is no longer determined primarily by pretraining—it is determined by post-training. The models that win benchmarks, earn enterprise contracts, and gain user trust are differentiated by the quality and sophistication of their reinforcement learning from human and environmental feedback: RLHF, RLAIF, and RL from environment execution. OpenAI's o3, Anthropic's Claude 3.5 and 3.7, Google's Gemini Ultra, and the next generation of specialist models all invest enormous resources in post-training pipelines.

The bottleneck is no longer compute or data at the pretraining scale—it is the quality and diversity of post-training data: RL environments, reward models, evaluation suites, and preference datasets. An RL environment for a coding agent must faithfully simulate real software development tasks with verifiable rewards (does the code compile? do tests pass? does the PR merge?). An RL environment for a medical diagnosis agent must present realistic clinical scenarios with gold-standard outcomes. An RL environment for a legal reasoning agent must encode actual legal precedent with verifiable correctness criteria. Building these environments requires deep domain expertise, software engineering skill, and AI research capacity that AI labs cannot efficiently build in-house across every domain they need to cover.

The result is an acute, high-value supply gap: AI labs need post-training data—especially diverse, high-quality RL environments—faster than they can build it. The companies that crack this problem and build reliable supply chains for post-training data stand to capture a significant share of the hundreds of billions that will be invested in AI training infrastructure over the next decade.

---

## 2. Why This Problem Deserves a Company Now

**Post-training is the new frontier capex:** In 2023 and 2024, the primary AI infrastructure investment was pretraining compute. By 2025, the return on additional pretraining compute is diminishing—the models are already very capable. The marginal dollar of AI lab investment is moving toward post-training: alignment, reasoning, tool use, and domain specialization. This represents a massive, growing budget line that needs external supply.

**RL environments are hard and domain-specific:** Unlike pretraining data (largely scraped web text), RL environments require deliberate engineering. You cannot scrape GitHub for a good coding agent RL environment—you need to build a system that presents coding tasks, executes agent solutions, verifies correctness, provides reward signals, and supports the full training loop. Each domain (coding, math, science, medicine, law, finance) requires domain-specific environment design that a generalist AI lab team cannot efficiently maintain across all domains simultaneously.

**The market is forming now:** W25 batch (early 2025) places HUD at the exact moment when the post-training data economy is transitioning from something labs do entirely in-house to a supply chain they need to externalize. Being first with infrastructure and a network of environment builders creates first-mover advantages that compound as the market grows.

**Data entrepreneurs as a new economic category:** HUD's framing—"enable a generation of data entrepreneurs"—is the marketplace thesis. The previous generation of developers built apps; the next builds data infrastructure. This is a compelling narrative for recruiting environment builders to the platform.

**50+ businesses already using the platform:** At the early stage, "50+ businesses using the platform" is a material signal of early product-market fit, particularly in a category where the customer is often a sophisticated AI company with high technical standards.

---

## 3. What Customers Did Before

**AI labs built post-training data entirely in-house:** The default for top-tier labs (OpenAI, Anthropic, DeepMind, Meta AI) is to staff internal red teams, data operations teams, and research engineers to build their own post-training datasets. This is expensive, slow, and non-scalable. A coding-focused post-training team at an AI lab might include 10–20 engineers, generate 10,000–100,000 training examples per quarter, and costs $5–10M per year in personnel alone—for a single domain.

**Contracted with annotation vendors:** Companies like Scale AI, Surge AI, Labelbox, and Appen supply human-annotated data for RLHF preference learning. These vendors are good at collecting human preferences ("which of these two responses is better?") but not designed for building interactive RL environments with programmatic reward signals.

**Used academic benchmarks (now saturated):** HumanEval, MMLU, BIG-Bench, ARC, and other academic benchmarks were the standard evaluation framework for model quality. By 2025, these are largely saturated—frontier models score at or near ceiling on most major benchmarks. Labs need novel, harder evaluation environments that are not yet gamed into training data contamination.

**Open-source environments (OpenAI Gym, Gymnasium):** Classic RL environments (CartPole, Atari games, MuJoCo) were adequate for academic RL research but are completely inadequate for training frontier AI models on real-world tasks. The gap between a classic control environment and a real coding or medical RL environment is enormous.

The opportunity: HUD is building the infrastructure layer that allows domain experts to build, sell, and iterate on RL environments for frontier AI training—democratizing a capability that was previously locked inside AI labs.

---

## 4. Product Mechanics

Based on the company description and website content, HUD operates as a platform with three distinct use cases:

**Build:** Companies and individuals use HUD's tooling to construct RL environments. This likely includes environment templating, reward function specification, test case management, and integration with standard RL training frameworks. The CLI-based get-started flow suggests developer-friendly environment scaffolding.

**Sell:** Environment builders can sell or license their environments to AI labs and other companies. HUD operates as the marketplace and distribution layer connecting environment builders with buyers. This two-sided model creates network effects: more builders attract more buyers, which validates builder investment in quality environments.

**Train:** Companies can use HUD-hosted environments to run training pipelines directly on the platform. This is the highest-value service—handling the compute, environment execution, and training loop management in a managed service reduces the operational overhead for companies doing post-training.

**Evaluate:** AI labs and enterprises can evaluate model quality against HUD-hosted environments. This is a natural expansion—environments used for training can also be used for ongoing evaluation, creating a benchmark-as-a-service product.

**Developer entry point:** The get-started page references CLI tools and environment templates as the quickstart path, suggesting a developer-first, bottom-up adoption model similar to how Hugging Face or Weights and Biases achieved adoption.

---

## 5. Key Wedge and Differentiation

**Marketplace network effects:** The two-sided marketplace—environment builders and AI labs/enterprises—creates compounding value as both sides grow. More quality environments attract more AI lab demand; more AI lab demand attracts more environment builders. This is a defensible moat that pure services competitors cannot replicate.

**Enabling a new economic category:** HUD's "data entrepreneurs" framing creates a new incentive structure for environment builders. A domain expert who builds a high-quality RL environment for medical diagnosis can now monetize that expertise at scale—selling to multiple AI labs repeatedly. This is a new income stream for experts who previously had no mechanism to participate in AI infrastructure economics.

**Infrastructure positioning:** Unlike annotation vendors (which are essentially labor businesses), HUD is building software infrastructure. Software-driven marketplaces have structurally better unit economics: the platform does not directly bear the cost of environment quality—builders do. HUD's margin comes from the platform take rate and managed training services.

**Timing and first-mover:** No equivalent marketplace for RL environments exists at scale. Whoever establishes the standard tooling and API format for environment submission, quality certification, and reward function specification will set the norms for the industry.

**Multi-sided data accumulation:** HUD can observe which environments are most valued by labs (usage data), which reward functions produce the best training outcomes (training data), and which domains have the greatest unmet demand (market intelligence). This proprietary dataset becomes a moat as the platform scales.

---

## 6. Customer Profile

**Demand side (AI labs and enterprises):**
- Primary: Frontier AI labs (Anthropic, OpenAI, Google DeepMind, Meta AI, Mistral, xAI) seeking post-training environments for specific capabilities they are developing. High-contract-value buyers with sophisticated technical requirements and significant budget authority.
- Secondary: Enterprise companies building specialized AI models for vertical applications—financial services firms training trading and analysis agents, healthcare companies training clinical AI, legal tech companies training contract analysis models.
- Tertiary: AI startups post-Series B that have the resources and need to do custom post-training but lack the infrastructure to build environments in-house.

**Supply side (environment builders):**
- ML engineers and data scientists with domain expertise at AI companies and research institutions
- Academic researchers specializing in specific domains (medicine, law, mathematics, science)
- Domain experts (physicians, lawyers, engineers) who understand what "good" looks like in their field
- Software engineers who can build robust execution environments for coding agent training

**The supply side activation is the critical growth challenge:** HUD needs a compelling economic proposition for environment builders sufficient to justify investing in building high-quality, sellable environments.

---

## 7. Business Model and Pricing

**Marketplace take rate:** When environment builders sell or license their environments to AI labs through the HUD platform, HUD takes a percentage of the transaction. Take rates in B2B marketplaces typically range 10–30%.

**SaaS subscription for tooling:** Environment building and evaluation tooling could be offered on a subscription basis ($500–$5,000/month per organization) giving builders access to HUD's environment framework, quality testing, and submission pipeline.

**Managed training services:** Running post-training jobs on HUD-hosted environments—where HUD manages compute provisioning, environment execution, and training loop orchestration—is likely a significant revenue opportunity. This is a higher-margin, higher-complexity service that commands premium pricing.

**Evaluation-as-a-service:** Ongoing model evaluation against HUD-hosted benchmark environments as a subscription product. AI labs that use HUD environments for training likely want continuous evaluation against those same environments as models are updated.

**Take rate sustainability:** The critical question is whether HUD's take rate is defensible once both sides of the marketplace are established. Successful B2B marketplaces (Stripe, Twilio, Snowflake) maintain strong take rates through value-added services, switching costs, and quality certification that buyers trust.

---

## 8. Competitive Landscape

**Scale AI:** The dominant player in AI data services, with billions in revenue from RLHF annotation, preference collection, and data labeling. Scale is moving up the value chain toward more automated data generation and could build or acquire RL environment capabilities. Scale has the client relationships with top AI labs that HUD needs to establish. The key differentiation is that HUD is a marketplace and infrastructure platform, not a labor-intensive annotation shop.

**Surge AI / Labelbox / Appen:** Traditional data annotation vendors with some movement toward AI training data. Less likely to build sophisticated RL environment infrastructure quickly.

**Academic benchmark organizations:** ARC Prize, Epoch AI, Papers with Code. These entities create evaluation benchmarks but are non-commercial or narrowly focused. Potential partners for HUD rather than competitors.

**OpenAI Gym / Farama Gymnasium:** The open-source RL environment standard. These provide the underlying framework that many RL environments are built on. HUD likely builds on top of or integrates with these standards.

**Internal AI lab teams:** The most significant competitive pressure is from AI labs doing more in-house. If OpenAI decides to build a comprehensive internal environment team and stops buying externally, that reduces HUD's TAM. The counter-argument is that no lab can efficiently cover every domain internally.

**Potential new entrants:** Hugging Face (strong ML tooling brand, existing model and dataset marketplace) and Weights and Biases (ML experiment tracking) are both well-positioned to expand into RL environment management. These would be serious competitors given existing developer relationships.

---

## 9. Expansion Path

**Domain verticalization:** Start with coding (the most tractable RL environment given verifiable test execution) and expand to mathematics (verifiable proofs), science (simulation environments), medicine (clinical reasoning with EHR data), law (legal reasoning with case outcomes), and finance (market simulation with historical data).

**Physical-world environments (robotics):** The HUD description mentions "data entrepreneurs building infrastructure around data, both digital and physical." Physical RL environments—for robotics, autonomous vehicles, and physical simulation—are orders of magnitude more complex and expensive to build but represent an enormous opportunity.

**Training compute integration:** From environment marketplace to end-to-end post-training service. HUD could integrate managed compute (GPU clusters) to offer "bring your environment, we run your training" as a fully managed service. This moves HUD from an infrastructure-and-marketplace play to a training-as-a-service play.

**Continuous evaluation standard:** Become the standard benchmark infrastructure for ongoing model evaluation across the AI industry. If HUD's environments become the de facto standard for measuring coding, math, or medical capability, that creates a regulatory-moat-like dynamic.

**Developer ecosystem and certification:** A certification program for HUD-verified environments—where quality, correctness, and completeness are audited—creates a trusted quality signal that commands premium pricing from AI labs and creates switching costs for certified builders.

---

## 10. What Is Missing from Public Data

- **Specific AI lab customers:** Does Anthropic, OpenAI, Google, or any frontier lab actually purchase environments from HUD? The "50+ businesses" figure needs context—are these frontier labs with large contracts or startups with nominal spend?
- **Revenue and ARR:** W25 batch is approximately 18 months old. No public revenue disclosed. ARR figure, growth rate, and largest contract size would be critical data points.
- **Quality certification mechanism:** How does HUD ensure environment quality? What prevents environment builders from submitting low-quality, gameable environments that erode lab trust in the marketplace?
- **Take rate and gross margin:** The marketplace take rate and managed service pricing are unknown. Gross margin (after cloud compute costs for running training jobs) would indicate business model quality.
- **Builder economics:** How much do environment builders actually earn from selling on HUD? If the financial incentive for builders is not compelling, the supply side will not grow fast enough to serve demand.
- **Technical architecture:** What framework do builders use to create HUD-compatible environments? Is it a custom SDK, a fork of Gymnasium, or something proprietary?
- **Funding amount:** 15 people at W25 implies significant capital raised beyond the YC standard deal. Total funding and valuation unknown.
- **Whether the "50+ businesses" are paying:** The headline customer count is noted without clarifying paid versus free or pilot customers—the distinction is significant for ARR calculation.

---

## 11. Founder Interview Questions

1. Which frontier AI labs (Anthropic, OpenAI, Google DeepMind, Meta AI, xAI) are currently paying customers of HUD, and what is your largest single customer contract size—and if no frontier lab is yet paying, what is the path to that relationship?

2. Walk me through the economics of your marketplace—what is your take rate on environment sales, what does the average environment builder earn from selling on HUD, and how many builders have generated more than $10,000 from the platform?

3. What is your current ARR, and what has the revenue trajectory looked like since the W25 batch—are you doubling quarterly, annually, or slower, and what are the primary growth constraints?

4. How do you ensure environment quality on the marketplace—is there a technical certification process, human review, community reputation system, or something else—and what has happened when low-quality environments have been submitted?

5. The "50+ businesses using HUD" metric is compelling—can you describe the distribution of those customers: how many are frontier AI labs versus startups, what percentage are paying, and what does monthly active usage look like across that base?

6. What is the standard technical interface for HUD-compatible environments—is it based on Gymnasium's API, a custom HUD SDK, or something else—and how much work does a skilled ML engineer need to do to build and submit a new environment?

7. You describe your mission as enabling data entrepreneurs who will build infrastructure around data, both digital and physical—how far are you from serving the physical and robotics domain, and what technical or business-model changes would that expansion require?

8. What does the competitive dynamic look like with Scale AI specifically—are they building RL environment capabilities, and have any of your target AI lab customers told you they are evaluating Scale AI as an alternative?

9. How do you think about the risk that AI labs—particularly OpenAI and Anthropic, which have significant resources—decide to vertically integrate and build their own environment creation infrastructure rather than buying from HUD?

10. What is the 18-month product roadmap—what specific capabilities do you need to build to go from current scale (50+ customers) to 500+ customers, and what is the capital required to execute that roadmap?
