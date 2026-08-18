# Investment Memo: Hub

**Company:** Hub (hub.xyz)
**Batch:** YC Spring 2026 (P26)
**Stage:** Early-stage (seed/Series A)
**Founded:** 2024
**Team:** 10 employees
**Location:** San Francisco, CA
**Tagline:** Real-world training data for frontier AI labs and robotics.

---

## 1. Industry Reality and Underlying Pain

Physical AI -- robots, autonomous vehicles, AR/VR agents, and any system that must perceive and act in the real world -- requires fundamentally different training data than language or image models. The internet has provided an enormous corpus for training large language models and vision transformers, but the physical world has no equivalent digital exhaust. A robot learning to pick produce, sort mail, or assist in a hospital cannot be trained on YouTube clips alone; it needs synchronized, calibrated, egocentric sensor streams: stereo RGB, metric depth, IMU (inertial measurement unit), 6-DoF visual-inertial odometry (VIO), and granular 3D hand pose data -- all captured in the actual environments where the robot will operate.

Collecting this data is extraordinarily hard. Commercial and industrial environments impose access restrictions. Sensor rigs must be calibrated. Collection must span diverse geographies, demographics, and task types to produce models that generalize. Annotation -- temporal action segmentation, object and hand tracks, dense scene captions -- requires domain expertise. The entire pipeline must achieve consistent quality at a scale that individual robotics companies cannot afford to build in-house. Synthetic data has proven insufficient for the sim-to-real gap that plagues embodied AI: models trained in simulation often fail catastrophically when deployed in the real world.

The result: the single largest bottleneck for physically embodied AI is not model architecture or compute -- it is the absence of high-quality, large-scale, real-world multimodal training corpora. Frontier labs and leading robotics manufacturers have begun building internal data teams, but collection is slow, geographic coverage is limited, and the overhead of operating a global contributor network is far outside their core competency.

---

## 2. Why This Problem Deserves a Company Now

Several forces have converged in 2024-2026 to make this the right moment:

**Robotics investment has reached a generational peak.** Humanoid and industrial robots from Figure, Physical Intelligence, Boston Dynamics, and Chinese competitors have attracted tens of billions in capital. Every company in this wave needs training data at scale; none wants to build their own collection infrastructure.

**Foundation model labs are extending into physical domains.** OpenAI, Google DeepMind, and Anthropic are all developing or acquiring physical AI capabilities. These organizations buy data programmatically at scale -- they are natural enterprise customers with large budgets and urgent timelines.

**Sensor hardware has become consumer-affordable.** Depth cameras, IMUs, and compute capable of real-time VIO now cost under $500. This allows Hub to deploy a large, distributed contributor network without prohibitive hardware cost, making the unit economics of data collection tractable.

**The data moat is becoming the central competitive advantage.** In the LLM era, compute and architecture could compensate for data limitations. For physical AI, there is no substitution: the company that owns the largest, most diverse, highest-quality real-world corpus has a defensible position that cannot be replicated quickly.

**Labor monetization through the machine economy.** Hub frames small businesses and workers earning income by capturing data during their normal workdays as the Machine Economy. Gig economy workers and SMBs facing margin pressure represent a motivated, scalable supply side.

---

## 3. What Customers Did Before

Before Hub, frontier labs and robotics companies faced a patchwork of deeply unsatisfying options:

- **Internal data teams:** Building a dedicated team to design capture rigs, recruit contributors, manage commercial site access, handle annotation pipelines, and enforce quality control. This costs millions and takes 12-24 months to reach meaningful scale.
- **Academic datasets:** Existing egocentric datasets (EPIC-Kitchens, Ego4D, HOI4D) were collected in controlled academic settings with limited diversity, inconsistent calibration, and licensing restrictions. They are insufficient for commercial model training at the quality frontier labs require.
- **Traditional data annotation vendors:** Firms like Scale AI and Appen provide annotation at scale but do not own the collection pipeline. Labs must generate their own raw data or commission bespoke collection -- an expensive, slow, project-by-project process.
- **Synthetic data:** Simulation environments (Isaac Gym, Mujoco) avoid real-world complexity but produce a sim-to-real gap. Models trained on synthetic data often fail to transfer to real environments, particularly for manipulation and human-robot interaction tasks.
- **DIY crowdsourcing:** Some labs have experimented with MTurk-style collection, but the result is noisy, inconsistently calibrated data with no control over environmental diversity or sensor quality.

