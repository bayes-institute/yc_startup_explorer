# Investment Memo: Frekil

**Batch:** P25 (Spring 2025)  
**Stage:** Early  
**Sector:** AI / Health Tech / Life Sciences / Biotech  
**Location:** Bengaluru, India  
**Team Size:** 2  
**YC Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

Real World Evidence (RWE) is the critical currency of modern drug development and market access. Payers, regulators, and label expansion teams all demand evidence of how a drug performs outside the controlled conditions of a clinical trial, in real patients with comorbidities, across diverse populations, over long time horizons. But generating RWE is broken. A single study, from hypothesis formation through cohort extraction, statistical analysis plan (SAP) development, execution, and final report, takes 6-18 months and costs hundreds of thousands of dollars. Teams of biostatisticians, epidemiologists, and data engineers manually stitch together fragmented data sources (EHR systems, claims databases, registries) and translate clinical questions into code one laborious step at a time.

This pace is a structural problem. Payers make formulary decisions on fixed schedules. Regulators have post-market safety commitment timelines. Label expansion windows close. Companies that cannot generate evidence fast enough lose market access windows, leave competitive intelligence gaps unfilled, and miss safety signals until they surface through spontaneous reporting (FAERS) where 94% of adverse drug reactions currently go undetected.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2024-2025 the right moment. First, the widespread adoption of OMOP (Observational Medical Outcomes Partnership) Common Data Model has standardized clinical data structures across health systems, enabling software to reason across datasets without bespoke data engineering for each source. Second, code-generating LLMs have reached a level of reliability where statistical code (R, Python, SAS) can be generated, tested, and validated in a sandboxed environment, removing the need for a biostatistician to hand-write every analysis. Third, regulatory bodies (FDA, EMA) have increasingly codified RWE standards and guidance, meaning that AI-generated studies can now target regulatory-grade output specifications rather than ad hoc internal analyses.

Previous software tools (Aetion, TriNetX) required domain experts to configure queries and still took weeks; Frekil's AI agent approach automates the entire 8-stage pipeline end-to-end, aiming for the same quality with minutes-to-days turnaround.

---

## 3. What Customers Did Before

Before Frekil, life sciences companies generating RWE had three options: (1) build an internal RWE team of epidemiologists, biostatisticians, and data engineers (expensive, slow to hire, limited throughput), (2) engage a Contract Research Organization (CRO) or RWE consulting firm (HealthCore, ICON, IQVIA) for 6-18 month multi-hundred-thousand-dollar studies, or (3) use existing RWE platforms like Aetion or TriNetX that accelerated some parts of the workflow but still required manual configuration and domain expertise for each study. None of these options enabled a HEOR team to run a comparative effectiveness study in hours for a payer meeting, or a pharmacovigilance team to run proactive safety surveillance continuously rather than reactively.

---

## 4. Product Mechanics

Frekil implements an 8-stage automated RWE pipeline that mirrors the scientific workflow from hypothesis to publication-ready evidence. The stages are: (1) Literature Review (automated PubMed and regulatory document review to frame the hypothesis in scientific context), (2) Question Clarifier (conversational refinement of the research question and endpoints), (3) Cohort Builder (automated ICD/NDC/CPT code selection and cohort definition against OMOP CDM), (4) Causal DAG Builder (automated construction of directed acyclic graphs to identify confounders and treatment pathways), (5) SAP Generator (statistical analysis plan drafted to regulatory standards), (6) Data Extractor (code generation for cohort extraction from the connected clinical database), (7) SAP Executor (sandboxed code execution of statistical analyses, with the critical architectural constraint that AI generates the code but data never touches the AI), and (8) Report Writer (publication-ready evidence report with full methodology, results, and limitations).

The security architecture is a key differentiator: AI generates the code; the code runs in a sandbox; the patient data never leaves the customer's environment. This is a hard architectural constraint, not a policy, which addresses the primary regulatory and legal concern around patient data in AI systems. The platform is HIPAA-compliant and GDPR-compliant.

Use cases span HEOR and market access, post-market safety surveillance, label expansion, competitive intelligence, trial feasibility, and external control arm generation.
---

