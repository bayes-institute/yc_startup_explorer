# Fuse — Investment Memo

**Batch:** S24 | **Location:** London, UK (serving US market) | **Stage:** Early | **Team Size:** 3
**Founders:** Sho Sugihara (repeat founder, ex-McKinsey healthcare analytics, Cambridge) and Oscar Wilsby (ML PhD Cambridge, ex-McLaren F1/Dyson researcher)
**Category:** AI, Healthcare, Revenue Cycle Management, B2B

---

## 1. Industry Reality and Underlying Pain

Revenue cycle management (RCM) is the financial backbone of US healthcare — and one of its most broken systems. Providers collectively write off an estimated $262 billion in unpaid or underpaid claims annually. The core problem is structural: the US healthcare payment system requires a provider to submit a coded claim to a payer, navigate that payer's proprietary rules, contract terms, and fee schedules, handle denials, post payments, reconcile EOBs and ERAs, and detect underpayments — all across thousands of distinct payer contracts with different terms, carve-outs, and reimbursement tables.

Every step is labor-intensive. Eligibility verification alone requires checking each patient's active coverage before the appointment — a task that can take 10-30 minutes per patient when done manually via individual payer portals. A mid-size medical group (20 physicians, 150-200 patients per day) may spend 30-40% of its non-clinical labor cost on billing and revenue cycle. Underpayment — where a payer pays less than the contracted rate — is pervasive; providers recover only a fraction of underpaid amounts because manually auditing each remittance against complex contracts is impractical at scale.

The problem has worsened due to labor shortages. Billing staff are expensive, difficult to train, and have high turnover. Offshore RCM teams reduce cost but introduce quality and compliance risks. The market has been searching for automation that can match the complexity of the problem.

---

## 2. Why This Problem Deserves a Company Now

**AI can now parse payer complexity at scale.** The combinatorial complexity of payer rules (thousands of coverage policies, authorization requirements, and fee schedule variations by CPT code, modifier, place of service, and patient benefit tier) previously made full automation impossible. LLMs and ML models trained on structured and unstructured payer data can now navigate this complexity in ways that rule-based automation cannot.

**Healthcare PE consolidation has created motivated buyers.** Private equity has consolidated thousands of independent physician practices into medical groups. These PE-backed groups are under margin pressure and actively seeking technology that improves financial performance without adding headcount. They are faster buyers than health systems and more willing to pay for demonstrable ROI.

**Post-COVID labor economics have shifted the calculus.** Billing staff salaries have risen 20-30% since 2020. A solution that automates RCM does not just save time — it saves $60,000-$100,000 per FTE per year. The ROI conversation is now much simpler.

**Change Healthcare's disruption demonstrated the fragility of current infrastructure.** The 2024 cyberattack on Change Healthcare — which processes 15 billion transactions annually — froze provider payments for weeks. This exposed the brittleness of current RCM infrastructure and created demand for more resilient, AI-native alternatives.

---

## 3. What Customers Did Before

Medical groups navigating RCM without Fuse have relied on a patchwork of approaches:

- **Manual portal verification:** Staff log into each payer's individual portal (United, Aetna, BCBS, etc.) to verify eligibility and benefits before each patient visit. With dozens of payers and hundreds of patients, this is hours of daily work per billing coordinator.
- **Clearinghouses (Availity, Change Healthcare/Optum, Waystar):** These aggregate some payer connections but provide transaction infrastructure, not intelligence. They tell you whether a claim was accepted or rejected — not whether the payment matches the contracted rate.
- **RCM outsourcing:** Many groups outsource billing to offshore BPO firms that provide human labor at lower cost but introduce latency, quality variance, and accountability gaps. Underpayment detection is largely abandoned in outsourced models.
- **PM/EHR-native billing modules (Athenahealth, Tebra, AdvancedMD):** Integrated but limited intelligence. Good at claim submission; poor at contract-level reconciliation and underpayment detection.
- **Denial management spreadsheets:** The fallback for everything automation misses. Billing managers manually work denial queues, often abandoning smaller claims.

