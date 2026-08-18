# Investment Memo: Maingen (YC S26)

**Tagline:** RL environments for industrial operations
**Batch:** Summer 2026
**Stage:** Pre-seed / YC
**Team Size:** 2
**Location:** San Francisco, CA
**Website:** maingen.ai

---

## 1. Industry Reality and Underlying Pain

Industrial operations -- solar farms, power plants, manufacturing facilities, logistics networks -- collectively represent a $5 trillion slice of the US economy. These physical assets are managed by human operators sitting at operations desks: analysts who monitor telemetry streams, cross-check revenue meters, dispatch field technicians, adjudicate contract penalties, manage spare-parts inventory, and write shift-handoff reports. The cognitive demands are severe: operators must track multi-day, multi-system situations while making irreversible economic decisions under incomplete information and time pressure.

The supply of skilled operations desk analysts is limited and expensive. Industrial operators chronically understaff these desks, miss fault signals, overpay for unnecessary truck rolls, and leave revenue on the table through suboptimal contract management. Automation has been sought for decades, but traditional rule-based SCADA and ERP systems cannot replicate the judgment required to navigate ambiguous, multi-factor situations.

Frontier AI models are increasingly capable of reasoning over text, but they have never been trained on domain-specific operations data. The reason is structural: industrial O&M data is fragmented across proprietary systems (SCADA, CMMS, ERP), contractually sensitive, and formatted for machines rather than language models. Even more fundamentally, there exist no high-quality evaluation environments that can tell a model -- or its developer -- whether the model can actually run a solar operations desk.

---

## 2. Why This Problem Deserves a Company Now

The major frontier AI labs (Anthropic, OpenAI, Google DeepMind, xAI, Meta) are in an arms race for capability on hard, domain-specific tasks. Internet-scale text has largely been exhausted as a training data source. The next capability frontier is physical-world, decision-heavy domains: operations, logistics, manufacturing, energy. Labs will pay meaningfully for two things they cannot easily build themselves: (1) high-quality domain data from real industrial workflows and (2) rigorous evaluation environments that can grade whether a model actually performs well on real operations tasks.

Simultaneously, industrial operators are beginning to believe that AI agents could run portions of their operations desk. Solar asset managers, grid operators, and plant managers are actively piloting AI tools. But the gap between AI that sounds convincing in demos and AI that can reliably manage a fleet for a week without losing money is enormous. The industry needs a way to measure that gap -- which is exactly what SolarBench provides.

The timing reflects two converging dynamics: frontier labs need domain training data and rigorous evals, and industrial operators need a credible way to assess AI tools. Maingen can sit at the intersection of both.

---

## 3. What Customers Did Before

Frontier labs attempting to build industrial capability faced four bad options before Maingen:

- **Synthetic data generation:** Hallucinated or templated scenarios that do not capture the real economic structure of operations decisions (newsvendor tradeoffs, real options on truck dispatches, contract penalty calculus).
- **Direct enterprise data licensing:** Messy, inconsistent, legally complex. Industrial companies are reluctant to share raw SCADA/CMMS data. Data arrives in proprietary formats with no standardized schema or evaluation framework.
- **Domain expert contractors:** Expensive and slow. Individual subject-matter experts cannot produce the volume of structured, machine-readable training examples needed at frontier lab scale.
- **Existing academic benchmarks:** No relevant benchmarks exist for operations desk tasks. STEM benchmarks (MATH, GPQA) test reasoning in a vacuum; there is nothing that grades a model on a week of economically-graded, multi-day, multi-system industrial work.

---

## 4. Product Mechanics

Maingen has built two interconnected products:

**SolarBench** is a POMDP-based simulation of a real solar O&M desk. An AI agent (or human) plays a simulated week: monitoring telemetry, cross-checking revenue meters, dispatching technicians, managing parts orders, adjudicating contract penalties, and writing handoff reports. The environment is seeded deterministically (SHA-256), making every run fully reproducible and auditable. The agent is graded on three metrics: binary pass (all pass-tier criteria satisfied), pass@k (reliability across multiple runs), and value capture (agent P&L relative to a do-nothing baseline and a known-best oracle policy).

