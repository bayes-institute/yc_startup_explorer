# Boost Robotics — VC Analyst Investment Memo

**YC Batch:** P25 (Spring 2025) | **Location:** Boston, MA | **Category:** Robotics / Hard Tech / Data Center Infrastructure
**Team:** Hardik Singh (Co-Founder, CMU Robotics MS), Hans Kumar (Co-Founder, ex-Boston Dynamics + CMU) | **Founded:** 2025 | **Website:** https://www.boostrobotics.ai
**Data Confidence:** Low-Medium — Company is at the earliest stage (founded 2025, team of 2, single public page crawled). No customer data, revenue, or deployment metrics are publicly available. Founding team pedigree and institutional affiliations (NVIDIA Inception Program, HEBI Robotics partnership) provide supplementary signal.

---

## Industry Reality and Underlying Pain

Data centers are the physical substrate of the AI economy, and their operational reality is grimmer than white-paper descriptions suggest. The global AI buildout is pushing rack power density from a traditional 10 kW to 40-100 kW and beyond for GPU clusters. At that density, thermal anomalies, cooling failures, and cable faults carry catastrophic consequences — unplanned downtime in a hyperscaler facility can cost $100K-$500K per hour in SLA violations, insurance claims, and lost compute revenue. The global data center operations and maintenance market is estimated at $15B+ and is growing faster than the facilities themselves.

The staffing picture is equally broken. Data center technician roles are difficult to fill — the work is unglamorous, physically demanding, and geographically constrained. Hiring has not kept pace with capacity expansion. Human inspection rounds happen on shift schedules (weekly or monthly) rather than risk-driven schedules, meaning slow-moving failures — overheating hardware, unseated cables, indicator faults — accumulate between rounds. Remote monitoring systems see thermal and power data streams but cannot physically intervene. Remote hands services are reactive, expensive, and slow. Nothing in the current stack provides autonomous, continuous, physical presence inside a live data center.

## Why This Problem Deserves a Company Now

Three forces are converging that make 2025 the right moment:

1. **AI buildout velocity.** Hyperscalers (Microsoft, Amazon, Google, Meta) and their colocation partners are under unprecedented pressure to expand capacity faster than human teams can operate and maintain it. The operational staffing gap is structural, not cyclical.

2. **Robotics hardware maturity.** Actuators, LIDAR, depth cameras, compute-at-the-edge, and real-time motion planning have all crossed cost and performance thresholds that make a commercially viable data center robot feasible. CMU Robotics Institute and Boston Dynamics have been central to proving these components at scale.

3. **Founder timing.** Hardik Singh and Hans Kumar are products of precisely the institutions — CMU Robotics Institute and Boston Dynamics — that defined modern robot locomotion and manipulation. Their pedigree reflects direct experience building systems that operate in unstructured, real-world environments. The NVIDIA Inception Program membership and HEBI Robotics partnership signal early ecosystem embeddedness.

## What Customers Did Before

Data center operators currently rely on:
- **Scheduled human walk-throughs** (weekly or monthly), creating multi-week gaps in physical inspection coverage
- **Passive sensor networks** (thermal cameras, PDU power monitoring) that detect but cannot remediate
- **Remote hands services** (contracted technicians dispatched reactively) — expensive, slow, not continuous
- **Insurance and SLA reserves** that price in the cost of undetected failures rather than preventing them

Nothing in the current stack is autonomous, continuous, or capable of both detecting and physically addressing a problem.

## Product Mechanics

Boost Robotics is building autonomous mobile manipulation robots — the mobile component navigates data center aisles, and the manipulation component performs physical tasks. Based on available public information, the initial use case is inspection and maintenance:

- **Autonomous navigation** through live data center aisles (tight corridors, active equipment, cable trays)
- **Visual and sensor-based inspection** (thermal imaging, LED state reading, cable seating verification)
- **Physical manipulation** for remediation tasks (cable management, button interactions, potentially hardware staging)
- **DCIM integration** to feed inspection data back to operations dashboards

The most technically challenging element is safe autonomous operation in a live, high-stakes environment with active electrical infrastructure, constrained geometry, and zero tolerance for contact with live equipment.

## Key Wedge and Differentiation

The founding team is the wedge. Hardik Singh multi-platform robotics experience — autonomous drones, rovers, tractors, hexapods, quadrupeds, and robot arms across both cobot and industrial categories — combined with Hans Kumar direct experience at Boston Dynamics represents one of the strongest 2-person hard-tech founding combinations observable in a YC cohort. The CMU Robotics Institute affiliation provides ongoing access to research, talent, and credibility.

The go-to-market wedge is starting with inspection (lower liability, immediate ROI via reduced insurance premiums and faster triage) before expanding to active manipulation. This sequencing allows deployment into live environments with a risk profile that procurement and legal teams can accept before the product proves itself.

The HEBI Robotics partnership is notable: HEBI makes modular, high-torque actuators used in research-grade manipulators, suggesting the hardware architecture is serious rather than off-the-shelf consumer robotics.

