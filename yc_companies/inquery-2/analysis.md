# InQuery — VC Investment Memo

**Batch:** YC W24 | **Stage:** Early | **Team:** 4 | **Location:** New York City, NY
**Website:** https://www.inquery.ai | **Category:** Legal/Insurance AI, Document Intelligence

---

## 1. Industry Reality and Underlying Pain

Medical records are the evidentiary spine of insurance claims and medical-legal litigation. A typical bodily injury claim, workers' compensation file, or personal injury lawsuit can involve anywhere from a few hundred to tens of thousands of pages of clinical documentation: physician notes, hospital discharge summaries, radiology reports, billing records, pharmaceutical histories, physical therapy logs, and correspondence from multiple providers spanning years. Carriers, third-party administrators (TPAs), and law firms must read and synthesize all of it before they can price risk, reserve appropriately, negotiate settlement, or litigate.

The industry has historically solved this with human labor. Registered nurses and paralegals employed by medical review companies manually read every page, highlight relevant entries, and write narrative chronologies. This is expensive — independent medical review firms charge $300–$1,000+ per case depending on complexity — slow (turnaround measured in days or weeks), and error-prone. The central failure mode is not that reviewers are incompetent; it is that attention is finite. A paralegal reading her fifteenth 800-page record of the week will miss the single reference to a pre-existing lumbar injury buried in page 612 of an orthopedic note. That missed fact can shift case value by six figures.

The pain extends across the workflow: claims adjusters working high-volume desks (50–100 open files) cannot read every record personally; outside litigation counsel needs to prep for depositions and mediations on compressed timelines; defense teams must cross-reference records against demand letters for inconsistencies. Every participant in this ecosystem has the same structural problem — too many pages, too little time, and consequences that range from reserve leakage to adverse verdicts.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2023–2025 the right moment to attack this problem with AI.

First, large language models have crossed a practical threshold for complex document reasoning. Earlier NLP approaches (keyword extraction, entity recognition, template-based summarization) produced outputs that were too shallow for medical-legal work — they could tell you a document mentioned "lumbar spine" but not whether that reference described a new injury or a prior condition predating the claim. Modern LLMs can reason contextually across long documents, identify contradictions between sources, and surface the absence of expected documentation — the qualitative capabilities medical-legal work actually demands.

Second, the cost curve for AI inference has dropped dramatically, making per-page unit economics viable at insurance claim volumes. A carrier running 100,000 claims annually with average records of 500 pages each would represent 50 million pages — previously prohibitive for AI, now tractable.

Third, HIPAA-compliant infrastructure (secure enclaves, BAA-capable cloud providers, audit logging) has matured to the point where healthcare AI companies can credibly offer enterprise security without building bespoke infrastructure from scratch. This removes the prior compliance moat that protected manual review incumbents.

---

## 3. What Customers Did Before

Before InQuery, the market split into three buckets:

**Manual review vendors:** Companies like Genex Services, Conduent, and MedReview employ nurses and paralegals to read records and produce narrative chronologies. Output quality is variable, turnaround is slow, and cost scales linearly with volume. These vendors have long relationships with large carriers but compete on price and speed in a commoditized market.

**Generic summarization tools:** Early adopters experimented with general-purpose document AI (Adobe Acrobat AI, ChatGPT on uploaded PDFs, early LegalTech players). These tools summarize what a document says but do not reason about what is missing, what conflicts with other records, or what action should follow. They answer the wrong question.

**In-house teams:** Large carriers and law firms built internal review capacity — staff adjusters, senior paralegals, or contracted nurses who develop institutional knowledge. This works for high-stakes cases but is not scalable and creates key-person dependency.

The common failure of all three is the same: they produce summaries of what records contain, not actionable intelligence about what records mean for the claim.

---

## 4. Product Mechanics

InQuery's core product is a medical record review platform with four distinct output types:

**Medical Record Indexing:** Structures incoming records by document type, provider, date, and clinical category. Eliminates the hours spent manually paginating and tabbing physical or digital records.