None of these approaches satisfies the core requirement: continuous, calibrated, multimodal, egocentric data collected in genuine commercial and residential environments at production scale.

---

## 4. Product Mechanics

Hub operates a vertically integrated data pipeline with three distinct layers:

**Supply side -- the contributor network:** Hub has built a verified network of 150,000+ active contributors across 150 countries and 730+ commercial sites (shops, warehouses, residential environments). Contributors are equipped with Hub's EGO_RIG capture hardware, which synchronizes stereo RGB cameras with dense metric depth (RGB-D), a 200Hz IMU, 6-DoF VIO at 0.41 cm/m drift, and 3D hand pose at 21 keypoints. This rig produces the synchronized, calibrated sensor stream that embodied AI models require. Contributors earn income for data captured during their normal work activities, framed as the Machine Economy.

**Processing pipeline -- capture, enrich, annotate, QA:** Raw sensor streams are processed through Hub's proprietary pipeline:
- **Captured:** Sensor-synced egocentric streams ingested from contributor rigs
- **Enriched:** Image pairs with pixel-level QA, raw and edited versions
- **Annotated:** Object and hand tracks, temporal action segmentation, dense scene captions, audio diarization with language/accent/emotion labels
- **QA'd:** Frame-accurate quality control enforced before delivery

**Demand side -- dataset delivery:** Enterprise customers specify data requirements -- environment type, task category, geographic diversity, sensor configuration -- and Hub matches these against its network. The company claims bespoke collection begins within hours. 18.7M+ total contributions to date demonstrates non-trivial data flywheel momentum.

---

## 5. Key Wedge and Differentiation

Hub's core differentiation is the combination of physical network density, vertical sensor integration, and proprietary annotation infrastructure -- a combination that is extremely difficult to replicate quickly:

**Verified commercial site network.** The 730+ contracted commercial sites across 100+ industries represent a real-world studio network that took significant time and effort to assemble. Commercial environments -- shops, factories, kitchens, warehouses -- are the specific domains where robotics and physical AI deployments will occur, making this the highest-value collection context.

**Calibrated sensor rig standardization.** By standardizing the EGO_RIG across all contributors, Hub ensures that data from a contributor in Belgium and a contributor in Texas are interoperable. This removes a key quality bottleneck that plagues ad-hoc crowdsourced collection.

**Supply-side network effects.** As more frontier labs use Hub data, the case for contributing to the network strengthens for both SMBs (more income opportunities) and new enterprise customers (richer catalog). This creates a virtuous cycle that compounds over time.

**Speed of delivery.** Bespoke collection in hours, not weeks is a meaningful operational advantage for customers running fast model iteration cycles. If Hub can reliably execute on this claim, it becomes embedded in customer research workflows.

**Multimodal breadth.** Hub collects RGB-D, IMU, VIO, hand pose, audio with diarization, and image pairs simultaneously. Competitors offering single-modality data provide inadequate signal for embodied AI training.

---

## 6. Customer Profile

**Primary customers -- enterprise AI/robotics labs:**
- Frontier AI labs (implied to include top-3 by model capability): need physical world grounding for next-generation models
- Top-3 global robotics manufacturers (explicitly referenced): need manipulation, navigation, and human-robot interaction data
- Autonomous vehicle companies extending to general-purpose robotics
- AR/VR platform developers needing egocentric human motion data

