# Investment Memo: CombineHealth

**YC Batch:** Winter 2023 | **Stage:** Growth | **Location:** San Francisco | **Team Size:** 15
**Website:** https://www.combinehealth.ai | **YC Profile:** https://www.ycombinator.com/companies/combinehealth

---

## 1. Company Overview

CombineHealth is building an AI workforce for healthcare revenue cycle management (RCM), with a focus on preventing revenue leakage in health systems. The company's platform deploys autonomous AI agents — most prominently "Amy" — that work alongside human billing and coding staff to automate and improve accuracy across the full RCM workflow: eligibility verification, clinical documentation improvement (CDI), medical coding, claim submission, denial management, AR follow-up, and appeal drafting. Every payer response feeds back into upstream processes, creating a continuous learning loop that reduces repeat denials. CombineHealth integrates directly with major EHR and practice management systems. The company was founded in 2022, went through YC W23, and has grown to a 15-person team.

Notably, the company initially launched as UpTrain AI — an open-source ML observability and LLM evaluation tooling platform — before pivoting to healthcare RCM, demonstrating the founders' willingness to iterate rapidly toward a stronger product-market fit.

---

## 2. Problem & Market Opportunity

Healthcare revenue cycle management is one of the most expensive and inefficient back-office functions in the U.S. healthcare system:

- U.S. hospitals spend approximately $250 billion per year on billing and administrative costs (JAMA estimates)
- Claim denial rates average 5-10% across the industry, with some specialties exceeding 15%
- Re-working a denied claim costs $25-$118 per claim (HFMA data)
- Coding errors and CDI gaps result in undercoding (revenue leakage) and overcoding (compliance risk)
- The industry faces a chronic shortage of experienced medical coders as the profession ages out

The total addressable market for RCM technology in the U.S. alone is estimated at $250 billion annually in administrative spending, with the software and services layer representing a $50-80 billion addressable opportunity. AI-specific RCM software is growing rapidly; Nuance (acquired by Microsoft for $19.7B), Olive AI (raised $902M, later restructured), Waystar (IPO 2024, $4B+ market cap), and Availity (private, $1B+ revenue) validate the scale of investment in this category.

---

## 3. Solution & Product

CombineHealth's platform consists of AI agents — modeled as AI employees — deployed across discrete RCM workflow stages:

**Eligibility & CDI (Upstream Intelligence):**
- Automated insurance eligibility verification (85% faster per case study)
- Clinical Documentation Improvement: AI identifies 5x more CDI opportunities than traditional workflows by analysing physician notes against coding requirements before claim submission

**Coding:**
- Amy, the AI coding agent, achieves 97% coding accuracy in parallel studies
- 50% reduction in coding turnaround time
- Handles high-volume coding queues, freeing human coders for complex cases

**Claim Submission & Denial Management:**
- AI agents manage AR follow-up, automate denial workflows, and draft appeals
- Payer outcome data is fed back upstream to reduce systemic denial patterns
- A 100+ bed hospital anesthesia billing team generates 150 claims in minutes with 18% denial rate reduction

**Transparency & Control:**
- Configurable workflow logic, payer-specific rules, and review thresholds
- AI shows rationale behind every action — critical for compliance-conscious healthcare buyers
- Operates within existing EHR/PMS integrations rather than requiring system replacement

The platform's architecture — agents that work alongside humans rather than replacing full teams — is well-suited to healthcare's regulatory and liability environment, where human oversight remains essential.

---

## 4. Business Model

CombineHealth's revenue model is not publicly disclosed in detail. Based on the healthcare RCM software market, the likely structure is:

**SaaS subscription** with potential performance components:
- Per-provider or per-facility licensing
- Possible percentage-of-collections model (0.5-2% of net collected revenue is common in RCM outsourcing, though this is higher-risk for a software company)
- Module-based pricing (eligibility, coding, denials as separate SKUs)

Healthcare RCM software typically commands $50,000-$500,000 per year per facility at mid-market hospitals, with enterprise health system contracts reaching seven figures. The AI workforce positioning (replacing or augmenting FTEs at $50,000-$80,000 per coder per year) creates a clear economic comparison: if Amy replaces or augments even 0.5 FTE per $75K license, the ROI is immediate.

---

## 5. Traction & Metrics

Customer-disclosed outcomes represent the strongest public signal of traction:

