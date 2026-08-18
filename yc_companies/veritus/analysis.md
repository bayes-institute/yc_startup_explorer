# Investment Memo: Veritus

**Batch:** S25 | **Stage:** Seed | **Sector:** Fintech / AI / Lending | **Location:** San Francisco, CA | **Team Size:** 10

---

## 1. Company Overview

Veritus is an omni-channel AI agent platform purpose-built for the consumer lending industry, covering loan origination, servicing, and collections. Its agents conduct inbound and outbound voice calls, send SMS follow-ups, and engage borrowers across channels, negotiating repayment plans, answering income documentation questions, and driving loan funnel conversion with zero human involvement. Veritus differentiates itself from horizontal AI voice platforms by embedding deep regulatory compliance (TCPA, FDCPA, FCRA, HIPAA, UDAAP, ECOA, TILA, GLBA) and vertical domain knowledge directly into its agents. The company is SOC 2 Type II and ISO 27001 certified and provides 100% automated QA coverage on every call.

---

## 2. Problem and Market Opportunity

Consumer lending has two interlocked operational crises: conversion leakage in loan origination funnels and structural capacity gaps in collections.

On the origination side, most approved borrowers never fund their loans. Marketing dollars are spent acquiring qualified leads who stall between rate check and funded loan -- typically at income documentation and identity verification. Timely, knowledgeable outreach is the deciding factor, but maintaining the staffing required to run best-in-class outreach is expensive and operationally intensive.

On the collections side, agencies and servicers lose significant revenue to structural gaps: calls going to voicemail after hours, payment link drop-off, and limited agent capacity. The US consumer debt market sits at roughly $18 trillion, and the third-party collections industry generates approximately $12 billion in annual revenue. Even modest improvements in contact and resolution rates represent enormous economic value.

Horizontal AI voice platforms exist but require lenders to build compliance frameworks and domain knowledge themselves -- an expensive, time-consuming process that introduces regulatory risk. Veritus targets the delta between what a general-purpose platform provides and what a compliant, production-ready lending agent requires.

---

## 3. Solution and Product

Veritus deploys named AI agents tailored to specific lender workflows. Two live case studies from 2026 illustrate the architecture:

**Sofia (Splash Financial):** Outbound post-qualification agent. Calls borrowers who pre-qualified but have not completed their application. Handles identity verification before any account discussion, answers complex income documentation questions (self-employment, multiple income sources, retirement, military), guides borrowers through document upload, recognizes hesitation and offers callbacks, and escalates on request. Launched March 2026.

**Linda (AWA -- Adler Wallach Associates):** Inbound collections agent running 24/7. Handles two-step KYC for callers not on file, pulls live account data from InterProse in real time, negotiates partial interest waivers, processes PCI-compliant card payments directly on the call, and escalates genuine hardship cases with appropriate sensitivity.

The compliance engine ships with state-by-state calling rules, real-time conversation guardrails, and monthly case-law review. Automated QA evaluates every call -- human and AI alike -- giving clients full compliance team visibility.

---

## 4. Business Model and Monetization

Veritus monetizes through platform access fees and usage-based pricing (per minute or per conversation). Given the clear ROI linkage to loan funnel conversion and collections recovery rates, a performance-based component tied to incremental revenue recovered is a natural upsell. The collections vertical lends itself to contingency-style arrangements that align incentives directly with client outcomes.

Integration setup and compliance customization represent professional services revenue at deployment. As agents are deployed across more lenders and servicers, the platform develops compounding domain knowledge that deepens the moat and increases switching costs over time.

---

## 5. Traction and Validation

Traction is early but high-quality, with two published case studies from production deployments in Q2 2026:

**Splash Financial (April-June 2026):**
- Sofia converted post-qualification applicants 20%+ above the human baseline
- Achieved 74% containment against a 70% target
- Operated at a disadvantage (24-hour data lag, fewer contact attempts) yet still outperformed
- Complaints attributable to Sofia: zero
- Won competitive evaluation over multiple horizontal AI vendors

**AWA / Adler Wallach Associates:**
- 25% of total collected dollars now come from after-hours calls (previously routed to voicemail)
- 67% of customers pay directly on the call -- no link or follow-up required
- 1 in 5 fully-handled calls results in a payment
- 71% containment rate across business hours and after hours
- Owner Keri Collins: "Linda closes accounts. She negotiates smarter than some of our best agents on interest waivers."

Three open job postings suggest active team scaling.

---

## 6. Team Assessment

**Joshua March (CEO):** Serial founder with two exits -- Conversocial (enterprise SaaS for social customer service, acquired by Verint, NASDAQ: VRNT) and co-founder/CEO of a16z-backed SCiFi Foods. Author of "Message Me," a book on the future of customer service. This combination of enterprise SaaS execution, consumer AI experience, and deep customer service domain knowledge maps directly to Veritus. The prior exit to Verint -- a leader in compliance and contact center intelligence -- gives the company a credibility signal with enterprise lending compliance teams.

**David Schlesinger (Co-founder):** 10+ years in startups including Divvy Homes (raised $200M+) and Cloudflare (NASDAQ: NET). Operational depth in high-growth, regulated environments.

**Joseph Stein (Co-founder):** 10+ years in startups, including one acquired by Fitbit (subsequently acquired by Google). Technical and product execution pedigree.

The founding team covers CEO/founder experience, engineering and operations depth, and product execution -- a well-rounded composition for a regulated vertical SaaS company.

