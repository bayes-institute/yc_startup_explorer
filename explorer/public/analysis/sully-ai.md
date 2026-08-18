# Investment Memo: Sully.ai

**Batch:** YC S21
**Stage:** Growth
**Location:** San Francisco, CA
**Team Size:** 49
**Website:** https://www.sully.ai

---

## 1. Industry Reality and Underlying Pain

Healthcare administration is one of the most labor-intensive industries in the United States. Physicians spend roughly two hours on administrative work for every hour of direct patient care. The documentation burden -- note-taking, ICD coding, prior authorizations, patient follow-up communications, scheduling -- consumes an estimated 2-3 hours per clinician per day and is the leading driver of physician burnout, with 54% of physicians reporting symptoms. Burnout has direct downstream costs: physicians leave practices, nurse practitioners shift to less demanding roles, patient throughput falls, and revenue per provider declines.

The $800B healthcare labor market is not primarily composed of nurses and physicians delivering care. Much of it is administrative: medical coders, scribes, prior authorization specialists, patient navigators, and front-desk staff. These roles are expensive, prone to error, and increasingly hard to hire and retain. The structural problem is that clinical documentation is a compliance requirement, not a care requirement -- it exists to satisfy payers and regulators, not patients -- yet it consumes physician time that should go to diagnosis and treatment.

---

## 2. Why This Problem Deserves a Company Now

Two forces have converged: the clinical AI stack has matured enough to handle nuanced medical conversations accurately, and provider burnout has reached a political tipping point where health systems will adopt anything that demonstrably reduces administrative load.

AI scribes have existed in some form for years (Nuance DAX, Suki, Nabla), but they were single-point solutions -- transcribing notes but doing nothing else. The shift that Sully represents is from a single tool (AI scribe) to a team of autonomous agents (scribe + coder + receptionist + triage + pharmacy tech) that collectively replace the administrative staff layer. This is a platform bet rather than a feature bet. The timing is right because LLM quality and reliability have crossed a threshold where multi-step clinical workflows (listen, summarize, code, route, follow up) can be automated end-to-end rather than just assisted.

Health systems are also under acute margin pressure post-pandemic. Labor costs are the largest cost line. Any technology that reduces headcount requirements while maintaining or improving output will get a serious hearing from CFOs, not just CMOs.

---

## 3. What Customers Did Before

Before Sully.ai, healthcare organizations managed administrative work through:
- Human scribes (expensive, inconsistent quality, difficult to scale)
- Physicians doing their own documentation during or after patient visits (15+ minutes per chart)
- Offshore medical coding teams (high error rates, delayed billing cycles)
- Separate point solutions for different administrative tasks (EHR documentation tool + separate coding tool + separate patient communication tool)
- After-hours charting by physicians, widely reported as the largest non-clinical time sink

The status quo at CityHealth, a documented Sully customer, had physicians spending 15 minutes per patient chart before Sully and 1-5 minutes after -- an 80-90% reduction in documentation time per visit.

---

## 4. Product Mechanics

Sully operates as a team of AI agents that collaborate to execute end-to-end clinical workflows:

- **AI Scribe Agent**: Listens to patient-provider conversations in real time, generates structured clinical notes with minimal edits required, integrates directly with EHR systems (Athenahealth, DrChrono documented).
- **AI Medical Coder**: Automatically assigns ICD-10 codes from the clinical narrative as part of the charting process. Reduces billing errors and back-office follow-up.
- **AI Receptionist**: Handles patient check-in workflows and intake.
- **AI Triage Nurse**: Routes patients based on acuity signals captured during intake.
- **AI Medical Consultant**: Assists with clinical decision support.
- **AI Pharmacy Tech**: Handles prescription-related administrative tasks.

The agents collaborate in the background -- the product description references a "ClawdBot" architecture where agents run autonomously. Integration with existing EHR systems is central to deployment: Sully is not asking practices to replace their EMR but to overlay autonomous agents on top of existing systems.