The benchmark has been adversarially audited in both directions -- checking for graders that are too harsh and for world-state information that inadvertently hands the agent the answer. The design specifically surfaces four failure modes that LLMs exhibit on operations tasks: (1) failure to hedge under Newsvendor-type uncertainty, (2) early action when real-options reasoning says to wait, (3) salience-driven prioritization rather than expected-loss prioritization, and (4) taboo aversion to contract efficient breach. Each of these maps to a known economic principle that human operators internalize but LLMs trained on internet text do not.

**Industrial Dataset Sourcing** is the direct revenue product: Maingen curates and sells enterprise-grade industrial operations data to frontier labs for model training. The booking flow (founders@maingen.ai) positions this as a concierge service. The SolarBench benchmark serves as the proof-of-competence and trust signal that makes frontier labs take the dataset offering seriously.

There is also an interactive, human-playable version of SolarBench (the game) which serves as a content marketing and credibility-building vehicle. Fable 5 scoring 96% on the single-day version is a notable data point that positions the benchmark in the frontier model conversation.

---

## 5. Key Wedge and Differentiation

The core insight is that existing benchmarks fundamentally fail to capture the structure of operations work because they test knowledge retrieval rather than economically-graded multi-day decision-making under incomplete information. Maingen's SolarBench is the first evaluation environment grounded in the actual economic structure of an operations desk -- measured in dollars, not accuracy scores.

This wedge is defensible because it requires deep domain knowledge (real-world solar O&M experience, knowledge of contracts, fault taxonomy, vendor dynamics) combined with ML/simulation engineering (POMDP design, deterministic seeding, adversarial auditing). Few teams can combine both. The founders bring exactly this combination: Phillip Yan from power trading and Scale AI, David Yang from Scale AI with ML/interpretability research cited at ICLR 2025 by Anthropic.

Strategically, the benchmark is a flywheel: it creates legitimacy with frontier labs, which generates data sales revenue, which funds more benchmark verticals, which attracts more frontier lab customers. Each new benchmark vertical (solar today, oil and gas tomorrow, manufacturing next) both expands the addressable market and deepens the moat by accumulating proprietary domain expertise.

---

## 6. Customer Profile

**Primary buyers (near-term revenue):** Frontier AI labs data and training teams. The relevant decision-makers are research leads and training data leads at Anthropic, OpenAI, Google DeepMind, xAI, and Meta AI Research. Budget comes from pre-training and post-training data budgets, which at major labs run into the tens to hundreds of millions of dollars annually.

**Secondary buyers (medium-term):** Industrial operators -- solar asset managers, independent power producers, utilities -- who want to evaluate AI tools against a credible benchmark before deploying them on real assets.

**Tertiary (long-term):** Enterprise software vendors selling AI-enhanced industrial software who need a benchmark to validate their product claims.

---

## 7. Business Model and Pricing

Maingen's current revenue model is **dataset sales** to frontier labs: bespoke, high-quality industrial operations data priced as enterprise data contracts. Pricing is undisclosed but comparable engagements in the training data market range from $50K to several million dollars per engagement depending on volume and curation depth.

The SolarBench environment itself could be monetized as a **benchmark-as-a-service**: frontier labs pay to evaluate model checkpoints against the benchmark, or license the environment for internal use in training.

A longer-term possibility is transitioning to **industrial operator SaaS**: sell trained AI models or AI-assisted operations platforms directly to solar asset managers. This would be higher-margin and recurring, but requires different distribution and longer sales cycles.

---

## 8. Competitive Landscape

- **Scale AI / Surge AI / Appen:** General-purpose data labeling and curation, no industrial domain expertise, no simulation environments.
- **Covariant / Physical Intelligence / Figure AI:** Physical robotics AI; focused on manipulation tasks, not operations desk software decisions.
- **Weights and Biases / Braintrust / LangSmith:** ML observability and evaluation infrastructure; evaluate model outputs but do not build domain-specific grounded environments.
- **AVEVA / OSIsoft / AspenTech:** Traditional industrial software; not AI training data or evaluation infrastructure companies.
- **Academic RL groups:** Build environments for games or synthetic domains; lack real-world industrial grounding and commercial incentives.