**Medical Record Summarization:** Produces narrative chronologies that go beyond generic summaries. The system identifies treatment escalation patterns, documents causation timelines, and surfaces the clinical narrative arc of the patient journey relevant to the claim.

**What Is Missing / What Is Inconsistent:** This is the highest-value differentiator. Rather than only synthesizing what is present, InQuery flags documentation gaps (absent records from providers mentioned in referrals, unexplained treatment gaps) and contradictions (records that conflict with claimant statements, bills that do not match clinical notes, work status inconsistencies).

**Demand Review Desk:** Structured action plans that translate record analysis into claim decisions — reserving guidance, settlement negotiation anchors, or litigation prep materials.

All outputs are described as human-reviewed, suggesting a hybrid AI-plus-human workflow rather than fully autonomous output. This is strategically sensible for a regulated, high-stakes domain where errors carry legal exposure.

---

## 5. Key Wedge and Differentiation

InQuery's primary wedge is framing that is directionally correct for its buyers: "claims teams do not need another summary." This is a sharp product insight. The commodity in the market is summarization — what distinguishes InQuery is the diagnostic layer on top: absence detection, contradiction surfacing, and action recommendation.

This maps to how experienced human reviewers actually add value. A seasoned nurse reviewer does not just read records; she notices that a claimant's chiropractor mentioned a referral to an orthopedic surgeon but no orthopedic records appear in the file, and flags this as a material gap. InQuery is attempting to productize this expertise.

A second differentiation dimension is HIPAA compliance from day one. Medical-legal AI is a compliance-sensitive environment; a vendor that cannot execute a Business Associate Agreement or demonstrate audit-trail controls is a non-starter for insurance carriers. InQuery's explicit HIPAA positioning removes an adoption barrier that would otherwise require months of procurement review.

The third differentiator is domain specificity. General-purpose document AI does not understand clinical coding hierarchies, medical billing formats (ICD/CPT), or the legal significance of particular diagnostic terminology. A tool trained and prompted specifically for medical-legal contexts will outperform a general tool on precision even if the underlying model is equivalent.

---

## 6. Customer Profile

**Primary buyer — Insurance carriers and TPAs:** Claims directors and medical management teams at property and casualty carriers, workers' compensation insurers, and self-insured employers. Procurement is typically at the claims operations or medical management director level. Decision drivers: throughput (files per adjuster), reserve accuracy, and settlement outcomes. Budget comes from claims operating expense — a category under heavy cost pressure at most carriers.

**Secondary buyer — Law firms:** Defense counsel at insurance defense firms and plaintiff personal injury practices. For plaintiff firms, InQuery speeds intake triage and demand letter drafting. For defense firms, it accelerates deposition prep and motion practice. Procurement is typically at the managing partner or litigation director level; billing typically shifts to client matter files.

**Tertiary — Third-party litigation finance and mass tort:** As litigation finance matures, funders need rapid due diligence on medical causation across large portfolios of claims. InQuery's structured output maps well to this use case.

The ideal early customer is a mid-size TPA or regional carrier (100–500 employees) processing high volumes of soft-tissue bodily injury claims — enough volume to demonstrate ROI quickly but not so large that a lengthy enterprise procurement cycle is required.

---

## 7. Business Model and Pricing

Public pricing is not disclosed. Likely models in this space:

**Per-review pricing:** Charge per case or per document set reviewed. Aligns directly with incumbent (manual review firm) pricing, making ROI calculation easy for buyers. Typical manual review firms charge $300–$1,000 per case; InQuery could undercut meaningfully while maintaining strong margins.

**Volume SaaS:** Monthly or annual subscription tiered by case volume processed. More predictable revenue, incentivizes customer growth, and creates switching costs as workflows are integrated.

**Hybrid:** Base platform fee plus per-case variable component. Common in document AI for regulated industries.

The human-review component in the workflow suggests InQuery may currently operate as a managed service with AI acceleration rather than pure software — meaning gross margins are likely lower than pure SaaS in early stages, with a roadmap toward increasing automation and improving margins as models improve.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Gradient AI:** Enterprise AI for insurance underwriting and claims. Focused more on predictive risk scoring than document review.
- **Veritone:** AI platform with medical record review products for workers' comp specifically.
- **EvenUp:** AI-powered demand letter generation for plaintiff personal injury attorneys — the closest direct analog, raised $135M+ validating this market. Currently plaintiff-focused, which creates a structural conflict preventing them from credibly serving the defense/carrier side.

