# Sureform — VC Investment Memo

**Batch:** P25 | **Status:** Active | **Team:** 2 | **HQ:** San Francisco, CA | **Founded:** 2025
**Tagline:** Real-world data for multimodal and embodied AI
**Group Partner:** Aaron Epstein

---

## 1. Industry Reality and Underlying Pain

The frontier of AI capability is shifting from text to physical world understanding. Foundation models that power chatbots and code assistants are largely trained on internet-scale text and image data — a supply that, while not exhausted, is increasingly well-mined by incumbents. The next generation of models — world models, multimodal reasoning systems, and embodied AI for robotics — require a fundamentally different kind of training data: diverse, high-quality, real-world human interaction data captured across physical environments.

This data problem is acute and growing. Robotics companies (Figure AI, 1X Technologies, Apptronik, Boston Dynamics), autonomous vehicle developers, and frontier AI labs building multimodal models all share the same bottleneck: they cannot train on what they cannot collect. Unlike text and images, real-world physical interaction data — video of hands performing skilled tasks, motion capture of expert movements, sensorimotor demonstrations across diverse environments — does not exist at internet scale.

The gap between what these companies need and what existing data providers can supply is substantial. Scale AI, Appen, and Labelbox are built for annotation and labeling of existing data, not for structured collection of physical expertise demonstrations. The next data frontier is not labeling what has already been captured — it is capturing what has never been digitized.

## 2. Why This Problem Deserves a Company Now

Several forces converged in 2024-2025 to make this a company-scale opportunity.

**Robotics funding explosion:** Figure AI raised $675M at $2.6B valuation. 1X raised $100M from OpenAI. Physical Intelligence (Pi) raised $400M. Apptronik raised $350M from Google. These companies are actively burning capital trying to acquire training data at scale. They are not waiting for a data supplier to exist — they are the demand signal that a supplier should respond to.

**World model ambitions at frontier labs:** OpenAI, DeepMind, Meta, and Anthropic have all published research on models that understand physical causality and can reason about the 3D world. These models require video data of humans interacting with objects across diverse environments — data that cannot be synthesized credibly at scale.

**Synthetic data limits:** Simulation (MuJoCo, Isaac Sim) produces physically plausible but distribution-mismatched data. Models trained purely on synthetic data exhibit sim-to-real transfer failures when deployed in physical environments. Real human demonstration data is the corrective.

**Nascent but real regulatory clarity:** GDPR and state privacy laws are well enough understood that a data collection company can design compliant data governance from the start — reducing the legal risk that would have existed five years ago.

Sureform is positioning at the beginning of this wave, before the demand becomes so obvious that every data supplier pivots to serve it.

## 3. What Customers Did Before

Frontier AI labs and robotics companies attempting to collect real-world training data have operated through several channels.

**Internal data collection operations:** Hiring teams of contractors to perform demonstrations, building custom capture rigs, and managing the logistics of multi-environment recording sessions. This is capital-intensive, slow to scale, and creates fixed overhead that does not flex with research priorities.

**Academic partnerships:** Tapping university robotics labs for human demonstration data. Limited volume, geographic concentration, and data rights complexity make this a supplement rather than a solution.

**Existing data labeling vendors (Scale AI, Appen):** These vendors can annotate data but are not set up to collect physical interaction data at scale across diverse environments. The collection infrastructure and contributor recruitment are entirely different from annotation pipelines.

**Internal synthetic data generation:** Simulation environments that generate training data without human participants. Useful for rapid iteration but insufficient for models that need to generalize to real-world physics and human variability.

The net effect is that every serious robotics and embodied AI company has an ad-hoc, internally managed data collection function that is not their core competency and drags on engineering focus.

## 4. Product Mechanics

Sureform operates as a two-sided marketplace for real-world human data.