## 5. Key Wedge and Differentiation

The primary wedge is the HEOR and market access team at a pharmaceutical company facing a formulary decision window. HEOR studies currently take 6-12 months; payers make decisions on fixed schedules; the cost of missing a window is measured in quarters of delayed or denied formulary placement. Frekil's pitch to HEOR teams is: generate the comparative effectiveness and cost-effectiveness evidence you need in days, not months, before the payer window closes.

The architectural security decision (AI generates code; code runs in sandbox; patient data never touches AI) is not just a compliance checkbox. It is the unlock for enterprise adoption. Health systems and pharma companies with large proprietary datasets have been unable to use cloud AI tools for RWE because of HIPAA constraints and institutional data governance policies. Frekil's architecture resolves this constraint, enabling companies to connect their own clinical databases and run analyses without any data egress.

The self-improving AI engine is a compounding advantage: each study run feeds back into the system's ability to generate better code, select more appropriate statistical methods, and identify common confounders for specific therapeutic areas. Over time, Frekil's models should outperform general-purpose LLMs for RWE tasks by wide margins.

The founding team's combination of IIT Bombay engineering credentials, software experience at Stripe, Amazon, and Marsh & McLennan (Nikhil Tiwari), and systems software depth from Sony Japan (Shivesh Gupta) provides a strong technical foundation. What remains to be validated is domain expertise in epidemiology and regulatory science, which will be critical for enterprise sales.

---

## 6. Customer Profile