**Indirect competitors:**
- Traditional medical review companies (Genex, Conduent, MedReview) — incumbents with carrier relationships but no AI moat.
- General-purpose legal AI (Harvey, Casetext) — broad legal tooling without medical-legal specialization.

**Key competitive risk:** EvenUp and similar well-funded players could expand from plaintiff-side demand generation into the defense/carrier space, which is InQuery's core beachhead. InQuery's advantage is being carrier/defense-native and HIPAA-compliant from inception.

---

## 9. Expansion Path

**Near-term (0–18 months):** Deepen penetration in bodily injury and workers' compensation claims for carriers and TPAs. Add integrations with major claims management systems (Guidewire, Duck Creek) to reduce friction and create switching costs.

**Medium-term (18–36 months):** Expand to adjacent claim types: long-term disability, life insurance contestability reviews, medical malpractice. Each has the same structural problem (large record volumes, high-stakes decisions) and similar regulatory environment.

**Longer-term (3–5 years):** Move up the value chain toward predictive analytics — using longitudinal claim data to predict settlement ranges, identify fraud indicators, or optimize reserve recommendations. The structured data InQuery generates across thousands of cases becomes a proprietary dataset that can train predictive models.

**Geographic expansion:** The medical-legal market is largely US-centric, but workers' compensation and personal injury frameworks exist in Canada, Australia, and the UK with similar record-review workflows.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No ARR, MRR, or customer count disclosed publicly. YC W24 cohort suggests pre-revenue or very early revenue at time of application.
- **Gross margin:** The labor/AI cost split within the human-review component is unknown. This is the central question for long-term business attractiveness.
- **Accuracy benchmarks:** What is the false negative rate on material fact detection (missing records, contradictions)? How does it compare to experienced human reviewers?
- **Named customers:** No paying customer names are disclosed; unclear whether relationships are pilots or production deployments.
- **Regulatory exposure:** Whether InQuery outputs constitute medical opinions or legal advice, and the associated liability framework, is not addressed publicly.
- **Model architecture:** Proprietary fine-tuned models vs. prompted general models matters for defensibility.
- **Human reviewer credentials:** Who performs the human-review step and at what throughput per reviewer?

---

## 11. Founder Interview Questions

1. What is your current ARR and month-over-month growth rate, and how many distinct paying customers do you have across carriers, TPAs, and law firms?

2. Walk me through the human review component of your workflow — who are the reviewers, what credentials do they hold, and what is your cost per case today versus your target cost per case at scale?

3. EvenUp has raised over $135M building AI for plaintiff-side medical record demand letters. What is your view of their trajectory into the defense/carrier market, and what is your defensible moat if they enter your space?

4. When your system flags a "missing record" or "inconsistency," what is the false positive rate, and how do you validate accuracy against ground truth established by experienced human reviewers?

5. How are you handling the liability question — if a case outcome is adversely affected because InQuery missed a critical medical fact, what is the contractual and legal exposure, and how do you structure your agreements to address this?

6. What does your Guidewire or Duck Creek integration story look like, and are any carrier IT organizations actively piloting an integrated workflow today?

7. Your two founders have Stanford CS and quantitative finance backgrounds — strong for building the AI core. How are you building domain credibility with medical directors and chief claims officers who are your actual economic buyers?

8. What is your current payback period on customer acquisition cost, and what does the renewal and expansion motion look like — do customers increase volume over time, or is this a fixed-scope engagement?

9. The manual review market (Genex, Conduent) has deep incumbent relationships with carriers. What is your go-to-market motion — are you displacing incumbents, supplementing them, or entering through a new budget line?

10. What is the three-year product vision beyond summarization — do you see InQuery becoming a claims decisioning system, a fraud detection tool, or a broader data platform, and what customer evidence supports that direction?