- **97% coding accuracy** (parallel study vs. human coders)
- **50% reduction in coding turnaround time**
- **10% denial reduction** for an emergency physician group
- **5x more CDI opportunities** identified vs. traditional workflow
- **85% faster eligibility verification**, **6% fewer eligibility-related denials** (hospital group)
- **32% reduction in billing errors**, **18% reduction in denial rates** (100+ bed hospital anesthesia team)
- **150 claims generated in minutes** (vs. manual processing)

Customer testimonials reference measurable outcomes within weeks of deployment, suggesting rapid time-to-value. The company markets to multiple customer archetypes: CEO of a 30+ year RCM firm, emergency physician groups, and hospital systems — indicating some breadth across the healthcare buyer landscape.

Revenue and ARR figures are not publicly disclosed. With 15 employees and multiple named enterprise deployments, the company is likely in the $1M-$5M ARR range, but this is unverified.

---

## 6. Team

**Sourabh Agrawal (Co-Founder):** 8 years of ML model building and deployment. Co-founded Insane.ai (AI fitness app, seed-funded, 150K+ users, 20+ person team). Prior roles as AI consultant at Bosch (autonomous driving) and quant associate at Goldman Sachs. IIT Bombay (Electrical Engineering). Strong technical and scaling pedigree, though prior experience is in consumer fitness and automotive AI rather than healthcare RCM specifically.

**Shikha Mohanty (Co-Founder):** Venture builder and SaaS investor. Worked with deep tech companies on GTM strategy. GTM and commercial execution focus — a necessary complement to Agrawal's technical depth.

**Team assessment:** The UpTrain pivot is a meaningful data point. The team launched an open-source ML observability tool, gained traction (GitHub presence, YC launch), and then recognized that healthcare RCM offered a better opportunity to monetise their AI infrastructure capabilities. This shows intellectual honesty and speed of iteration — qualities that matter at this stage. The weakness is the absence of a healthcare domain expert (former CMIO, RCM operations leader, or health system CFO) on the founding team. Healthcare sales cycles are long and politically complex; a domain-credentialled co-founder or early hire significantly de-risks enterprise sales.

---

## 7. Competitive Landscape

| Competitor | Positioning | Differentiation vs. CombineHealth |
|---|---|---|
| Nuance (Microsoft) | AI-powered CDI and coding, ambient documentation | Primarily upstream, physician-facing; $19.7B Microsoft acquisition |
| Waystar | Full RCM platform, coding, eligibility, denials | Mature platform, less AI-native, public company scale |
| Olive AI | AI automation for health systems | Restructured/pivoted; validates AI RCM is hard |
| Availity | Payer-provider connectivity, eligibility | Data network play, less workflow automation |
| Infinx / Omega | RCM outsourcing with AI augmentation | Services-heavy, less product-led |
| Cohere Health | Prior authorisation AI | Single workflow (auth); strong in that wedge |

CombineHealth's differentiation: end-to-end agentic automation from eligibility through appeal, with a continuous learning loop from payer responses back into upstream workflows. Most competitors excel at one or two workflow stages; CombineHealth is positioning as the unified AI workforce across the entire cycle.

---

## 8. Go-to-Market Strategy

The initial GTM appears to target mid-market healthcare providers — emergency physician groups, 100+ bed hospitals, and specialty billing companies — where the pain of denial management and coding accuracy is most acute and the sales cycle is shorter than large health system enterprise deals.

Key GTM elements:
- **Outcome-based case studies:** Strong quantified customer stories are the core sales asset in healthcare — trust is built through evidence, not features
- **Integration depth:** EHR/PMS integration as a moat and a qualification filter (customers who have integrated are sticky)
- **Channel partnerships:** Potential for referral relationships with EHR vendors, medical billing associations, or health system GPOs
- **RCM thought leadership:** Educating revenue cycle directors and CFOs on AI workforce economics vs. FTE costs

The pivot from UpTrain (developer-focused) to CombineHealth (healthcare executive-focused) represents a significant GTM mode shift. The team's ability to execute enterprise healthcare sales — with its HIPAA compliance requirements, long evaluation cycles, and multi-stakeholder approvals — is the key operational question.

---

## 9. Technology & Moat

**Payer policy intelligence:** CombineHealth's system internalises payer-specific rules, thresholds, and appeal strategies across hundreds of commercial and government payers. This knowledge base — built from real claim outcomes — is not easily replicated and deepens with each denied/approved claim processed.

**Continuous learning loop:** The feedback architecture (payer outcomes to upstream workflow adjustments) creates a compounding accuracy improvement over time. A new entrant starting fresh lacks this trained payer behaviour library.