Primary customers are HEOR (Health Economics and Outcomes Research) teams at mid-to-large pharmaceutical companies that generate 10-50 RWE studies per year and are time-constrained by formulary and regulatory deadlines. Secondary customers are pharmacovigilance and drug safety teams responsible for post-market safety commitments and continuous adverse event monitoring. Tertiary customers include biotech companies pursuing label expansion or drug repurposing (25-30% success rate vs. 10% for novel compounds), where speed of evidence generation directly impacts ROI. Contract Research Organizations (CROs) and health system research departments are also potential customers or channel partners. The initial focus on a Bengaluru-based team suggests potential early traction with Indian pharma companies (Sun Pharma, Cipla, Dr. Reddy's) alongside global enterprise prospects.

---

## 7. Business Model and Pricing

Publicly available data does not specify pricing. The natural model for this category is enterprise SaaS with per-study pricing or a subscription based on study volume. Comparable platforms (Aetion) operate on enterprise contracts in the $500K-$5M/year range for large pharma clients. Frekil could price at a fraction of CRO rates ($50K-$300K per study from a traditional CRO) to demonstrate clear ROI while capturing significant margin given its automated infrastructure. A tiered model (per-study pricing for initial adoption, subscription for high-volume HEOR teams) would accelerate land-and-expand. Data connectivity fees (one-time integration for each data source: EHR, claims, registry) provide an additional revenue stream and create switching costs once the data pipeline is established.

---

## 8. Competitive Landscape

- **Aetion:** The most direct competitor; purpose-built RWE platform for pharma and regulatory use; strong regulatory credibility (FDA studies); requires domain expertise to configure; does not automate the full pipeline; expensive and slow for individual study turnaround.
- **TriNetX:** Claims and EHR data aggregator with analytics tools; strong on data access but weaker on automated study design and execution; primarily used for feasibility and cohort sizing.
- **IQVIA, ICON, Covance (CROs):** Traditional RWE consulting; gold standard for regulatory submission but 6-18 month timelines and high cost; not software-based.
- **Flatiron Health (now Roche), Komodo Health:** Specialty data and analytics platforms in oncology and specific therapeutic areas; narrow scope; not full-pipeline automation.
- **General AI coding tools applied to data science (GitHub Copilot, Cursor):** Can generate statistical code but have no understanding of epidemiological methods, regulatory standards, or OMOP CDM; not purpose-built for RWE.

Frekil's differentiation is the full-pipeline automation from hypothesis to publication-ready report, with a privacy-preserving architecture that enables it to connect to any customer's proprietary data. No existing competitor offers both end-to-end automation AND works inside the customer's data environment.
---

## 9. Expansion Path

Phase 1: Prove the 8-stage pipeline end-to-end with 2-3 pharma HEOR teams generating regulatory-grade comparative effectiveness studies; establish the benchmark that AI-generated studies are as reproducible and rigorous as manually generated ones. Phase 2: Expand to post-market safety surveillance, which is a higher-urgency, higher-frequency use case (continuous monitoring vs. one-off studies) and commands premium pricing for ongoing subscriptions. Phase 3: Move into clinical trial optimization (external control arms, trial feasibility), which sits adjacent to RWE and has even higher stakes and willingness to pay. Phase 4: Build a connected data layer across multiple health systems and claims databases, becoming the standard platform for cross-database RWE. Phase 5: Regulatory submission services, partnering with regulatory affairs teams to submit Frekil-generated studies directly to FDA and EMA as part of label expansion or post-market safety filings.

---

## 10. What Is Missing from Public Data

- Actual study output quality: Has Frekil's pipeline produced a study that a pharma HEOR team or regulatory body has validated as meeting their standards? The leap from demo-quality output to regulatory-grade evidence is non-trivial.
- Domain expertise: The founders have engineering backgrounds from IIT Bombay and industry (Stripe, Amazon, Sony Japan) but no apparent clinical research, epidemiology, or biostatistics background. Regulatory-grade RWE requires deep domain expertise. Who are their scientific advisors?
- Data connectivity: What EHR systems, claims databases, and registries does Frekil currently support? OMOP CDM is the standard, but the data mapping and connectivity work is substantial and determines which customers can actually use the platform.
- Customer validation: The YC launch title was Scale AI for Medical Scans, suggesting an earlier pivot from medical imaging to RWE. Understanding this pivot and whether there are existing pharma/health system customers in the RWE direction is important.
- Regulatory stance: Has any output from Frekil been submitted to or reviewed by FDA or EMA? The credibility of the platform for regulatory-grade work is the highest-value validation possible.
- The 2-person team size is very lean for the scope of the problem. What is the go-to-market plan for enterprise pharma sales, which typically requires domain-credentialed relationships and long sales cycles?

---

## 11. Founder Interview Questions

1. Walk me through the pivot from Scale AI for Medical Scans to RWE generation. What did you learn from the medical scans direction, and why was RWE the right application for your technical approach?
2. Has any output from Frekil been validated by a pharma HEOR team as meeting their standards for a real study? If so, what was the study, and what was the validation process?
3. The gap between a demo-quality epidemiological analysis and a regulatory-submission-grade study is significant. How are you handling the hardest methodological challenges (immortal time bias, time-varying confounding, propensity score matching, multiple testing corrections) in your automated pipeline?
4. Your security architecture (AI generates code; code runs in sandbox; data never touches AI) is elegant. Walk me through the technical implementation. How does the sandboxed code execution work, and what happens when the generated code has bugs or produces unexpected results?
5. What OMOP CDM data sources (EHR systems, claims databases) do you currently have integration agreements with, and what does the data onboarding process look like for a new customer?
6. The founding team has strong engineering backgrounds but no apparent clinical research or biostatistics credentials. Who are your scientific advisors, and how are you ensuring the epidemiological rigor of the automated pipeline?
7. The YC launch title described this as Scale AI for Medical Scans. Is that product completely discontinued, or does medical imaging analysis remain part of the roadmap?
8. Your primary competition for HEOR teams is CROs with deep regulatory relationships. How are you planning to sell into pharma companies where the HEOR team may prefer the defensibility of a known CRO relationship over a novel AI platform?
9. You are a 2-person team pursuing enterprise pharma sales, which typically requires 6-18 month sales cycles and multiple stakeholder sign-offs. What does your go-to-market look like for the next 12 months?
10. Payers in the US and Europe are demanding increasingly rigorous evidence. What is your strategy for getting Frekil-generated studies accepted by payers (formulary committees) and regulators (FDA, EMA) as valid evidence for market access and label claims?
