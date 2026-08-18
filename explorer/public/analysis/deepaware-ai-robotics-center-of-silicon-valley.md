# Investment Memo: DeepAware AI (Robotics Center of Silicon Valley)

**Batch:** YC S25 | **Stage:** Pre-Seed/Seed | **Location:** San Francisco, CA + Boston, MA
**Category:** AI, Machine Learning, Robotics, Supply Chain, Data Engineering
**Group Partner:** Ankit Gupta

---

## 1. Executive Summary

DeepAware AI, operating as Robotics Center of Silicon Valley (SVRC), is building the end-to-end infrastructure layer for physical AI -- covering hardware procurement, data collection, model training, and fleet deployment for robotics teams. The company combines a hardware distribution business (curated catalog of robots and parts, 72-hour delivery or Bay Area pickup) with a software platform called "Fearless" that manages the full robot learning lifecycle: data ingestion, episode annotation, model training, fleet deployment, and safety validation. SVRC is positioned as "the deployment layer for physical AI" -- absorbing the complexity between research demos and real-world robot deployments. At four people and backed by YC S25 and NVIDIA Inception, the company is extremely early but is building in a market that is heating rapidly as humanoid and manipulation robotics move from lab to production.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC S25 |
| Team | 4 |
| Location | San Francisco, CA + Boston, MA |
| Website | roboticscenter.ai |
| Founders | Jerry Huang, Stela Tong |

DeepAware AI operates two complementary businesses under one roof: a hardware distribution and services business (SVRC -- Robotics Center of Silicon Valley) and a software platform (Fearless) for robot learning data management, model training, and fleet deployment. The company has physical showrooms in San Francisco (90 Welsh St) and Boston (125 Western Ave, near MIT and Harvard), and is a member of the NVIDIA Inception program. Customers include AI labs, industrial operations, research teams, and event producers.

---

## 3. Problem and Market Opportunity

**The Problem -- Three Layers:**

1. **Hardware procurement friction:** Getting robots and parts to research teams and enterprise operators is slow (weeks to months), opaque (no transparent pricing or demo access), and fragmented. Teams waste time sourcing hardware instead of building AI.

2. **Data management chaos:** Robot learning teams lose 40% of engineer time to "data plumbing" -- episodes scattered across laptops, NAS drives, and S3 buckets; no systematic way to find failures, reproduce results, or share datasets across the team.

3. **Policy debugging opacity:** Without frame-level replay linked to joint states, debugging robot policy failures is guesswork. Teams re-collect weeks of data for failures they cannot precisely diagnose.

**Market Size:** The global robotics market exceeded $70B in 2024 and the physical AI / embodied AI segment is growing explosively. Key drivers: humanoid robot commercialization (Figure, Physical Intelligence, Apptronik, 1X), manipulation for manufacturing and logistics (Covariant, Machina Labs), and the scaling of robot learning data collection (similar to how data curation drove LLM advances). The physical AI infrastructure market -- data platforms, deployment tooling, training infrastructure -- is nascent but likely to become a multi-billion-dollar category as the robot fleet scales.

**Why Now:** Foundation models for robotics (ACT, Diffusion Policy, Octo, RT-2, OpenVLA) have created a step-change in robot learning capability, but the tooling for data collection, curation, training, and deployment has not kept pace. 2025-2026 is the window where practical, opinionated tooling can become the standard -- similar to how Weights & Biases became the de facto ML experiment tracker before the market was contested.

---

## 4. Solution and Product

**Hardware Distribution (SVRC):**
- Curated catalog including humanoids (Unitree G1), quadrupeds (Unitree Go2), manipulation arms (xArm 6/7, UR5e/UR10e, AgileX Piper), dexterous hands, and teleoperation kits
- 72-hour delivery or Bay Area pickup
- Transparent pricing, demo-ready configurations, buy or rent options
- Showrooms in SF and Boston with live robots available for testing
- Repair shop and ongoing support

**Fearless Platform (Software):**

Five-stage pipeline sharing a unified data model:

1. **Ingest:** 500+ episodes/hour via API, S3/GCS sync, or fleet streaming; auto schema validation and metadata extraction
2. **Annotate:** Language instruction labeling, keyframe markers, batch annotation workflows with COCO/VIA export
3. **Train:** End-to-end policy pipeline from dataset curation to training jobs; LeRobot and HuggingFace native; auto-retrain on failure thresholds
4. **Version:** Model registry with full dataset and config lineage; dev/staging/prod promotion; ONNX and TorchScript export
5. **Deploy:** Real-time monitoring, failure mining, performance alerts, fleet management across facilities

**Additional capabilities:** World Studio (drag-and-drop 3D scene editor for simulation), VLA Paradigm Lab (benchmark ACT, Diffusion Policy, Octo, RT-2, OpenVLA side-by-side), Teleoperation Hub (low-latency remote control with force feedback and VR support), and Validation Hub (ODD definitions, FMEA worksheets, safety case templates).