Common characteristics: large R&D budgets, rapid model iteration cycles, strong preference for a reliable external supplier over building internal collection infrastructure, and acute sensitivity to data quality given training costs.

**Secondary participants -- the contributor network:**
- Small and medium businesses (shops, studios, facilities) looking for supplementary revenue with minimal disruption to normal operations
- Individual contributors in gig-economy-adjacent work seeking flexible income
- Professional studios (100+) providing higher-end image and annotation work

The two-sided market dynamic means Hub must simultaneously serve the quality and speed requirements of enterprise buyers while providing sufficient earning opportunity to attract and retain the contributor network.

---

## 7. Business Model and Pricing

Public information does not include explicit pricing, but the structure is inferable:

**Revenue model:** Hub most likely operates on a dataset licensing or data delivery contract basis with enterprise customers. Pricing is likely driven by:
- Volume of data (hours of egocentric footage, number of annotated frames, number of environments)
- Sensor modality (depth + IMU + VIO + hand pose commands premium over raw video alone)
- Specificity of collection (bespoke collection vs. catalog data)
- Annotation depth (raw streams vs. fully annotated with temporal segmentation and captions)

**Potential pricing tiers:**
- Catalog access: subscription or per-dataset licensing for standard collections
- Bespoke collection: project-based contracts with scope defined by environment type, geography, task category, and volume
- Annotation-only: processing customer-provided raw data through Hub's annotation and QA pipeline

**Cost structure:** The primary cost driver is contributor payout and hardware maintenance. The critical unit economic question is whether Hub captures sufficient margin between what enterprise customers pay per annotated hour of data and what contributors receive per hour of capture time, net of hardware amortization and processing costs.

The Machine Economy framing suggests Hub is positioning contributor payments as a meaningful income supplement rather than nominal micropayments, which is both a recruitment advantage and a cost commitment.

---

## 8. Competitive Landscape

**Scale AI:** The dominant player in AI data annotation, Scale has broad capabilities across text, image, and video. However, Scale is not primarily a data collection company -- it processes data that customers bring to them. Its physical AI ambitions are nascent, and it lacks Hub's contributor network and sensor rig standardization.

**Appen:** A traditional crowdsourced data collection and annotation vendor. Strong in text and basic image tasks; significantly behind in real-world multimodal collection and physical AI specialization.

**Sama:** A high-quality annotation services company. Focused on annotation services rather than collection, and not specialized in physical AI.

**Datacrop / Dataloop / V7 Labs:** Platform-centric annotation tools that enable customers to run their own pipelines. Less competitive as a full-service collection-to-annotation provider.

**In-house teams at robotics companies:** Physical Intelligence, Figure, and Boston Dynamics have begun building internal data teams. However, in-house collection is expensive, geographically constrained, and difficult to scale. These companies may remain Hub customers for breadth and geographic diversity even as they build internal capabilities.

**Synthetic data providers (Omniverse, simulation platforms):** Compete for the same training budget but are complementary rather than directly substitutable; the sim-to-real gap makes hybrid real+synthetic approaches the likely equilibrium.

**Potential future entrant risk:** A well-capitalized new entrant specifically targeting the physical AI data niche could emerge, potentially backed by large robotics investors. Hub's head start in building verified commercial sites and contributor infrastructure creates meaningful switching costs but is not insurmountable.

---

## 9. Expansion Path

**Near-term (0-18 months):**
- Deepen relationships with top-3 robotics customers; establish multi-year data supply agreements
- Expand commercial site network from 730 to several thousand sites, prioritizing logistics, food service, and healthcare
- Launch dedicated audio/language dataset product (already collecting multilingual field recordings with diarization)
- Build self-serve catalog browsing for smaller robotics startups that cannot afford fully bespoke collection

**Medium-term (18-36 months):**
- Expand geographically: Asia-Pacific and Europe are both large markets for industrial robotics with distinct environmental characteristics
- Develop a proprietary annotation platform that can be licensed or offered as a standalone service
- Move up the value stack: from raw data to curated training datasets to fine-tuning services for physical AI models
- Potential expansion into automotive/AV data collection, a large adjacent market

