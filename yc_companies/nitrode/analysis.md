# Investment Memo: Nitrode

**Batch:** W25 | **Founded:** 2024 | **Location:** San Francisco, CA | **Team:** 6 | **Status:** Active
**Website:** https://www.nitrode.com/
**Founders:** Ben Kim (Co-Founder), Sejoon Chang (Co-Founder), Brian La (Co-Founder)

---

## 1. Industry Reality and Underlying Pain

Game development is among the most technically complex software disciplines in existence. A modern game engine implementation involves real-time physics simulation, authoritative multiplayer networking, procedural generation, dynamic asset streaming, platform-specific rendering pipelines, and behavioral AI systems, all executing simultaneously under strict latency constraints. AI coding tools that perform competently on web applications and standard software fail badly on game engine code. They generate Unreal Engine C++ that does not compile, produce game loop logic with race conditions, hallucinate APIs that do not exist, and miss the multi-system coordination requirements that make game engine tasks categorically different from typical software engineering.

The root cause is a measurement and data gap. Existing coding benchmarks including HumanEval, SWE-bench, and LiveCodeBench test generic Python and JavaScript tasks. They have no coverage of the multi-system coordination problems, lifecycle management bugs, and ordering-dependent failures inherent to game engine development. AI labs training general-purpose frontier models have no reliable, rigorous way to measure whether their models are improving at game development specifically. Without measurement, targeted improvement is impossible.

## 2. Why This Problem Deserves a Company Now

AI labs are investing heavily in post-training specialization, domain-specific RLHF, and targeted dataset curation. The demand for high-quality, domain-specific training data and evaluation benchmarks is at a historic peak. Simultaneously, the game development industry is under severe cost pressure. The 2023 and 2024 period saw the worst layoff cycle in gaming history, with studios facing existential pressure to improve development efficiency. AI tools that meaningfully reduce game development time represent hundreds of millions of dollars in potential value creation for studios.

The infrastructure for training specialized AI systems, including synthetic data pipelines, RL environments, preference datasets, and programmatic evaluation, now exists and is mature enough to apply to specific domains. The game development application of this infrastructure is not yet built by any major player. Nitrode is building it at precisely the moment when AI labs have budget and motivation to purchase domain-specific data and evaluation products, and when game studios have acute urgency to improve AI-assisted development.

## 3. What Customers Did Before

AI labs building general-purpose frontier models applied generic coding benchmarks and relied on internal data contractors for domain-specific training data, which was expensive, inconsistent, difficult to scale, and lacking the expert game developer knowledge required for quality. No published benchmark existed that could tell a lab whether its new model was meaningfully better at game development than the previous version. Game studios evaluating AI coding tools ran informal internal tests with no standardized methodology, making apples-to-apples comparison impossible and improvement tracking over time infeasible.

Developers building game-development-specific AI tools had no reference evaluation to validate against, so they self-reported qualitative improvements with no ability to substantiate claims. The absence of a rigorous benchmark has kept the entire AI for game development category in a pre-standardization phase where buyers cannot make evidence-based purchasing decisions.

## 4. Product Mechanics

Nitrode operates three distinct product lines targeting two customer segments.

**For AI Labs, Training Data:** Contractor-sourced Unreal Engine 5 expert training data consisting of coding trajectories capturing how experienced game developers actually approach and solve complex engine problems, structured for model training and preference datasets.

**For AI Labs, RL Environments:** Custom reinforcement learning environments built from real game development workflows where models can learn through reinforcement learning when to invoke tools, how to use game engine APIs correctly, and how to interpret and act on tool outputs.

**For Enterprises:** Benchmarked AI tooling built for real production pipelines, where Nitrode evaluates existing AI coding tools against their benchmark suite and delivers recommendations configured for each studio's specific workflows and engine versions.

**Research Output - GameEngineBench:** A public benchmark built on real, buildable Unreal Engine projects. Each task starts from a real Unreal project, requires the agent to edit a constrained set of native C++ files against a behavioral specification, and evaluates results through programmatic tests run against the actual Unreal build and runtime. An LLM-as-judge layer checks for requested behavior rather than matching to a reference diff, evaluating functional correctness rather than surface similarity. Example tasks include implementing a Zombie System requiring AI control, round-state updates, server-authoritative damage, and replicated client feedback; a Map Orchestrator requiring procedural generation, actor pooling, and readiness signaling; and a Save/Load Lifecycle system.

## 5. Key Wedge and Differentiation

The benchmark is the strategic wedge. Once GameEngineBench becomes the accepted evaluation standard for how capable an AI is at game development, Nitrode becomes the reference point every AI lab must optimize against. This creates a data flywheel: labs that want to improve their benchmark scores must understand where their models fail; Nitrode's failure-mode analysis points directly to the data gaps; Nitrode sells the training data to close those gaps. Improving benchmark scores requires more Nitrode data, and more Nitrode data improves benchmark scores.

The three founders bring unusual complementarity for this specific domain. Ben Kim brings VC and legal experience from Wilson Sonsini, valuable for enterprise sales and lab partnerships. Sejoon Chang brings CS and Product Design credentials from Stanford, likely owning product and research direction. Brian La brings direct data science experience at Nexon, a major global game studio, providing industry credibility and early customer relationships in the gaming sector that neither academic researchers nor generalist AI data vendors can replicate.

## 6. Customer Profile

Two distinct customer segments with fundamentally different buying dynamics.