**EHR integration depth:** Deep bi-directional integration with major EHR systems (Epic, Cerner, Athena, eClinicalWorks) is technically complex and time-consuming to build — a meaningful barrier to entry.

**HIPAA compliance infrastructure:** Full HIPAA-compliant data handling is a baseline requirement and a procurement qualifier. Having built this correctly from day one is a foundation others cannot shortcut.

**Risk factor:** The underlying AI capabilities (LLM coding, document extraction, denial pattern recognition) are available from frontier model providers. CombineHealth's moat is in the payer policy layer, the integration infrastructure, and the accumulated outcome data — not in the base AI. Competitors with more capital or existing EHR relationships could replicate the product architecture.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Healthcare sales cycle length (12-24 months for health systems) | High | Focus on mid-market / physician groups; faster procurement |
| Coding accuracy liability (wrong code = compliance violation) | High | Transparent AI rationale; human review workflows; audit trails |
| HIPAA / data breach exposure | High | Purpose-built compliance infrastructure |
| Payer policy changes (CMS, commercial payers) | Medium | Continuous monitoring and update architecture |
| UpTrain legacy / founder credibility in healthcare | Medium | Growing case study library; advisory hires |
| Competition from Nuance/Microsoft with distribution advantage | Medium-High | Mid-market wedge; integrated platform vs. single-product |
| Olive AI failure precedent (AI RCM is hard) | Medium | More focused scope; outcome-based evidence |
| Team scaling from 15 to enterprise sales motion | Medium | Experienced GTM hire required |

---

## 11. Investment Thesis & Recommendation

**Thesis:** Healthcare RCM is a $250B annual cost problem where coding errors, denial rates, and manual processing represent direct, measurable revenue leakage for every hospital and physician group in the U.S. CombineHealth's AI workforce approach — agents that improve accuracy, accelerate throughput, and learn from payer outcomes — directly attacks this pain with quantifiable ROI. The customer outcomes disclosed (97% coding accuracy, 50% faster turnaround, 10% denial reduction) are compelling enough to generate repeatable enterprise sales if the GTM motion can be systematised. The team has demonstrated willingness to pivot toward PMF and has the technical depth to build defensible AI infrastructure.

**Recommendation: Invest at Seed / Early Series A.**

The company has moved past concept stage with real enterprise deployments and measurable outcomes. The risk profile is appropriate for a seed/early Series A bet. Key diligence priorities: (1) verify customer ARR and retention data; (2) assess pipeline velocity and sales cycle length; (3) evaluate whether the team is adding a healthcare domain executive to accelerate enterprise sales; (4) confirm payer policy update methodology and system reliability in production.

---

## Founder Questions

1. **UpTrain pivot rationale:** What specific signals from the UpTrain market led you to pivot to healthcare RCM? Were there CombineHealth customers who asked for the pivot, or was it a thesis-driven decision?

2. **Coding accuracy validation:** The 97% coding accuracy claim is central to your value proposition. How was this measured — blind parallel study, claim approval rate, or other methodology? Who conducted the audit?

3. **Revenue and retention:** What is your current ARR, average contract value, and net revenue retention? Have any customers churned, and if so, why?

4. **Sales cycle:** From first conversation to signed contract, what is the average sales cycle length and who are the typical decision-makers (CFO, VP of Revenue Cycle, CMIO)?

5. **Liability framework:** When Amy produces a coding error that results in a claim denial or compliance audit, how is liability apportioned between CombineHealth and the customer? Do you carry errors and omissions insurance?

6. **Payer policy updates:** CMS and commercial payers update coding guidelines and coverage policies continuously. How does your system ingest and validate policy changes, and how quickly do updates propagate to active customer environments?

7. **Healthcare domain expertise:** Do you have advisors or executives on the team with prior experience running RCM departments or working at payers? If not, what is the plan to add this credibility?

8. **EHR integration depth:** Which EHR systems are you fully integrated with today, and what does the typical integration timeline and resource requirement look like for a new customer?

9. **Expansion path:** After mid-market hospitals and physician groups, what is the pathway to larger health systems? Are you building toward a full enterprise platform, or do you expect to specialise in specific RCM workflows?

10. **Market timing:** Several well-funded competitors (Waystar, Nuance/Microsoft) have significant distribution in this space. What is the 24-month window in which CombineHealth needs to establish category leadership before larger players can replicate your AI workforce approach?
