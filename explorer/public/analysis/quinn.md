# Quinn — Investment Memo

**Batch:** S22 (Summer 2022) | **Stage:** Seed-to-Series A range (4 years post-YC) | **Team:** 4 | **Location:** San Francisco, CA
**Tagline:** The AI that delivers pharma R&D decisions in days, not months

---

## 1. Industry Reality and Underlying Pain

Pharmaceutical R&D is one of the highest-stakes, highest-cost decision-making environments that exists. A single drug development program can cost $1-3 billion and span 10-15 years. Along the way, program teams face a recurring set of questions that determine whether billions of dollars are wisely or wastefully deployed: Which indication should we pursue first? Does this target's biology hold up against the latest evidence? Which patient subgroup is most likely to respond? How should we design the trial?

These decisions are not made with insufficient information — the opposite is true. The scientific literature is vast. Clinical trial registries contain thousands of trials. Competitive intelligence exists in SEC filings, conference presentations, patents, and published protocols. Genomic, proteomic, and multi-omics datasets are publicly available in repositories like GEO, ClinVar, and TCGA. The problem is not data scarcity; it is data synthesis at speed.

A program team preparing for a governance committee meeting typically needs weeks to months to do the scientific literature review, competitive landscape scan, and evidence synthesis that goes into a defensible recommendation. That synthesis is done by people: scientists, medical affairs professionals, competitive intelligence analysts, strategy consultants. The process is slow, expensive, opinionated by whoever is doing it, and inconsistent across programs. A team working on a rare disease might spend three months assembling evidence that a team working on oncology would have assembled in two weeks because they happened to have a deeper in-house expert. The quality of the decision correlates with the quality of the people doing the synthesis — not necessarily with the quality of the evidence available.

Quinn's founding observation, articulated directly by the CEO, is that billion-dollar R&D decisions are being made on intuition and slide decks instead of computational evidence. That is the pain.

---

## 2. Why This Problem Deserves a Company Now

The convergence of three specific developments made 2022 the right moment:

First, large language models reached the capability threshold for coherent synthesis of scientific literature at scale. Earlier NLP tools could extract entities and relationships from papers but could not synthesize a reasoned argument across hundreds of papers with conflicting evidence and nuanced clinical context. The generation of models that emerged in 2022-2023 could, with appropriate prompting and retrieval infrastructure, produce scientifically coherent, structured assessments that a scientist could meaningfully evaluate.

Second, multi-omics data accessibility improved dramatically. Repositories like GEO, TCGA, GTEx, UK Biobank, and gnomAD became more accessible through standardized APIs and cloud-based data platforms. The ability to query expression data, genetic association data, and clinical outcomes data programmatically — rather than through manual download and analysis — made computational evidence generation feasible at the pace pharmaceutical decisions require.

Third, the pharma industry's competitive dynamics are accelerating. The number of programs in development across the industry has grown; the number of companies capable of developing drugs has expanded due to biotech funding; and the competitive landscape for any given target or indication is now more crowded and faster-moving. A company that takes three months to decide which indication to pursue may find the best indication claimed by a competitor who decided in three weeks.

Quinn's time-to-answer (4-5 days in documented case studies) is not just a convenience — it is a competitive advantage for drug development programs operating in fast-moving therapeutic areas.

---

## 3. What Customers Did Before

Pharma program teams historically addressed the evidence synthesis problem through several mechanisms, each with significant limitations:

- **Internal scientific staff:** PhD-level scientists and medical directors who do literature reviews and evidence synthesis as part of their job. Expensive, in short supply, and creates key-person dependencies. A program with a specific disease biology may not have an internal expert in that exact biology. Scientists doing literature synthesis are not doing drug development — there is an opportunity cost.
- **Management consulting firms (McKinsey, Boston Consulting Group, ZS Associates, IQVIA):** Provide structured evidence synthesis and competitive landscape reports. Typical delivery timelines of 8-16 weeks; costs of $500K-2M for a comprehensive report. High variance in scientific quality depending on the team assigned. Does not integrate primary data analysis with literature synthesis.
- **Scientific CROs (Evidera, Covance, PPD):** Provide systematic literature reviews, health economics modeling, and evidence synthesis services. Similar timeline and cost to consulting, with deeper scientific rigor but even less speed.
- **Competitive intelligence subscriptions (Citeline, Evaluate, GlobalData):** Database tools that provide structured competitive landscape data, pipeline reports, and news monitoring. Good for awareness but not for synthesizing a reasoned scientific argument about a specific program question.
- **Internal research databases and knowledge management tools:** Most large pharma companies have some form of internal scientific knowledge management (Veeva Vault, Spotfire, internal wikis) that stores prior analysis but does not generate new synthesis.

None of these approaches deliver a defensible, program-specific answer to a hard scientific question in under a week.

---

## 4. Product Mechanics

Quinn operates as an AI scientist-for-hire that delivers structured, defensible scientific deliverables for specific program questions:

**Engagement model (three-step):**
1. **Scoping call:** The client's program team describes the drug asset and the specific question. Quinn scopes the deliverable and agrees on what a useful, actionable answer looks like.
2. **Analysis:** Quinn synthesizes biological, clinical, and competitive evidence from publicly available and client-provided sources. The analysis involves multi-omics data integration, systematic literature review, competitive intelligence aggregation, and clinical trial data analysis, executed computationally with scientific interpretation.
3. **Delivery:** A structured deliverable — not a landscape scan or a slide deck, but a specific answer with documented rationale — is delivered in days. The deliverable maps directly to a decision the team is making.

**Deliverable types:**
- **Indication prioritization:** A ranked shortlist of candidate indications scored across biological plausibility, competitive landscape, and clinical feasibility, with documented rationale for every inclusion and exclusion.
- **Target and modality assessment:** Independent assessment of druggability, tractability, freedom-to-operate, mechanism, and competitive position.
- **Biomarker and patient selection:** Patient subgroups most likely to respond, identified from genomic, proteomic, and clinical evidence, with implementable selection logic.
- **Clinical trial design:** Adaptive design, endpoint strategy, sample size, and comparator rationale grounded in the program's specific evidence base.

**Documented case evidence:**
- Indication prioritization for a novel biologic delivered in 5 days; three indications advanced at governance.
- Target validation for a Phase II commitment delivered in 4 days; target held up and a previously unreported biomarker was identified.
- Biomarker strategy for a protocol lock delivered in 3 days; selection rules went directly into the filing strategy.

The case study logos visible on the website reference Cartherics, Genexine, Chugai, Q Bio, DEBRA, UC Irvine, and Stanford University as apparent clients or collaborators — a mix of commercial pharma, biotech, academic medical centers, and patient advocacy organizations.

---

## 5. Key Wedge and Differentiation

Quinn's primary wedge is speed combined with scientific defensibility. This is a genuinely hard combination to achieve. Fast answers in drug development are easy to produce — any consultant or scientist can generate an opinion in a week. The question is whether that answer is defensible at a governance committee meeting populated by experienced scientists and executives who will probe its assumptions.

The defensibility comes from structured, documented rationale. Each deliverable includes explicit reasoning for every inclusion and exclusion — not just the conclusion. This matters in pharma governance because the question of how a recommendation was reached is always asked, and the answer needs to cite specific evidence, not general expert opinion.

The founder's background is directly load-bearing here. Daniel Gomari is a Stanford postdoc with a PhD in Computational Biology, with published work on ML for drug repurposing across cancer and metabolic disease and multi-omics studies on aging. He built Quinn having watched the pharma industry from inside — as a researcher whose work was relevant to drug development decisions but whose evidence was not reaching decision-makers at the speed those decisions required. This is not a software founder who discovered a pharma problem; it is a pharma researcher who built a software company to solve a problem he lived.

The client list — including Chugai, a Roche subsidiary and one of the world's top 20 pharma companies — suggests the product has passed scientific scrutiny from sophisticated buyers, which is the most important validation signal for this market.

---

## 6. Customer Profile

Three distinct buyer profiles are addressable:

- **Biotech program teams:** Small to mid-size biotechs (50-500 employees) with one to five drug programs, where R&D leadership makes indication and target decisions frequently and does not have deep in-house scientific synthesis capacity for every decision. These buyers value speed and defensibility equally.
- **Pharma R&D groups at larger companies:** Business development and portfolio strategy groups at large pharma companies (Chugai, Pfizer, Roche, Novartis) who need rapid evidence synthesis for M&A target evaluation, licensing decisions, and program prioritization at governance. These buyers have internal capacity but cannot scale it to every decision.
- **Academic medical centers and research institutions:** Groups like UC Irvine, Stanford, and DEBRA (a patient advocacy organization) that are developing programs with less R&D infrastructure than commercial pharma. These buyers benefit from access to a computational synthesis capability they could not otherwise afford.

The buyer within each organization is typically a Chief Scientific Officer, VP of R&D, or Medical Director — a senior scientific leader with budget authority and governance accountability.

---

## 7. Business Model and Pricing

No public pricing is available. The most natural model for project-based scientific deliverables is:

- **Per-engagement pricing:** Each question-and-deliverable is priced as a discrete engagement, analogous to a consulting project. Given typical consulting benchmarks ($500K-2M for comparable work over 2-4 months), Quinn delivering the same output in 5 days could command $50K-200K per engagement with significant margin advantage.
- **Retainer or subscription:** Pharma companies with ongoing decision-making needs could pay a monthly retainer for a defined number of engagements or queries, shifting the relationship from project to partnership.
- **Enterprise license:** Larger pharma companies with multiple programs could pay an annual license for unlimited or volume-based access to Quinn's analysis capability.

The economics of a small team (4 people) running what amounts to a high-margin professional services business augmented by AI are favorable if the AI is doing the majority of the analytical work. The constraint on growth is not headcount — it is the ability to scope engagements, ensure scientific quality control, and deliver on the promised timeline.

---

## 8. Competitive Landscape

Quinn operates in a market that is beginning to receive significant attention:

- **Traditional pharma consulting (McKinsey, Bain, ZS Associates, IQVIA):** Slow, expensive, and hard to differentiate scientifically. These firms are adding AI capabilities but remain fundamentally people-intensive.
- **Scientific AI startups targeting drug discovery (Recursion, Exscientia, Insilico Medicine):** Focused on target identification and molecule generation, not on the program strategy and evidence synthesis layer. Adjacent, not direct competitors.
- **Competitive intelligence platforms (Citeline, Evaluate, Clarivate):** Data aggregation tools, not synthesis. Useful inputs to Quinn's process, not competitors.
- **Emerging AI strategy tools (BenchSci for evidence synthesis, Elicit for literature review):** Narrower in scope — BenchSci focuses on preclinical data; Elicit is a general literature review tool. Neither delivers the multi-modal, program-specific, decision-ready outputs Quinn claims to provide.
- **Custom AI implementations at large pharma:** Companies like Pfizer, Roche, and AstraZeneca are building internal AI capabilities for evidence synthesis. If they succeed, Quinn's market shrinks to biotech and mid-tier pharma.

The biggest risk is that a well-funded AI-for-drug-discovery company expands upstack into program strategy, or that a pharma consulting firm acquires AI capability and adds speed to their existing client relationships.

---

## 9. Expansion Path

- **Near-term:** Deepen engagement frequency with existing clients. A biotech with five programs should be a repeat customer for every major decision gate; a large pharma company should be a portfolio-level relationship, not a one-off project.
- **Medium-term:** Build subscription relationships with biotech companies that have predictable decision cadences (annual indication reviews, quarterly portfolio reviews) and with pharma BD groups that evaluate external assets continuously.
- **Long-term:** Expand the deliverable scope to cover clinical execution decisions (protocol amendments, interim analysis strategies, regulatory submission support) in addition to pre-Phase I program strategy. The further into the clinical phase Quinn can extend, the higher the value of each engagement and the deeper the customer relationship becomes.
- **Platform expansion:** The underlying technology — multi-omics data integration, literature synthesis, competitive intelligence aggregation, and structured reasoning — could be offered as a platform for pharma companies to run their own queries, with Quinn providing the analytical infrastructure and scientific quality layer. This shifts the business model from services to software and dramatically expands the addressable market.

---

## 10. What Is Missing from Public Data

Several critical questions are unresolved:

- The team page and case studies page returned 404 errors — Quinn appears to be in a product or marketing transition. Understanding the current state of the team (who is the fourth member beyond the founder?) and the case study portfolio would clarify traction.
- What is the current revenue run rate and how many distinct customer organizations have paid for engagements? The reference clients visible in the logo area (Cartherics, Genexine, Chugai, Q Bio, DEBRA, UC Irvine, Stanford) suggest meaningful traction, but the terms of those engagements are unknown.
- How does Quinn ensure scientific accuracy and handle cases where the available evidence is ambiguous, conflicting, or insufficient to support a confident answer? The quality control process for AI-generated scientific deliverables is the most important question for a scientific audience.
- The pivot from the earlier YC launch focused on metabolomics and lifespan extension (iollo) to Quinn represents a significant strategic shift. Understanding what was learned from iollo and why pharma R&D strategy was chosen as the focus would clarify the founder's conviction.
- What is the regulatory posture — specifically, has any Quinn deliverable been used in an IND submission or NDA filing? If so, that dramatically changes the regulatory surface of the business.

---

## 11. Founder Interview Questions

1. The YC launch history shows an earlier company called iollo focused on metabolomics and longevity. Walk me through that experience and the decision to pivot to Quinn — what did iollo teach you, and how did that inform the specific focus on pharma R&D program strategy?

2. You describe delivering scientifically defensible answers in 4-5 days. Walk me through exactly how a target validation engagement works — what data sources are queried, how contradictory evidence is handled, and what the quality control process looks like before delivery.

3. Chugai (a Roche subsidiary) appears in your client references. How did you win that relationship, what was the engagement, and have they come back for additional work?

4. What is your current revenue run rate and how many distinct organizations have paid for engagements? Are any of them on a retainer or subscription basis?

5. Your website indicates the team is four people. Who are the four, and what does the non-founder team look like? What roles are you hiring for next?

6. The hardest part of your value proposition to validate is the defensibility claim. Have any Quinn deliverables been challenged at governance committee meetings, and if so, how were those challenges resolved?

7. How do you handle situations where the available evidence is insufficient to support a confident answer to the client's question? What does an inconclusive Quinn deliverable look like, and how do clients respond?

8. Large pharma companies are building internal AI capabilities for exactly this use case. At what point does a pharma company's internal investment make Quinn redundant, and what is your strategy for maintaining relevance as those capabilities mature?

9. What is your current pricing for a typical engagement — are you pricing by deliverable type, by time required, or by some other metric — and how does that compare to what the client would pay a consulting firm for comparable work?

10. If you could fix one thing about your current product that would make the biggest difference to customer retention and expansion, what would it be?