---

## 7. Competitive Landscape

**Horizontal AI voice platforms (Bland AI, Vapi, Retell AI, ElevenLabs):** Broad toolkits requiring clients to build compliance frameworks, domain training, and QA infrastructure in-house. Veritus wins on time-to-compliance and domain knowledge depth.

**Traditional IVR / contact center vendors (NICE, Genesys, Five9):** Legacy infrastructure with slow AI adoption, high implementation costs, and no collections-specific intelligence.

**Vertical collections software (Indebted, Eltropy):** Some AI features added, but primarily workflow software rather than autonomous agent deployment.

**In-house build by large servicers:** Compelling build-vs-buy argument favors Veritus given the compliance infrastructure, monthly case-law review, and QA layer required.

The differentiated position is vertical depth plus regulatory completeness -- a moat that takes years to replicate and compounds with each production deployment.

---

## 8. Risks and Mitigants

**Regulatory risk:** Consumer lending and collections are among the most heavily regulated areas for AI deployment. TCPA statutory damages and FDCPA compliance are existential for collections clients.
*Mitigant:* Compliance infrastructure is a core product feature -- SOC 2 Type II, ISO 27001, 100% QA coverage, monthly case-law review, real-time guardrails, and mandatory AI self-identification on every call.

**AI liability and hallucination risk:** An agent providing incorrect loan terms or compliance disclosures creates legal and reputational exposure for clients.
*Mitigant:* Agents operate from client-approved scripts and disclosures. Guardrails enforce compliance on every call. The platform does not make credit decisions.

**Enterprise sales cycle length:** Lending compliance teams extend procurement timelines significantly.
*Mitigant:* Published case studies with production results de-risk evaluations. Pilot deployments with contained scope reduce initial friction.

**LLM infrastructure dependency:** Underlying model providers are third-party.
*Mitigant:* Domain knowledge, compliance engine, and QA infrastructure are the core IP, not the underlying model.

**Early-stage team concentration:** 10 employees with key person risk across three founders.
*Mitigant:* Three active job postings signal intentional scaling. YC S25 batch provides network and support.

---

## 9. Investment Thesis

Veritus is building the compliance-native AI agent platform for consumer lending at precisely the right moment. Voice AI has reached production quality. Consumer lenders face structural pressure to reduce cost-to-serve. Regulatory complexity in this vertical is a genuine moat -- it takes years to build correctly and creates durable switching costs once embedded in client workflows.

The founding team is unusually well-suited: a serial founder with a direct exit to the leading compliance and contact center intelligence vendor (Verint), a co-founder with high-growth fintech operating experience, and a product builder with an exit track record. Two live production case studies show measurable results -- a significant de-risking signal at seed stage.

If Veritus can expand from initial lender and agency customers to a full lending lifecycle platform, the revenue opportunity scales with the $18 trillion consumer lending market. The compliance infrastructure and domain knowledge compound with every new deployment.

---

## 10. Key Metrics to Track

- Number of paying clients (lenders, servicers, collections agencies)
- MRR / ARR and quarter-over-quarter growth rate
- Revenue per client and expansion ARR (cross-sell across origination, servicing, collections)
- Containment rate by deployment (benchmark: 70%+)
- Recovery rate improvement vs. client baseline for collections deployments
- Conversion rate improvement vs. client baseline for origination deployments
- Monthly call volume (proxy for platform scale and usage-based revenue)
- Compliance incident rate (TCPA / FDCPA violations or regulatory complaints)
- CAC and sales cycle length (first contact to signed contract)
- Net revenue retention (NRR)

---

## 11. Verdict and Recommendation

**Recommendation: Strong Interest -- Priority Diligence for Seed**

Veritus presents the rare combination of a compliance-by-design product, a founder with a directly relevant enterprise exit, and early production evidence of measurable client outcomes. The consumer lending AI agent market is large, underserved by horizontal platforms, and defensible through regulatory depth. Key diligence items are ARR and pipeline depth, pricing structure and gross margins, and go-to-market velocity. Veritus warrants priority consideration for a seed investment.

---

## 10 Founder Questions

1. What is current ARR or MRR, and how many paying customers are live in production today beyond Splash Financial and AWA?

2. How is Veritus priced -- flat SaaS, per-minute or per-conversation usage, performance-based on recoveries, or a hybrid? What does a typical contract value look like at full deployment?

3. How long does the average enterprise sales cycle take from first contact to signed agreement, and what is the primary friction point -- compliance review, procurement, or technical integration?

4. What is the gross margin profile? Specifically, what are LLM and TTS infrastructure costs as a percentage of revenue at current scale, and how does that evolve with volume?

5. How does Veritus stay current with regulatory changes -- CFPB rulemaking, FCC TCPA updates, state-specific calling rules? Is the monthly case-law review process systematized and who leads it?

6. What does the product roadmap look like beyond voice -- how does the omni-channel vision (SMS, chat, email) expand the addressable use case per customer?

7. Have you encountered any compliance incidents or near-misses in production? If so, how were they caught, resolved, and what process change resulted?

8. What is the competitive win rate against horizontal AI voice platforms in active evaluations, and what is the most common objection in losses?

9. How are you approaching the debt buyer segment, which differs economically from third-party agencies and bank servicers?

10. What milestones in ARR, client count, or product capability define your Series A raise, and what is the anticipated timing?