Documented outcome metrics: 2.4 hours saved per provider daily, 18.5% increase in patient volume (Nile Women's Health Care), 80% reduction in physician burnout (CityHealth), complete elimination of after-hours charting.

---

## 5. Key Wedge and Differentiation

The initial wedge is the AI scribe -- a lower-risk, immediately demonstrable value proposition that gets Sully into the EHR workflow. Once the scribe is live, Sully has a real-time audio feed of every patient encounter, which is the most valuable raw data asset in healthcare. From that position, each additional agent (coder, receptionist, triage) adds incremental value while deepening the integration and raising switching costs.

The multi-agent team framing is differentiated from point-solution competitors. Sully is positioning itself as the autonomous back-office team for a medical practice, not a single-tool vendor. This framing matters for enterprise sales: a health system buying one tool for scribing, another for coding, another for prior auth is now looking at a single platform that replaces multiple vendor relationships and administrative FTEs.

The 400+ healthcare organizations already on the platform represent a meaningful data advantage. Each clinical encounter trains the models on domain-specific language, workflows, and coding patterns. This data moat compounds over time.

---

## 6. Customer Profile

**Primary:** Outpatient primary care practices, specialty clinics, and telehealth providers in the 5-50 physician range. These organizations have enough volume to justify the platform but lack the IT infrastructure of large health systems that might build internally.

**Secondary:** Large health systems and hospital networks seeking to reduce administrative labor costs at scale. The 49-person team and documented 400+ organization customer base suggests Sully is actively pursuing both segments.

**Characteristics of high-fit customers:** High patient volume, significant after-hours charting burden, multiple specialties on a single EHR, existing burnout and retention problems among clinical staff.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The likely model is per-provider per-month SaaS, potentially with a tiered structure based on the number of agents activated (scribe-only at a lower price point, full agent team at a higher price). For reference: Nuance DAX charges approximately $150-300/provider/month for AI scribe alone. If Sully can charge a premium for the full multi-agent stack at $400-700/provider/month, and the average practice has 5-20 providers, the ACV per customer is substantial. At 400+ organizations, even at a conservative $50K average ACV, this implies $20M+ ARR -- though the actual mix of organization size and contract value is unknown.

---

## 8. Competitive Landscape

- **Nuance DAX (Microsoft)**: The market-leading AI scribe, deeply embedded in Epic and other major EHRs. Enterprise sales motion, large installed base. Competes on scribe quality; does not offer the multi-agent back-office vision.
- **Suki**: AI voice assistant for clinical documentation. Point solution, recently expanded into coding assistance.
- **Nabla**: European-origin AI scribe, strong in independent practices.
- **Abridge**: AI clinical documentation backed by UPMC, focused on large health system deployment.
- **DeepScribe**: AI scribe with specialty focus.
- **Ambience Healthcare**: Backed by a16z, pursuing the multi-agent back-office vision most similarly to Sully.

The critical competitive question is whether Sully can differentiate on multi-agent breadth before well-funded competitors like Ambience or Microsoft/Nuance execute a similar platform expansion.

---

## 9. Expansion Path

1. **Full EHR replacement**: Dr. Frederick (Nile customer) is quoted as seeing Sully evolving into the primary EMR. If Sully captures all clinical data natively, it could displace legacy EHR vendors for its customer segment.
2. **Hospital operations layer**: Beyond clinical documentation, hospital operations include scheduling, bed management, supply chain, and revenue cycle. Each is a potential agent product.
3. **Payer integrations**: Prior authorization is one of the most painful administrative workflows in healthcare. An AI agent that automates prior auth submissions would command significant willingness to pay.
4. **International expansion**: Administrative burden is a universal healthcare problem. The agent architecture is language-model-based and can be adapted to non-English-speaking markets.
5. **Data and analytics products**: A platform processing 400+ organizations' clinical encounters has unique population health data that could be monetized as analytics for payers, pharmaceutical companies, or health systems.

---

## 10. What Is Missing from Public Data

- Actual ARR or revenue figures are not disclosed. The 400+ organization claim is the primary scale indicator but tells us nothing about average contract size or churn.
- The founder (Ahmed Omar) has an unusual background (3x MMA Gold Medalist, not a healthcare or engineering native). The company bio is sparse. Understanding the full founding team and clinical advisory structure is important given the complexity of healthcare regulation.
- EHR integration depth is unclear. Deep EHR integration (bi-directional data exchange, not just read access) is the key determinant of stickiness and clinical accuracy. Which EHRs are deeply integrated vs. surface-level connected?
- HIPAA compliance architecture and audit history. Healthcare requires a BAA with every customer; the security posture of a 49-person team handling PHI at scale is worth examining.
- Accuracy benchmarks vs. human scribes. The 80% burnout reduction claim is from a single case study. Systematic accuracy data across specialties and EHR environments is not available.
- Pricing and gross margin structure. AI inference costs at the per-encounter level (audio processing, LLM calls, EHR writes) need to be weighed against the per-provider subscription price.

---

## 11. Founder Interview Questions

1. You claim 400+ healthcare organizations. What does the revenue distribution look like -- how many are paying, what is the average contract value, and what is the annual churn rate?

2. The multi-agent team vision is compelling, but each agent adds integration complexity. Which agents beyond the scribe are fully in production vs. still in beta, and what does the activation rate of the full agent suite look like among your existing customer base?

3. Nuance DAX has Microsoft distribution and deep Epic integration. How do you win against them in a health system that is already deeply embedded in the Microsoft ecosystem?

4. You are processing PHI at scale. Walk me through your HIPAA compliance architecture -- how do you handle data residency, model training on patient data, and BAA compliance across 400+ organizations simultaneously?

5. The EHR integration is the critical technical dependency. Which EHRs do you have deep bi-directional integration with, and what does the integration timeline look like for a new customer on an EHR you have not yet integrated with?

6. Ahmed, your background is not traditional healthcare or engineering. What is the founding story -- how did you identify this problem, and who on the team has the deep clinical workflow expertise to ensure the agents are accurate in a clinical context?

7. The ICD-10 coding agent is a high-stakes product -- coding errors cause billing denials and, in edge cases, fraud liability. What is your accuracy rate on coding vs. human medical coders, and how do you handle cases where the agent codes incorrectly?

8. What does the typical sales cycle look like, and who signs the contract -- the physician owner, the practice manager, the hospital CFO, or the CIO? How has this changed as you have moved from small practices to larger health systems?

9. If Sully eventually becomes the primary EMR for some practices, that is an extraordinarily high-stakes infrastructure role. What is your roadmap for that transition, and are you actively building EMR capabilities or is that a long-term aspiration?

10. You are a team of 49 people. What are the 10 most important roles, and where are you currently under-resourced -- in engineering, clinical operations, sales, or compliance?
