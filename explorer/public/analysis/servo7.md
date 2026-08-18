# Servo7 - Investment Memo

**YC Batch:** W26 | **Stage:** Pre-Seed / Seed | **Location:** Amsterdam, Netherlands | **Team:** 3 | **Founded:** 2025

---

## 1. Executive Summary

Servo7 builds fully autonomous robots that unload loose-loaded shipping containers in warehouses. Founded in 2025 and backed by YC Winter 2026, the company addresses one of the most physically demanding, injury-prone, and difficult-to-automate tasks in global logistics. The technology claim is specific: a container unloaded end-to-end in under 2.5 hours with only 45 minutes of dock-door setup requiring no facility modification. Early customer relationships include CEVA, Stord, DHL, and PostNL — an extraordinary set of logos for a 3-person, year-old company. The founding team brings deep reinforcement learning (Boeing), autonomous defense systems deployed in production (Ukraine), and prior startup experience including an exit. This is one of the more compelling early-stage hard-tech opportunities visible at the seed stage. Key diligence focuses on the nature of customer engagements and demonstrated system reliability in production conditions.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Slug | servo7 |
| Website | https://servo7.com |
| YC Partner | Ankit Gupta |
| Status | Active |
| Industries | AI, Robotics, Logistics, Automation |

Servo7 targets the container devanning bottleneck in 3PLs, distributors, and large logistics operators. Their stated ambition of "fully autonomous supply chains" positions devanning as the first domain in a broader logistics automation roadmap.

---

## 3. Problem & Opportunity

Container devanning is widely recognized as the hardest unsolved automation problem in warehouse logistics:

- **Physical difficulty:** Workers must manually unload hundreds to thousands of boxes from a hot, confined container, often over 2-4 hours. OSHA rates devanning among the highest-injury warehouse tasks. Turnover is severe.
- **Technical difficulty:** Loose-loaded containers (floor-loaded, no pallets) present extreme variability — boxes stack irregularly at different heights, orientations, and with inconsistent packing quality. Traditional robotics cannot handle this variability without intelligent perception and manipulation.
- **Labor scarcity:** The skilled labor shortage in warehouse operations has intensified since 2020. Major 3PLs and distributors cannot reliably staff devanners even at elevated wages. This is a structural, not cyclical, problem.

**Economic scale:**
- Approximately 800 million TEUs shipped globally per year; a large fraction are loose-loaded
- Global warehouse automation market: ~$30B, growing 15%+ CAGR
- US 3PL market alone: $250B+; devanner labor cost at a large distribution center can run $1-5M per facility annually

---

## 4. Product & Technology

**Core performance specifications:**
- Full container unloaded in under 2.5 hours
- 45-minute setup time at the dock door (no facility modification required)
- Fully autonomous operation during unloading

**Technical components (inferred from team background and public information):**

- **Perception:** 3D computer vision detecting arbitrary box orientations, sizes, and stacking patterns in real time inside a constrained, dynamic environment
- **Manipulation:** Robotic arm(s) with adaptive grippers for heterogeneous package types including cardboard boxes, polybags, and irregularly shaped items
- **Policy/Motion planning:** Deep reinforcement learning for dynamic sequencing, grasp planning, and collision avoidance; Pieter Becking's RL work at Boeing is directly applicable
- **Scene understanding:** Jasper van Leuven's background building video generation models for autonomous driving (pre-Cosmos/Sora) suggests frontier capability in generative scene understanding

**Form factor:** Dock-door deployable with 45-minute setup implies a mobile or semi-mobile form factor that rolls into position without infrastructure modification — a critical commercial requirement for 3PLs operating under short-term contracts.

---

## 5. Business Model

The most commercially viable model for warehouse robotics is Robotics-as-a-Service (RaaS):
- Per-container fee or monthly subscription covering hardware, software, maintenance, and remote monitoring
- 3PLs strongly prefer OpEx models over CapEx hardware purchases due to variable contract structures
- RaaS also gives Servo7 operational telemetry from deployed systems, accelerating reliability improvement

No public pricing is disclosed.

---

## 6. Market Size & Competitive Landscape

**TAM:** Warehouse automation broadly ($30B+); devanning automation specifically is a smaller but high-concentration segment with few solved alternatives.

| Competitor | Approach | Key Limitation vs. Servo7 |
|---|---|---|
| Dextrous Robotics | AI robotic devanners, US-based | More mature but US-centric; direct competitor |
| Covariant (now Amazon) | AI robotic picking/placing | Broader picking use case, not devanning-specific |
| Mujin | Robot brain for logistics | System integrator model, complex deployment |
| Berkshire Grey | Broad logistics automation | Acquired by SoftBank, enterprise complexity |
| Human labor + conveyors | Status quo | High cost, high injury, unreliable staffing |

**Servo7 competitive position:**
- European beachhead with DHL and PostNL relationships de-risks the common US-only startup bias
- 45-minute deployment eliminates the facility-modification barrier that stalls many robotics pilots
- Team RL and defense-systems background may produce more robust real-world performance

---

## 7. Traction & Customers

Customer references for a 3-person, 2025-founded company are exceptional:

| Customer | Description |
|---|---|
| CEVA Logistics | Global top-5 3PL, $20B+ revenue |
| Stord | US-based tech-first 3PL, well-funded |
| DHL | World's largest logistics company |
| PostNL | Major Dutch postal and parcel carrier |

The nature of these relationships (paid deployment vs. pilot vs. reference call) is the most critical diligence question. Even unpaid pilots at these accounts demonstrate extraordinary ability to engage enterprise logistics operators at pre-product scale.

---

## 8. Team

**Pieter Becking - Co-Founder**
- Deep Reinforcement Learning at Boeing: applied RL to real-world physical systems at one of the most demanding engineering environments globally
- Shipped a working Hyperloop prototype: proven ability to build and deliver on complex hardware/software integrated systems under pressure
- Built and sold a prior recruitment tech startup: prior founder experience with a successful exit, rare at this stage

**Jasper van Leuven - Co-Founder**
- Developed and deployed autonomous defense systems in Ukraine: production-grade autonomous systems in adversarial, high-stakes environments
- Built the first video generation model for autonomous driving (before Cosmos and Sora): frontier capability in generative scene understanding applicable to perception in cluttered container environments

**Assessment:** This is one of the strongest two-person founding teams available in warehouse robotics at the seed stage. The combination of production RL (Pieter), frontier generative perception (Jasper), prior startup exit (Pieter), and deployed autonomous systems in adversarial conditions (Jasper) covers the core technical and entrepreneurial competencies required. The primary gap is commercial/GTM experience, standard for deep-tech founding teams and addressable through hiring.

---

## 9. Financials & Funding

| Item | Status |
|---|---|
| Investors | Y Combinator (W26) |
| YC Partner | Ankit Gupta |
| External capital | Not disclosed; likely in seed fundraise process |
| Revenue | Not disclosed; customer relationships suggest pilot or early revenue |
| Location | Amsterdam (lower cost base than SF/NYC) |

Hardware robotics companies typically require $3-10M to reach commercial deployment at scale. W26 timing places this memo at the likely outset of the seed fundraise.

---

## 10. Risks

1. **Hardware capital intensity:** Robotic systems require significant component cost, manufacturing overhead, and field support infrastructure that pure-software businesses avoid.
2. **Time to commercial scale:** Enterprise logistics procurement cycles run 6-18 months from pilot completion to scaled deployment agreement.
3. **Edge case reliability:** Loose-loaded containers present pathological variability. System reliability in the long tail of edge cases determines whether 3PLs trust the technology for production workloads.
4. **Team scale:** 3 people building a complex hardware-software system creates execution bottlenecks as customer pilots require simultaneous engineering, deployment, and support.
5. **Direct competitor funding:** Dextrous Robotics has raised substantially more capital and has a US market head start.
6. **Certification and safety:** Commercial warehouse deployment requires EU Machinery Directive compliance and OSHA alignment; certification timelines can surprise hardware startups.

---

## 11. Investment Recommendation

**Rating: High Interest / Priority Diligence**

Servo7 is among the most compelling early-stage hard-tech investments visible at the W26 stage. The market need is structural and permanent, the technical problem is well-scoped, the founding team credentials are elite, and the early customer logos are extraordinary for a 3-person 2025 startup. The investment thesis is straightforward: warehouse labor shortages are a permanent structural challenge, container devanning is the most labor-intensive and automation-resistant task in logistics, and Servo7 has the technical team to credibly solve it. Recommend scheduling a founder meeting within the next two weeks.

---

## 10 Founder Questions

1. **Customer engagement structure:** Of CEVA, Stord, DHL, and PostNL — which are paid engagements vs. unpaid pilots vs. reference calls? What are the contract values and terms for any paid work?

2. **System reliability in production:** What is the current throughput per hour and error/intervention rate in live deployments? How does the system respond to damaged packaging, non-standard box sizes, or over-packed containers?

3. **Setup process detail:** Walk me through the 45-minute setup step by step. What equipment do you bring to the dock? What does the operator do during unloading? What happens if the robot encounters something it cannot handle?

4. **Hardware cost structure:** Is the system built on a commercial robot arm platform or fully custom? What is your current bill-of-materials cost per unit, and what is the target cost at 50-unit production volume?

5. **Business model:** Are you pursuing RaaS or direct sale? What is your target pricing per container unloaded, and how does that compare to the fully loaded cost of a human devanning team at a DHL facility?

6. **Differentiation from Dextrous Robotics:** Dextrous has more capital and US market presence. How does your system compare technically, and why would a US logistics operator choose Servo7?

7. **Next 6 months:** What are the 3 most important technical and commercial milestones you need to hit in the next 6 months to de-risk the business for a Series A?

8. **Hiring plan:** What is the first non-founder hire you need to make, and what does the team look like at 12 months with seed capital?

9. **Certification roadmap:** What safety certifications are required for commercial deployment in the EU and US? Where are you in that process, and what is the timeline and cost?

10. **Capital needs:** How much are you raising in this seed round, what will the capital fund specifically, and what does a Series A-ready state look like for Servo7?