## Customer Profile

**Primary:** Hyperscalers and Tier-1 colocation providers (Equinix, Digital Realty, NTT, Iron Mountain) — organizations with the budget, operational sophistication, and scale to run structured pilots, facing the most acute staffing and SLA pressure. A single avoided SLA violation or insurance event can justify a full year of deployment cost.

**Secondary:** Enterprise data centers running private AI infrastructure (financial services, healthcare, government) where security requirements may actually make autonomous robots preferable to contractor-based remote hands.

**Entry signal:** The website CTA is "Book a Pilot" — the company is in active pilot solicitation, which is the correct motion for a hardware company at this stage.

## Business Model and Pricing

The likely model is Robotics-as-a-Service (RaaS): a recurring monthly subscription per robot deployed, with an initial integration and deployment fee. This aligns with the customer preference to treat cost as operating expense rather than capital expenditure, and with the company need for recurring revenue to finance ongoing hardware maintenance and software updates.

Comparable benchmarks: Aethon (hospital logistics robots) and Fetch Robotics (warehouse) charge $5K-$10K per robot per month. Data center operators, given the value density of their environments, should support similar or higher pricing. A single avoided SLA violation at a major colocation facility can exceed $500K — the value justification is asymmetric.

Unit economics at small scale are challenging (hardware COGS, firmware updates, field service), but improve rapidly with volume and software amortization.

## Competitive Landscape

There is no direct public competitor in autonomous mobile manipulation for data centers. The adjacent landscape:

- **Boston Dynamics (Spot):** Used for some inspection applications but not productized for data centers; Boost has ex-Boston Dynamics talent.
- **Gather AI:** Drone-based warehouse inventory inspection — different environment and form factor.
- **DCIM vendors (Schneider Electric, Vertiv):** Software and sensor-based monitoring only, no robotics.
- **Remote hands services:** Human labor, reactive, not autonomous.
- **Hyperscaler internal projects:** Microsoft and Google have internal robotics research but have not productized for data center inspection.

The absence of direct competition reflects both the genuine difficulty of the problem and the market early stage. First movers in hard-tech markets sometimes pioneer demand that later entrants capture — execution speed matters enormously.

## Expansion Path

1. **Inspection (current):** Thermal, power state, visual anomaly detection — deployable now, immediate ROI on insurance and SLA.
2. **Active maintenance:** Cable management, hardware swap staging, physical indicator interactions — requires manipulation hardware maturity and safety certification.
3. **Predictive maintenance integration:** Feed inspection data into DCIM and AI-powered predictive failure models — becomes a data business on top of the hardware business.
4. **Multi-facility fleet management:** One operator managing robots across multiple facilities — software layer becomes the primary value and margin driver.
5. **Adjacent verticals:** Telecom central offices, industrial facilities, pharmaceutical clean rooms — all share the high-stakes, hard-to-staff physical inspection problem.

## What Is Missing from Public Data

- Named pilot customers or letters of intent
- Hardware unit economics and COGS estimates
- Specific manipulation task list and capability roadmap
- Safety certification approach for live data center environments (UL, CE, or equivalent)
- Software stack details (perception, motion planning, fleet management)
- Capital raise details beyond YC participation
- Timeline to first commercial deployment
- Any indication of enterprise procurement conversations

## Founder Interview Questions

1. What specific manipulation tasks can the robot perform today, and what is the roadmap to the next capability tier — what is the hardest unsolved engineering problem between here and there?

2. You mention saving millions in insurance premiums and SLA violations. Have you validated this with a data center operator insurance team or legal/finance team, or is this the customer self-reported estimate?

3. What does your pilot structure look like — scope, duration, success criteria, and how you handle liability if the robot causes an incident in a live facility?

4. HEBI Robotics is listed as a partner. What is the nature of that relationship — component supply, joint development, or something else — and what happens to your hardware supply chain if that relationship changes?

5. Boston Dynamics and CMU have significant robotics IP. How have you designed around any IP encumbrances from Hans prior employer, and is there any non-compete or IP assignment risk from his Boston Dynamics tenure?

6. Data centers are extremely security-sensitive. How do you handle the security and compliance requirements that a hyperscaler or Tier-1 colo IT team will impose on a device physically navigating their facility and capturing high-resolution video?

7. What is the total addressable market defined bottoms-up — how many data center facilities in the US are large enough to justify a robot deployment, and what is the realistic revenue per facility per year?

8. You are a 2-person team with a very hard hardware problem. What is your hiring plan for the first 3 engineers, and what capabilities are you prioritizing — mechanical engineering, software, or field reliability?

9. The data center robotics market does not yet exist at commercial scale. How are you thinking about the risk that you spend 18 months proving the technology while a Boston Dynamics or Spot Robotics pivot captures the enterprise relationship?

10. What does the path to a second customer look like after the first pilot — is it a reference sale, a direct outbound motion, or something else — and what are the structural barriers to replication across different data center operators?