No company currently occupies the specific niche of building rigorous, economically-graded RL environments for industrial operations desk tasks with the explicit goal of selling training data and eval services to frontier labs.

---

## 9. Expansion Path

The natural expansion sequence is:

1. **Horizontal (new desk types):** Solar O&M, then oil and gas operations, then grid/transmission operations, then manufacturing floor, then port/logistics operations. Each requires domain expertise but leverages the same POMDP simulation framework and the same frontier lab distribution channel.

2. **Vertical (deepen solar):** Extend SolarBench to month/quarter-length environments, multi-site fleet management, or interconnected market-level scenarios such as energy trading desk simulations.

3. **Evaluation services:** Become the standard benchmark for industrial AI -- used in academic papers, vendor procurement, and regulatory compliance -- analogous to how HELM or BIG-bench became defaults for NLP evaluation.

4. **Trained model deployment:** Once models trained on Maingen data demonstrate measurably better industrial performance, sell fine-tuned model APIs directly to industrial operators, creating a recurring revenue stream beyond one-time data sales.

---

## 10. What Is Missing from Public Data

- No disclosed revenue figures, customer names, or data deal sizes. It is unknown whether any frontier labs have purchased datasets or only engaged in exploratory conversations.
- The go-to-market motion to frontier labs is unclear. These are notoriously hard sales with long procurement cycles, internal NIH tendencies, and significant competition from internal data teams.
- SolarBench adoption rate among AI researchers is unknown -- it could achieve viral academic adoption or sit unused.
- The economics of the dataset sourcing business are opaque: what does it cost Maingen to acquire and curate industrial data, and what is the margin per deal?
- There is ambiguity between the two stated missions: the index page describes Maingen as AI-native software for solar O&M (monitoring, maintenance prioritization, and compliance), which is a very different product from selling training data to frontier labs. It is unclear which is the primary business.
- The roadmap to additional industry verticals beyond solar is not detailed; each requires substantial domain expertise acquisition.

---

## 11. Founder Interview Questions

1. You describe two distinct products: selling training data and RL environments to frontier labs, and building AI-native software for solar O&M operators. Which is the actual business, and what is your prioritization logic between the two?

2. Have you closed any paid data contracts with frontier labs? What has the sales cycle looked like, who are the relevant decision-makers, and what objections have you encountered?

3. SolarBench is impressively rigorous, but benchmark adoption in AI is driven by academic citation and community consensus. What is your strategy for getting frontier labs to adopt SolarBench as a standard eval rather than using their own internal evaluations?

4. How do you acquire the underlying industrial operations data? Do solar operators share raw SCADA, CMMS, and contract data with you, and if so, under what terms? What does the data acquisition pipeline look like end-to-end?

5. The SolarBench methodology describes watching real operators to design tasks. How many operators did you study, across how many sites, over what period? How do you ensure the benchmark represents the full distribution of real operations situations?

6. Each new industry vertical presumably requires significant domain expertise acquisition. How do you plan to build that expertise, and what is the realistic timeline and cost for the next vertical beyond solar?

7. Phillip's background is in power trading and exchange infrastructure; David's is in ML research. Which of you has the deepest solar O&M domain expertise, and how did you acquire it?

8. Frontier AI labs have large internal data teams capable of hiring domain experts directly. What is your competitive response to a lab deciding to build this capability in-house rather than purchasing from you?

9. The efficient breach, real options, and newsvendor failures you identified in LLMs are intellectually rigorous findings. Have you published or shared these formally? What has been the research community's reception?

10. What does a successful outcome look like for Maingen in 24 months -- in terms of specific customers, revenue milestones, and benchmark verticals -- and what is the single biggest risk to achieving that outcome?