**Supply Side (Data Contributors):** Recruit individuals with physical expertise across diverse domains — tradespeople, athletes, medical professionals, artisans, everyday consumers performing common tasks. Contributors participate in structured data collection sessions, capturing video, motion, and interaction data across environments. The "Join our network" CTA on the website is the contributor acquisition funnel.

**Demand Side (AI Labs and Robotics Companies):** Sell curated datasets or ongoing data collection contracts to organizations building multimodal and embodied AI systems. "Interested in data" is the buyer acquisition funnel. Likely both one-time dataset purchases and retainer-based ongoing collection agreements.

**Data Quality Layer:** The critical differentiator from generic crowdsourcing is curation — ensuring diversity of demographics, environments, physical conditions, and task complexity. High-quality multimodal data (particularly for robotics) requires structured collection protocols, not ad-hoc video uploads. Sureform value is in designing these protocols and maintaining collection quality.

The company positioning around "physical expertise" and "turning physical expertise into training data for world models and robotics" suggests a focus on skilled human demonstrations rather than general-purpose video collection — a deliberate narrowing that differentiates from generic video datasets.

## 5. Key Wedge and Differentiation

At this early stage, Sureform differentiation thesis rests on three claims.

**Specificity of data type:** Real-world physical interaction data is categorically different from image labeling or text annotation. The collection infrastructure, contributor recruitment, and quality protocols are specialized. Companies that try to acquire this data through existing annotation vendors will get poor-quality, poorly structured data that does not train the model they need.

**Contributor network as moat:** A network of vetted contributors performing diverse physical tasks across diverse environments is an asset that accumulates over time. Unlike annotation work, physical demonstration data collection requires contributors to demonstrate genuine skills — reducing the risk of low-quality submissions from generic crowdsourcing platforms.

**Timing advantage:** Being early means being the company that frontier labs and robotics companies turn to first. In data marketplace businesses, early customer relationships create lock-in because buyers do not want to switch data providers mid-training run, and data quality comparisons require significant investment to run.

With a 2-person team founded in 2025, the moat is more thesis than established fact. The question is whether they can execute fast enough to build structural advantages before incumbents like Scale AI fully pivot to this space.

## 6. Customer Profile

**Primary Buyer (Robotics Companies):** ML teams at well-funded robotics startups (Figure AI, 1X, Apptronik, Agility Robotics) and established players (Boston Dynamics) that need human demonstration data for imitation learning and reinforcement learning from human feedback. Budget authority sits with the Head of ML or VP of AI.

**Secondary Buyer (Frontier AI Labs):** Research teams at OpenAI, DeepMind, Meta FAIR, and Anthropic building world models and multimodal systems. These buyers have large budgets and very specific quality requirements.

**Tertiary Buyer (Autonomous Vehicles):** Companies like Waymo and international AV players needing diverse human driving behavior data and pedestrian interaction data.

The buyer profile is sophisticated, technically demanding, and well-funded. They will scrutinize data quality rigorously because training failures are expensive.

## 7. Business Model and Pricing

Data marketplace businesses typically operate with one or more of the following models.

**Dataset sales:** One-time purchase of a curated dataset (for example, 10,000 hours of skilled hand manipulation across 50 tasks in 3 environments). Prices can range from $50K to $5M+ depending on scope.

**Collection contracts:** Ongoing retainer agreements where Sureform continuously collects specified data types for a buyer. Predictable revenue, higher relationship intensity.

**Custom collection projects:** Client defines a specific collection protocol and environment set; Sureform runs the collection operation and delivers on a project basis.

Given the early stage, pricing strategy is not yet public. Gross margins in data marketplace businesses can be attractive (30-60%) if contributor cost is managed well and collection protocols are reusable across buyers.

## 8. Competitive Landscape