**Long-term:**
- Become the de facto data infrastructure layer for physical AI, analogous to what AWS is for cloud compute
- Build the Machine Economy into a genuine two-sided marketplace with its own network effects, contributor reputation systems, and enterprise data exchange
- Potential to license proprietary egocentric datasets directly to foundation model labs for general physical world understanding -- not just task-specific robotics training

The critical inflection point will be whether Hub can grow its commercial site network and contributor base fast enough to stay ahead of large customers' temptation to vertically integrate.

---

## 10. What Is Missing from Public Data

The public record on Hub is limited, and the following are key unknowns that would significantly affect investment conviction:

- **Revenue and contract details:** No ARR, contract values, or customer count data is public. The claim that frontier labs and top-3 robotics companies run on Hub data is meaningful but unverified; understanding the depth of these relationships (pilot vs. production contract, contract size) is critical.
- **Contributor economics:** What do contributors earn per hour of capture? What are Hub's gross margins after contributor payouts and hardware amortization? These unit economics determine scalability.
- **Data quality benchmarks:** There are no public third-party validations of Hub's data quality. Customers training models on Hub data may be the only source of quality signal, and those results are not public.
- **Churn and retention:** Retention rates on both sides of the marketplace are unknown. High contributor churn would undermine collection consistency.
- **Hardware ownership and logistics:** The EGO_RIG is proprietary; does Hub sell, loan, or lease rigs? Capital requirements to instrument a rapidly growing contributor base significantly affect working capital requirements.
- **Competitive timing:** How many companies are pursuing a similar approach to physical AI data collection, and at what stage of development? The market will move fast in 2025-2026.
- **Founder operational depth:** Tim Sprecher's background is limited in public bio; Armin Kiani has CS/robotics credentials and prior consumer data platform experience at Freedelity, but neither founder has deep operational experience running a two-sided marketplace at scale.

---

## 11. Founder Interview Questions

1. You claim frontier labs and top-3 robotics companies run on Hub data -- can you share the depth of these relationships? Are these production data supply agreements with recurring revenue, or early pilots? What does the typical contract structure and annual value look like?

2. Walk me through the unit economics of a single commercial site: what does it cost Hub to onboard and instrument a site with the EGO_RIG, what does the site earn per hour of capture, and what does an enterprise customer pay for the resulting processed dataset?

3. The EGO_RIG is central to your data quality story -- who manufactures it, do you own the IP, and what is the cost per unit? What is your current deployed rig count and how are you managing hardware logistics across 150 countries?

4. You mention 150,000+ active contributors -- what does active mean in your definition, and what is your monthly active contributor retention rate? What are the top reasons contributors churn?

5. Scale AI and other annotation vendors are well-capitalized and have existing enterprise relationships. What specific feature, quality bar, or workflow have your enterprise customers told you Scale cannot match for physical AI data?

6. Synthetic data for robotics has been improving rapidly (NVIDIA Isaac, Google STAR, etc.). How are your customers thinking about the real-vs-synthetic mix, and how does that affect their projected spend on Hub's data over the next 24 months?

7. Your pipeline promises bespoke collection in hours, not weeks -- can you describe the actual matching and dispatch workflow? What percentage of bespoke requests do you successfully fulfill within that timeframe, and what breaks down when you miss it?

8. What are your gross margins today, and how do you expect them to evolve as you scale? Where does Hub capture the most margin -- collection, enrichment, or annotation?

9. How do you prevent a large customer from replicating your network after learning your playbook? Do any of your commercial site or contributor agreements include exclusivity provisions?

10. You are an early-stage company with a team of 10 building global physical infrastructure across 150 countries -- what is your 18-month hiring plan, and which functional gaps most directly threaten your ability to execute?