None of these provide what Fuse claims: a unified intelligence layer connecting insurance verification, claims, ERAs, EOBs, and contract data into a single model that detects underpayments and learns from each patient encounter.

---

## 4. Product Mechanics

Fuse positions as a complete healthcare automation platform across three interconnected layers:

**Insurance Verification (front-end):** CPT-level insurance verification — not just "is this patient covered" but "is this specific service covered for this patient under their specific plan, at what contracted rate, and do we need prior authorization." Fee estimate generation for patients prior to service.

**Claims and Billing (workflow layer):** Automated claims submission and management. The platform connects with ERAs (Electronic Remittance Advice) and EOBs (Explanation of Benefits) to automatically reconcile payments received against claims submitted.

**Revenue Intelligence (analytics layer):** Fuse connects insurance checks, claims, ERAs, EOBs, and contract terms into a unified model. This intelligence layer identifies where payers are paying below contracted rates (underpayment detection), flags patterns in denials, and provides revenue analytics for practice owners, RCM leaders, and CFOs. The system gets smarter with each patient encounter.

The YC launch was framed explicitly around underpayment detection — implying this is where Fuse initially creates the most differentiated value, as it directly shows ROI (money recovered) that justifies adoption.

---

## 5. Key Wedge and Differentiation

**Completeness.** Most RCM tools solve one piece of the workflow — eligibility verification OR claims submission OR denial management. Fuse connects all layers into a unified data model, enabling it to detect patterns that siloed tools miss. An underpayment pattern is only visible when you correlate the contracted rate (contract layer), the service rendered (claim layer), and the payment received (ERA layer) — a connection that requires all three data sources simultaneously.

**CPT-level granularity.** The phrase "CPT-level insurance verification" is technically meaningful and demanding. Most verification tools confirm coverage at the patient/plan level; CPT-level verification confirms coverage and rate for each specific procedure code. This is the level of detail needed to catch underpayments that are invisible to coarser tools.

**Founder domain knowledge.** Sho Sugihara's background at McKinsey on healthcare analytics for NHS and top-10 private insurers gives him a structural understanding of how payers construct contract terms and where underpayment arbitrage opportunities lie. Oscar Wilsby's ML PhD and experience building predictive models that "outperformed incumbents like Experian" on credit data suggests genuine technical depth in building ML models on complex financial data.

---

## 6. Customer Profile

**Primary target:** Medical groups in the US, specifically multi-physician specialty and multi-specialty groups. The company is actively seeking connections to senior executives in medical groups and healthcare PE partners, signaling PE-backed medical groups are the near-term priority customer.

**Ideal profile:**
- 10-100+ physician group
- Mix of commercial payers (creates contract complexity)
- High-volume outpatient services (where CPT-level verification has highest leverage)
- PE-backed or financially sophisticated ownership
- Current RCM done in-house or with offshore BPO (not locked into Athenahealth)

**Decision makers:** CFO, Revenue Cycle Director, COO/CEO of the medical group.

---

## 7. Business Model and Pricing

Not publicly disclosed. Based on market context, the likely model:

- **SaaS subscription** based on physicians on platform and volume (claims processed, verifications run). For a 20-physician group, market comps suggest $3,000-$8,000 per month.
- **Performance-based component:** Given the underpayment recovery use case, a percentage of recovered revenue is a natural pricing lever. If Fuse recovers $200,000 in underpayments for a client, taking 10-20% of recovery is a compelling alignment model.
- **Implementation/setup fee** for enterprise groups requiring EHR integration and payer connection setup.

The market benchmark is large: Waystar (publicly traded) has revenue in the hundreds of millions. The addressable market for a single mid-size medical group in RCM software is $50,000-$500,000 per year. PE-backed medical groups managing multiple locations can be $500,000-$2M+ contracts.

---

## 8. Competitive Landscape

**Clearinghouses (transaction infrastructure):**
Availity, Waystar, Change Healthcare/Optum. These are the pipes — Fuse is not replacing them but sitting on top as an intelligence layer.

**Integrated EHR/billing suites:**
Athenahealth, Tebra, AdvancedMD, eClinicalWorks. Include billing modules but are not intelligence-first. Athenahealth operates a managed billing service and owns the workflow — Fuse likely cannot displace Athenahealth customers without a superior integration.