**AI Labs:** OpenAI, Anthropic, Google DeepMind, xAI, Mistral, Meta AI, and others training frontier models. These are data and training infrastructure buyers with significant procurement budgets for specialized domain data, with contracts typically in the $100K to $1M+ range per dataset delivery. Procurement cycles are longer but deal sizes are large. The benchmark credibility is the primary marketing asset for this segment: labs pay attention to published benchmarks and want to score well on established evaluations.

**Game Studios and Game AI Tooling Companies:** Studios of all sizes seeking to adopt AI coding assistance for their development pipelines. These buyers have smaller individual contract sizes but larger volume and more frequent re-engagement. The enterprise tooling product serves this segment by evaluating tools, recommending configurations, and potentially providing customized AI tooling built on top of the evaluation infrastructure.

## 7. Business Model and Pricing

Dual revenue stream with different contract characteristics.

**Lab Data Contracts:** Structured as one-time or milestone-based dataset deliveries or ongoing data supply agreements. Payment likely upfront or on delivery milestones. These contracts are lumpy but large, and a single contract with a major AI lab could represent a significant portion of annual revenue. The supply chain is contractor-based: expert game developers recruited and managed by Nitrode to produce high-quality training trajectories.

**Enterprise Services:** Benchmark evaluation and AI tooling recommendations for game studios, likely structured as consulting-style engagements or subscription access to evaluation infrastructure. Smaller individual contracts but potentially recurring as studios re-evaluate tools as new models release.

The research output including published benchmarks and papers is not directly monetized but serves as the primary marketing mechanism driving inbound interest from both segments.

## 8. Competitive Landscape

Direct competitors in specialized AI training data include Scale AI (general purpose, not game-specific, and far larger), Surge AI (acquired by Scale), and Coactive AI (visual data focus). No competitor appears to be specifically focused on game development AI evaluation and training data, meaning Nitrode is building a new category rather than competing in an established one.

Indirect competitive risks: A major AI lab decides to invest in building game development data capability internally rather than purchasing from Nitrode. Epic Games or Unity publishes their own AI development benchmarks and datasets as a developer relations initiative, with the motivation of tooling adoption and access through existing developer relationships. A generalist AI data vendor like Scale decides game development is a high-value vertical and assigns significant resources to it.

The core moat is domain expertise depth. Generic data vendors cannot replicate the quality of expert game developer trajectories without recruiting game developers specifically, which is exactly what Nitrode is doing.

## 9. Expansion Path

Near-term: Establish GameEngineBench as a credible public research artifact through academic publication and AI lab adoption. Close first data contracts with AI labs to validate the commercial model and prove willingness to pay. Build the contractor network of expert game developers into a reliable, quality-controlled supply chain.

Medium-term: Expand from Unreal Engine 5 to Unity, Godot, and custom proprietary engines used by major studios. Expand beyond coding to 3D asset creation workflows, level design tasks, game design documentation, and audio integration, covering the full breadth of game development disciplines where AI tools are attempting to add value.

Long-term: The evaluation infrastructure and training data pipeline become the foundation for Nitrode's own specialized game development AI models. Rather than only providing infrastructure to others, Nitrode trains, evaluates, and deploys specialized game dev AI tools directly. The benchmark they created becomes the standard against which their own proprietary models demonstrate superiority.

## 10. What Is Missing from Public Data

Revenue is not disclosed. It is unclear whether any AI lab has signed a data contract, or whether all current revenue comes from the enterprise evaluation product. With only six people, the team is thin for simultaneously building research-grade benchmarks, managing a contractor supply chain for training data, building RL environments, and developing an enterprise tooling product. Resource allocation prioritization is an open question.

The business model for GameEngineBench access is unclear, whether it is fully open to build credibility or partially gated to create commercial leverage. The contractor network for generating expert UE5 training data, including who they are, how large, and how quality is controlled, is not described. Ben Kim's background is primarily in data, VC, and legal from Wilson Sonsini, which is atypical for the CEO of a deep-tech research company, and the technical leadership distribution across the three founders is not publicly clarified.

## 11. Founder Interview Questions

1. Have you signed any data contracts with AI labs yet, and if so, what is the typical deal size, structure, and what specifically did the lab want from the dataset?

2. How do you build and quality-control your contractor network of expert game developers, what is the screening process, task design methodology, and quality review protocol that ensures training data is actually high-quality?

3. The gaming industry experienced significant layoffs in 2023 and 2024, so does that create a pipeline of available expert contractors for your data supply chain, and does it change the urgency of enterprise studios evaluating AI tools?

4. What is your strategy for GameEngineBench becoming an adopted industry standard, which specific labs or organizations need to publish results against it, and how are you driving that adoption?

5. With six people, how are you allocating time and engineering resources across the benchmark research, the data supply chain, the RL environment development, and the enterprise tooling product, and what are you deprioritizing?

6. Brian La has direct experience as a data scientist at Nexon, so have those relationships translated into early conversations with game studios, and are any studios piloting the enterprise tooling product?

7. What is the competitive response scenario if Epic Games or Unity decides to publish their own AI development benchmarks and release proprietary training datasets as a developer relations initiative?

8. Can you describe what benchmarked AI tooling built for real production pipelines looks like in a specific studio deployment, is it an evaluation report, a custom fine-tuned model, a recommended configuration of existing tools, or something else?

9. How do you think about the risk that a major AI lab decides to build their own game development data team in-house rather than purchasing from Nitrode, given that proprietary training data is increasingly seen as a competitive asset?

10. What is your target ARR by the end of 2026, and what is the intended revenue mix between AI lab data contracts, enterprise studio services, and any other streams you are planning?