| Competitor | Type | Weakness vs. Sureform |
|---|---|---|
| Scale AI | Annotation-focused | Not designed for physical interaction data collection |
| Appen | Crowdsource annotation | Generic crowdsourcing; poor quality for embodied AI data |
| Surge AI | Annotation/RLHF | Text/image focused; not physical data |
| Hugging Face datasets | Open data hosting | Lacks collection capability and quality assurance |
| Robotics company internal teams | In-house collection | Expensive, inflexible, not core competency |

The most significant competitive concern is Scale AI scaling into this space. Scale has the customer relationships, the brand trust in ML teams, and the capital to build or acquire a physical data collection capability. If Scale decides this market is worth pursuing, Sureform 12-18 month head start matters enormously.

A second concern is vertical integration by robotics companies — if Figure AI or 1X decides that proprietary data is a competitive moat, they may build their own collection operations and refuse to buy from third parties.

## 9. Expansion Path

**Data type expansion:** Start with video of physical interactions, then expand to synchronized multi-modal capture (video plus IMU plus force sensors plus eye tracking), and eventually full robotic teleoperation data with demonstration labels.

**Environment diversity:** Expand from initial collection environments (labs, homes, controlled settings) to industrial, outdoor, clinical, and international environments.

**Domain depth:** Build deep expertise in specific verticals — healthcare (surgical training data, rehabilitation), manufacturing (assembly and quality inspection), hospitality (service worker tasks), construction — where physical expertise data has both AI training value and potential regulatory or training use.

**Synthetic-real hybrid:** As the collection dataset grows, potentially develop models that generate synthetic data calibrated to the real-world distribution — creating a data flywheel that allows buyers to augment real data with high-fidelity synthetic variants.

**Annotation layer:** Once data is collected, annotating it (action labels, contact labels, goal labels) multiplies value to buyers and can be sold as an upsell.

## 10. What Is Missing from Public Data

- Revenue and customer names: With a 2-person team and P25 batch status, this company is at the earliest possible stage. No public evidence of paying customers.
- Data collection protocols: How is quality assured? What are the actual collection methodologies? What environments are currently covered?
- Contributor network size and geographic coverage: How many contributors, what skill domains, what geographic spread?
- Pricing and business model specifics: Is this dataset sales, subscription, or project-based?
- Founder technical expertise: The CEO (Ananth Kashyap, Penn/Google) background in what Google function, and how that maps to data collection for embodied AI.
- Differentiation from generic video datasets: What specifically makes Sureform data superior to existing robotics datasets such as RH20T, Open X-Embodiment, and DROID?

## 11. Founder Interview Questions

1. What specific data types are you collecting today, and can you show us an example of a completed dataset — the collection protocol, the quality metrics, and how a customer would use it to train their model?

2. Your biggest near-term competitive threat is Scale AI moving into physical data collection. What is Scale current capability in this space, and what would it take for them to credibly compete with you within 18 months?

3. How do you recruit contributors with genuine physical expertise (tradespeople, skilled workers) at scale without degrading to generic crowdsourcing quality, and what is your contributor economics (pay rate, session length, retention)?

4. Describe your first paying customer — what did they need, what did you deliver, and what was the feedback on data quality compared to their internal collection?

5. What is the specific gap in existing open robotics datasets that your data fills, and how would a customer model training performance differ using your data versus those open datasets?

6. Physical Intelligence (Pi) and similar companies seem to be investing heavily in proprietary data collection as a moat. If your best potential customers decide to keep data collection internal, what is your fallback market?

7. Data quality in this space is notoriously hard to measure before a model is trained on it. How do you provide confidence to a buyer that your data will improve their model, and do you offer any performance guarantees?

8. What is the go-to-market motion — are you selling top-down (VP of ML relationships at frontier labs) or bottoms-up (researchers who find you and champion internally)?

9. With a 2-person team, what is the first 12 months plan for scaling collection operations — are you doing the collections yourself, working with university partners, or already recruiting a contributor network?

10. What is the defensible version of this business in 5 years — what does Sureform have that a well-capitalized competitor cannot replicate with 18 months of effort?