**Point solutions:**
Experian Health (eligibility), Cohere Health (prior auth automation), Olive AI (pivoted and sold assets), Thoughtful AI (RCM automation). Several AI-native startups have attempted the RCM automation problem.

**Key risk:** The RCM market has seen multiple AI-native startups over the past five years struggle with payer connectivity (getting data out of payer portals reliably), claim to have cracked underpayment but underdeliver on accuracy, and fail to displace incumbents with deep EHR integrations. Fuse will need to demonstrate a different outcome on all three dimensions.

---

## 9. Expansion Path

**Phase 1:** Lead with underpayment detection for medical groups — the highest-ROI, most demonstrable use case. Build payer connectivity and contract parsing as the core technical asset.

**Phase 2:** Expand the automation surface to full eligibility and claims workflow. Land and expand within PE-backed medical group portfolios (one PE fund can unlock 20-50 practices).

**Phase 3:** Move upstream to ambulatory surgery centers and specialty groups (higher average transaction values, more complex payer mix, higher underpayment exposure).

**Phase 4:** Revenue intelligence as a standalone product — CFO-level analytics on payer performance, contract negotiation support based on payment pattern data, benchmarking across the portfolio.

**Phase 5:** International. Founders have NHS and international healthcare backgrounds. The UK and other developed markets with mixed public/private payer systems face analogous complexity.

**Strategic optionality:** The contract intelligence layer Fuse builds — knowing what every major payer pays for every CPT code across thousands of practices — is a proprietary dataset with value beyond automation. It could inform contract negotiation strategy, payer benchmarking products, or serve as a data asset in an acquisition by a clearinghouse or healthcare data company.

---

## 10. What Is Missing from Public Data

- **Revenue / ARR:** No financial metrics disclosed publicly.
- **Customer count and cohort data:** How many medical groups are live? What is the retention rate?
- **Payer connectivity breadth:** How many payers are connected in real time versus requiring manual workarounds? This is the make-or-break technical question.
- **Underpayment recovery rates:** What percentage of underpaid claims does Fuse actually recover? What is the false positive rate?
- **EHR integrations:** Which EHRs is Fuse currently integrated with?
- **Specialty focus:** Which medical specialties does Fuse serve today, and where is accuracy highest?
- **Product vs. services mix:** How much of current revenue comes from manual work behind the scenes versus fully automated platform output?
- **US market presence:** The company is London-based but serves the US market. What is the GTM motion in the US?

---

## 11. Founder Interview Questions

1. Your launch page positioned Fuse around underpayment detection, but the current website describes a complete RCM automation platform — what is the actual core product today, and how did the product scope evolve from launch?

2. Payer connectivity is the hardest technical problem in RCM — some payers have APIs, most do not. How do you currently get real-time eligibility and contract data from payers, and what percentage of your payer coverage relies on screen scraping versus structured data feeds?

3. Walk me through a specific underpayment you identified and recovered for a customer — what was the dollar amount, how did Fuse identify it, and how was the dispute resolved with the payer?

4. Which EHRs are you integrated with today, and how does a medical group that runs Athenahealth's managed billing service fit into your go-to-market?

5. You are London-based targeting a US market. How are you running sales and customer success for US medical groups, and what has been the biggest friction in building a customer base from that geography?

6. Healthcare PE is your target customer segment — have you closed any customers through a PE portfolio relationship, and if so, how did the deal originate?

7. The Change Healthcare cyberattack in 2024 disrupted the entire RCM market. Did that create a meaningful inbound opportunity for Fuse, and if so, what was the conversion rate from that interest?

8. Several AI-native RCM startups have struggled and pivoted in the past three years (Olive AI being the most prominent). What did they get wrong that Fuse is doing differently?

9. If a large clearinghouse like Waystar or Availity decided to build the intelligence layer you are building — and they already have the payer connections and provider relationships — what would make Fuse defensible?

10. Your business is fundamentally about financial reconciliation accuracy — how do you handle situations where your model is wrong, a provider disputes a payer based on your analysis, and the payer turns out to have been correct?
