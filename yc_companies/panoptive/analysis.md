# Panoptive — Investment Memo

**Batch:** S25 | **Stage:** Pre-seed/Seed | **Location:** San Francisco | **Team Size:** 2
**Tagline:** The continuous oversight engine for clinical trials

---

## 1. Executive Summary

Panoptive is building AI-powered decision infrastructure for clinical trial oversight. The platform ingests unstructured monitoring data — site visit reports, electronic data capture (EDC) records — and transforms it into structured findings, documented decisions, and a continuously maintained audit-ready oversight trail. The problem being solved is acute and expensive: clinical trials generate massive amounts of monitoring data across dozens or hundreds of sites, but findings are buried in long reports, systemic issues go undetected until they have compounded, and audit trails are reconstructed under pressure rather than maintained continuously. Panoptive turns reactive oversight into a proactive, continuous process. The founding team brings elite technical credentials (CMU CS, ex-Apple Foundation Model Evaluation tech lead) and domain-relevant AI experience. The market is the $50B+ clinical research industry, where a single major inspection failure can cost a pharma company hundreds of millions of dollars.

---

## 2. Problem & Market Opportunity

### The Problem

Clinical trial oversight — specifically the monitoring of site compliance with protocol, data quality, and subject safety — is a documentation and decision-management nightmare:

**Data fragmentation:** Oversight data is scattered across monitoring visit reports (often 20–50 pages each), EDC systems, trackers, email threads, and spreadsheets. No unified view exists across sites and subjects.

**Buried findings:** Critical deviations and safety findings are buried in dense narrative reports. Clinical research associates (CRAs) and clinical operations teams must manually extract and categorize findings — a process that is slow, inconsistent, and error-prone.

**Systemic issues go undetected:** When findings at individual sites are not aggregated and analyzed, systemic patterns — the same protocol deviation occurring at 15 sites, for example — are invisible until they have already compounded into protocol amendments, retraining, or regulatory action.

**Reactive audit preparation:** When an FDA or EMA inspector arrives, teams are forced to reconstruct the decision trail — what did we know, when did we know it, and what did we do about it? This reconstruction is stressful, exposes gaps, and creates regulatory risk.

**The cost of inspection failure:** A complete response letter (CRL) from FDA costs a pharmaceutical sponsor an average of $100M–$300M in market cap impact and 6–18 months of delay. Major Good Clinical Practice (GCP) inspection findings can result in trial data rejection and complete application failure.

### Market Size

- **Global clinical research outsourcing (CRO) market:** $65B in 2024, growing at 12% CAGR
- **Clinical trial management software (CTMS):** $2.5B market, growing at 10% CAGR
- **eISF/eTMF and compliance software:** $1.5B+ market
- **Addressable buyer:** Pharmaceutical companies (big pharma and biotech), CROs, and academic medical centers running sponsored clinical trials — thousands of organizations globally
- **Willingness to pay:** Very high; the cost of an inspection failure ($100M+) far exceeds any software investment; a product that demonstrably reduces inspection risk commands premium pricing

---

## 3. Product & Technology

Panoptive operates as a structured decision infrastructure layer between raw monitoring data and the humans responsible for clinical trial oversight:

**Input:** Unstructured monitoring visit reports and EDC data (source documents, lab data, adverse event records)

**Processing:** AI (likely LLM-based with domain fine-tuning) extracts and categorizes:
- Protocol deviations and violations
- Safety findings (adverse events, reportable events)
- Data quality issues
- Site-level and systemic patterns across sites and subjects

**Output:** Structured findings with:
- Categorization and severity classification
- Supporting citations from source documents
- Recommended decisions with documented rationale
- Automatically generated audit trail

**Continuous record:** The platform maintains an always-current oversight record — eliminating the "audit prep scramble" by making audit readiness a continuous state rather than a pre-inspection sprint.

**Pilot model:** Panoptive offers a focused pilot on real study data — allowing sponsors to evaluate the platform against their actual monitoring portfolio and see where gaps exist before an inspector does. This is a smart GTM motion: offering to "run an inspection simulation" on their own data creates immediate, visceral value.

**Integration:** The platform appears to integrate with Veeva (the dominant clinical data management and eTMF platform in pharma), which is a critical distribution and trust signal.

**Quantified value:** ~1–2 hours saved per monitoring report, from intake to decision. At 50+ monitoring reports per site per year across a large multi-site trial, this translates to hundreds of CRA hours saved annually.

---

## 4. Business Model

Panoptive's likely revenue model:

- **Per-study or per-program SaaS license:** Clinical trials are discrete programs with defined start and end dates; licensing on a per-study basis aligns with how pharma companies budget for clinical operations
- **Per-site or per-report volume pricing:** Alternative model aligned with monitoring activity volume
- **Enterprise license:** Large CROs and big pharma with portfolio-wide deployments; likely 6-7 figure ACV contracts
- **Implementation/onboarding fees:** Configuring the AI for specific protocol types and data structures