**Data catalog:** 108 public robotics datasets, 13+ TB total data, 5,000+ hours of robot episodes across 20+ formats -- available via the Fearless platform.

---

## 5. Business Model and Unit Economics

**Three revenue streams:**

1. **Hardware sales and rental:** Margin on hardware distribution. Likely 10-30% gross margin on hardware (distribution economics) but with significant value-add from curation, demo configs, and support. Rental model provides recurring revenue.

2. **Fearless SaaS:**
   - Academic: Free ($0, up to 5 members, 500GB)
   - Pro: $249/month (up to 20 members, 5TB, failure mining, fleet integration for up to 10 robots)
   - Enterprise: Custom pricing (unlimited scale, self-hosted option, SOC 2, dedicated support)

3. **Data collection services:** Managed teleoperation campaigns delivering training-ready datasets. This is a high-margin services business that also feeds proprietary data back into the platform.

**Revenue model strengths:**
- Hardware creates initial customer relationship and generates immediate cash
- SaaS creates recurring revenue and high switching costs (data and workflow lock-in)
- Data collection services are high-value and difficult to scale -- but provide moat-building proprietary data
- The three revenue streams are mutually reinforcing: hardware customers naturally need data management and training tools

**Unit economics:** At $249/month Pro tier, even modest customer counts generate meaningful SaaS ARR. Enterprise contracts (custom pricing) likely dominate revenue quickly as AI labs and industrial operators engage. Hardware distribution volumes depend on the breadth of the catalog and the pace of robotics adoption.

---

## 6. Traction and Metrics

**Signals:**
- Physical showrooms operational in San Francisco and Boston
- NVIDIA Inception program membership (competitive selection process)
- 108 public datasets catalogued and accessible
- 86+ integrated tools on Fearless platform
- 60+ robot models supported
- 7 open job postings (strong growth signal for a 4-person company)
- Customers include AI labs, industrial operations, research teams, and event producers

**Unknowns:** Revenue, customer count, hardware GMV, SaaS ARR, and data collection contract values are not publicly disclosed. The breadth of the platform (86+ tools, 60+ robot models) is impressive for a 4-person team but raises questions about depth vs. breadth tradeoffs and technical execution risk.

---

## 7. Competitive Landscape

| Competitor | Positioning | Overlap with SVRC |
|---|---|---|
| Scale AI | Data collection and labeling at scale | Robotics data collection; larger and more capital-intensive |
| Roboflow | Computer vision data management | Image/video annotation; less robotics-specific |
| Weights & Biases | ML experiment tracking | Training management; not robotics-specific or hardware-linked |
| Hugging Face | Open-source ML platform | Dataset sharing; not robotics-specific deployment tooling |
| NVIDIA Isaac | Simulation and deployment for robotics | Simulation-heavy; SVRC is complementary, not directly competitive |
| Physical Intelligence | Robot foundation model development | Customer, not competitor; SVRC is the infrastructure layer |
| Covariant | Robot AI for logistics | Customer/partner, not competitor |

**SVRC's differentiation:** No single competitor covers the full stack from hardware procurement through data collection, model training, fleet deployment, and safety validation. SVRC is attempting to be the only integrated provider -- the "full OS" for physical AI teams. This is a large surface area but also creates significant value if executed well.

**Key risk:** Scale AI is entering robotics data collection with substantial capital. If Scale AI builds the data collection layer and a large cloud provider builds the training/deployment layer, SVRC could be squeezed from both sides.

---

## 8. Team Assessment

**Jerry Huang (Founder):** Building the infrastructure layer for physical AI. Focused on the gap between research demos and reliable robot deployments. Active robotics community presence in the Bay Area.

**Stela Tong (Founder):** Building DeepAware AI. LinkedIn background indicates operational and business development experience relevant to the enterprise sales motion.

**Group partner:** Ankit Gupta is a YC partner with relevant background. NVIDIA Inception membership suggests external validation from the leading robotics AI platform provider.

**Team risk:** Four people is dangerously thin for a company attempting to build and sell hardware distribution, a comprehensive software platform (86+ tools), and data collection services simultaneously. The product breadth is impressive but execution risk is very high. Prioritization decisions will be critical -- the team needs to identify the highest-value wedge and avoid spreading too thin. Seven open job postings suggest they are aware of this and moving to scale, but hiring takes time.

---

## 9. Technology and Moat

**Data moat:** SVRC's data collection services generate proprietary training datasets. As the company runs more teleoperation campaigns, it accumulates episodes that no competitor can easily replicate. This flywheel -- hardware brings customers, customers generate data, data improves the platform, the platform attracts more customers -- is the right long-term moat if the company can maintain the hardware-to-software integration.

**Format expertise:** Native support for HDF5, RLDS, LeRobot Parquet, ROS Bag, and custom formats is genuinely non-trivial. Building correct parsers and validating data quality across these formats requires deep domain expertise. This creates switching costs for customers who have standardized their pipelines on Fearless.