Pricing power is high: the regulatory risk being mitigated ($100M+ inspection failure cost) allows for significant willingness to pay, particularly from the QA and compliance function rather than the IT budget.

---

## 5. Traction & Metrics

- **Pilot program active:** Panoptive explicitly offers "run a focused pilot on your study" — suggesting pilots are in progress with at least some sponsors or CROs
- **Veeva integration:** The presence of the Veeva logo on the website suggests either a formal partnership or active integration with the market-leading clinical data platform — a significant credibility signal
- **Vanta SOC 2 compliance:** Trust page references Vanta (SOC 2 compliance platform), indicating the company has initiated or completed security certification — important for enterprise healthcare sales
- **2-person team:** Very early stage; product appears to be functional given the pilot offering

Key missing metrics: Number of active pilots, paying customer count, ARR, study data volume processed, and specific pharma sponsor or CRO reference customers.

---

## 6. Competitive Landscape

**Existing clinical oversight software:**
- **Veeva Vault CTMS / eTMF** — dominant clinical data management platform; a potential partner (Panoptive integrates with Veeva) as well as a potential acquirer or competitor
- **Medidata (Dassault Systemes)** — enterprise clinical data platform with analytics capabilities; Rave CTMS is widely used
- **Oracle Health Sciences (InForm/Argus)** — legacy clinical data management; very entrenched in large pharma
- **Parexel, ICON, Covance (CROs)** — the large CROs have internal quality oversight systems; potential customers or competitors if they build in-house

**AI-native clinical operations startups:**
- **Saama Technologies** — AI analytics for clinical trials; further along but older architecture
- **Unlearn.AI** — digital twins for clinical trials; different use case
- **Trials.ai / Mendel.ai** — patient matching and trial design; different workflow

**Panoptive differentiation:**
1. Focus specifically on oversight and audit readiness (not trial design, patient recruitment, or data capture)
2. Structured decision output with citations — not just flagging, but generating documented decisions
3. Continuous audit trail generation as a byproduct of normal operations
4. Pilot model that demonstrates value on the customer's own data before purchase

The Veeva integration is the most strategically important competitive element — it positions Panoptive as a layer on top of the dominant data platform rather than a competitor to it.

---

## 7. Team Assessment

**Youssef Kallel (CEO/Founder)**
CS at Carnegie Mellon University, previously a tech lead on the Foundation Model Evaluation team at Apple. This background is directly relevant: Foundation Model Evaluation at Apple involves rigorous, systematic assessment of model outputs for accuracy, safety, and compliance — exactly the skills needed to build AI that must be defensible in regulatory contexts. CMU CS is elite; Apple's FM Eval team is a highly competitive group working on production AI safety. Harj Taggar (YC group partner) is known for backing strong technical founders in B2B infrastructure.

*Note: Only one founder is publicly listed. It is unclear if there is a second co-founder not listed in the public data.*

**Assessment:** Youssef's background in foundation model evaluation — assessing AI outputs for accuracy and safety at scale — is unusually well-suited to building clinical trial oversight AI, where the outputs must be accurate, auditable, and defensible to regulators. The team is very small (2 people) which is a risk, but the technical depth is high. The critical missing profile is clinical operations domain expertise — a CRA or clinical operations leader who can validate that the product is solving the right problems in the right way.

---

## 8. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Regulatory risk — AI-generated findings used in FDA submissions must meet specific evidentiary standards; incorrect AI output could harm patients or compromise a trial | High | Human-first design (AI generates, human reviews and decides); audit trail documents human decision-making |
| Pharma enterprise sales cycle — typical sales cycle to a major pharma sponsor is 12–24 months with extensive security and validation requirements | High | Pilot model accelerates evaluation; Veeva partnership reduces security friction; Vanta SOC 2 compliance |
| Domain expertise gap — building AI for clinical oversight requires deep understanding of ICH E6 GCP guidelines, protocol deviation classification, and FDA inspection expectations | High | Must hire a clinical operations SME (CRA/clinical QA background) as an early key hire |
| Competition from Veeva — Veeva could build this natively or acquire a competitor | Medium | Partnership/integration creates a co-opetition dynamic that reduces near-term risk; acquisition is actually a good outcome |
| Team size — 2 people building a regulated healthcare AI product is extremely thin | High | Must raise and hire aggressively, particularly for clinical domain expertise and enterprise sales |
| AI accuracy — a missed finding or incorrect categorization could expose a sponsor to regulatory risk | High | Human review workflow as mandatory gate; conservative AI calibration prioritizing recall over precision |

---

## 9. Go-to-Market Strategy

Panoptive's GTM is enterprise direct sales with a pilot-led evaluation model:

**Target buyers:**
- Clinical QA and Regulatory Affairs functions at mid-to-large pharma companies
- Clinical operations leadership at top-20 CROs (Covance, PPD, Parexel, ICON)
- Academic medical centers with sponsored trial programs

**Pilot model:**
- "Run a focused pilot on your study" — evaluate the platform on real monitoring data before purchase
- This is a very smart GTM motion for clinical software: the data already exists, the regulatory stakes make evaluation valuable, and a compelling pilot result creates internal champions and budget justification

**Distribution leverage:**
- Veeva ecosystem: being a listed integration partner in the Veeva marketplace would provide significant inbound distribution
- Clinical QA conferences (DIA, ACT) for brand building and buyer access
- CRO partnerships as channel partners (CROs manage monitoring for dozens of sponsor clients)

---

## 10. Financial Projections / Unit Economics

*Note: Panoptive is very early stage. The following is a framework based on clinical software benchmarks.*

**Per-study pricing model:**
- Phase 3 trial (50 sites, 2-year duration): 50 x 12 x 4 monitoring reports/year = 2,400 monitoring reports
- At 1–2 hours saved per report x loaded CRA cost ($100–$150/hour) = $240K–$720K in CRA time saved
- Software pricing at 20–30% of value saved = $48K–$216K per study
- Average ACV assumption: $100K–$200K per active Phase 3 study

**Enterprise customer economics:**
- Large pharma with 10 active Phase 3 studies = $1M–$2M ACV
- 20 enterprise pharma/CRO customers = $20M–$40M ARR at maturity
- Gross margin: 80%+ (primarily AI infrastructure costs, low incremental marginal cost per study)

The economics are very attractive if the sales motion works — the value delivered (risk reduction) is massive relative to software pricing, and the customer base is willing to pay.

---

## 11. Investment Thesis

Panoptive is addressing one of the most expensive and under-automated workflows in the pharmaceutical industry: clinical trial oversight and audit readiness. The problem is structural — not solvable by adding more CRAs — because the bottleneck is the processing, categorization, and decision-documentation of monitoring data at scale. AI is uniquely suited to this task: extracting structured findings from dense narrative reports, aggregating patterns across sites, and generating audit-ready decision trails.

The founding team's profile is unusually well-matched: Foundation Model Evaluation at Apple is exactly the discipline required to build AI that must be accurate, systematic, and defensible in a regulated context. The Veeva integration is strategically smart — it positions Panoptive as additive to, not competitive with, the dominant platform in clinical data management.

The primary risks are team thinness, pharma enterprise sales cycle length, and the need for deep clinical domain expertise on the team. But the upside is substantial: a category-defining product in clinical operations, with pricing power justified by the cost of regulatory failure.

**Key diligence items:** Active pilot count and stage, any signed paying customers, Veeva partnership nature (formal vs. informal integration), Youssef's clinical domain knowledge depth vs. need for domain expert hire, SOC 2 certification status, and specific pharma/CRO reference contacts.

---

## 10 Questions for the Founders

1. How many active pilots are underway, and have any converted to paid contracts? What does your current ARR look like?

2. The Veeva logo is on your website — what is the nature of that relationship? Is this a formal partnership, an active integration, or aspirational? Have Veeva sales reps referred any customers to you?

3. Clinical oversight AI must be accurate and defensible to regulators. Walk us through how you validate AI output accuracy — specifically, how do you measure recall (not missing real findings) vs. precision, and what is your current performance benchmark?

4. Youssef, your background is Foundation Model Evaluation at Apple. How have you developed the clinical domain expertise — ICH E6 GCP, protocol deviation classification, FDA inspection expectations — needed to build a product that clinical QA professionals trust?

5. The pilot model is smart. What does a pilot look like in practice — what data do customers share, how long does evaluation take, and what is your conversion rate from pilot to paid contract so far?

6. Your platform generates AI-recommended decisions, but humans review and approve. Where exactly is the human in the loop, and what documentation does your platform generate to prove that a qualified human made each oversight decision?

7. Clinical enterprise sales cycles are notoriously long (12–24 months). How are you managing cash runway against that sales cycle, and do you have any near-term revenue sources (CRO pilots, academic medical centers) that can generate earlier revenue?

8. What specific regulatory guidance (FDA, EMA, ICH) informs the structure of your audit trail output? Have you had any of your outputs reviewed by a regulatory affairs consultant or former FDA inspector?

9. You are 2 people. Assuming you raise this round, what are the first 3 hires — and does one of them need to be a clinical operations expert (CRA or clinical QA background) before you can credibly sell to clinical QA functions at big pharma?

10. Veeva, Medidata, or Oracle could in principle build this natively or acquire a competitor. How do you think about the acquisition vs. compete scenario, and what do you need to accomplish in the next 18 months to be either an attractive acquisition target at a strong multiple or an independent category leader?