**Physical presence moat:** The San Francisco and Boston showrooms are hard for software-only competitors to replicate. Physical access to robots for testing, combined with the ability to do on-site data collection, creates a relationship with customers that SaaS-only tools cannot match.

**Network effects:** As more teams store datasets on Fearless and use the platform for training and deployment, the shared dataset catalog grows (108 public datasets already). Cross-team dataset discovery and benchmarking create network effects that strengthen the platform over time.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| 4-person team executing hardware + software + services simultaneously | Very High | Prioritize: identify highest-margin wedge and focus; hire aggressively with next capital |
| Scale AI / well-funded entrants dominate data collection | High | Proprietary robotics-specific expertise and hardware integration are moat; focus on manipulation/embodied AI specificity |
| Hardware distribution is low-margin and capital-intensive | High | Use hardware as a loss-leader for software subscription and services revenue; drive customers to Fearless |
| Product breadth (86+ tools) exceeds team depth | High | Risk of shallow implementations across the board; needs tighter product prioritization |
| Enterprise sales cycles are long for AI labs and industrial operators | Medium | Research institutions can use free tier; enterprise motion requires dedicated sales headcount |
| Robotics adoption slower than anticipated | Low | Robotics adoption is clearly accelerating in 2025-2026; timing risk is low |

---

## 11. Investment Thesis and Recommendation

**Bull case:** SVRC becomes the "GitHub + Vercel + AWS" for physical AI teams -- the place where robotics engineers source hardware, store and version their training data, run training jobs, and deploy to production fleets. As the robot economy scales from thousands to millions of deployed units, SVRC captures infrastructure spend across the full stack. The data flywheel creates a proprietary dataset advantage that makes the platform increasingly valuable over time. Exits at 15-20x revenue as the infrastructure layer for a multi-hundred-billion-dollar robotics industry.

**Bear case:** The company is trying to do too much with too few people. It fails to execute deeply on any single layer, gets outcompeted by focused players (Scale AI on data, NVIDIA on training infrastructure, a well-funded startup on fleet management), and exits below expectations or pivots to a narrower niche.

**Verdict: CONDITIONAL POSITIVE -- Recommend investment with strong conviction on team's ability to prioritize.**

The market is right, the timing is right, and the integrated hardware-plus-software strategy is strategically differentiated. However, the execution risk of a 4-person team attempting 86+ tools, hardware distribution, and data collection services is very high. The investment should be conditioned on evidence that the team has identified a clear prioritization framework and is making focused bets. The NVIDIA Inception membership and physical showrooms are strong moat signals. Key diligence: revenue by segment, top 5 enterprise customers and their use cases, and the founders' honest assessment of where they are deepest vs. shallowest in the product.

---

## 10 Key Questions for the Founders

1. **What is your current revenue breakdown across hardware sales, Fearless SaaS, and data collection services, and which segment is growing fastest?** With three revenue streams at four people, we need to understand where the actual traction is concentrated.

2. **You have 86+ tools listed on the Fearless platform -- which five are used by 80% of your customers, and which are genuinely production-ready vs. still in development?** Product breadth can mask shallow depth; we want to understand where the platform is truly differentiated.

3. **Walk me through your top three enterprise customer engagements -- who are they, what are they using, and what is the contract value?** Reference customer details will tell us whether this is real enterprise traction or pilot-stage relationships.

4. **How are you thinking about prioritization given a 4-person team -- is the long-term bet on hardware distribution, data management software, or data collection services?** We are concerned about execution risk from the breadth of the offering and want to understand the strategic framework.

5. **Scale AI is moving into robotics data collection -- what is your differentiation when a customer can get Scale AI's data collection services for manipulation tasks?** This is the most direct competitive threat to the services business and we want a specific answer, not a general one.

6. **What is the Fearless platform's customer retention like -- once a team has stored 6 months of robot episodes on the platform, what is the churn rate?** Switching cost dynamics are critical to underwriting the SaaS moat.

7. **How does NVIDIA Inception membership translate into concrete business value for SVRC -- referrals, co-marketing, compute credits, or something else?** We want to understand whether this is a meaningful business relationship or a branding affiliation.

8. **Stela, what is your specific background in robotics or AI, and how does it complement Jerry's?** The founding team needs to be evaluated as a pair, and we need to understand how the complementary skills map to the company's three business lines.

9. **What is the economics of a typical data collection engagement -- what does a customer pay for a 1,000-episode teleoperation campaign, what are your costs, and what is the gross margin?** Data collection services could be the highest-value business, but only if the economics work.

10. **What are your hiring priorities with the next round of capital, and what is the profile of the person most critical to hire in the next 90 days?** Given the execution risk, the team composition decisions made with the next capital are the most important variable in the company's near-term trajectory.
