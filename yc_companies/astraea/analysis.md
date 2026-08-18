# Astraea -- VC Analyst Investment Memo

**YC Batch:** Spring 2026 | **Location:** San Francisco, CA | **Category:** Clinical Trial Automation / Health Tech
**Team:** 2 (Joshua Wang, Founder; Sanmay Sarada, Founder) | **Founded:** 2026 | **Website:** https://tryastraea.com
**Data Confidence:** Medium -- website crawled with good detail on product and positioning; no pricing publicly available

---

## Industry Reality and Underlying Pain

Clinical trial biometrics is one of the most expensive and time-consuming bottlenecks in drug development. For a Phase II or Phase III clinical trial, the biometrics process -- encompassing data management, statistical analysis programming, table/figure/listing (TFL) generation, clinical study report (CSR) writing, and regulatory submission package preparation -- typically consumes 40 to 60 business days on the critical path after the last patient visit. This timeline is not caused by lack of effort but by the inherent complexity of the workflow: raw data from electronic Case Report Forms (eCRFs) must be normalized, mapped to CDISC SDTM and ADaM standards, validated against submission requirements, subjected to independent QC, and assembled into FDA-ready packages.

The consequence is tangible and expensive. A single day's delay in a Phase III program costs a pharmaceutical sponsor an average of $600,000 to $8 million in foregone revenue (depending on the drug's commercial value and patent lifetime remaining). A 40 to 60 day biometrics window that could be compressed to 10 to 15 days represents a value creation opportunity in the hundreds of millions of dollars for large programs. For smaller biotechs, where capital efficiency matters more than peak revenues, the cost savings from running a leaner biometrics operation can be the difference between needing another financing round and maintaining runway to an NDA filing.

The labor and expertise dimensions compound the timeline problem. Qualified biostatisticians, statistical programmers (SAS programmers who can produce CDISC-compliant datasets), and medical writers are genuinely scarce. The demand for these skills has grown with the proliferation of clinical trials, but the training pipeline is slow. Many companies outsource these functions to Contract Research Organizations (CROs), which introduces its own coordination overhead, alignment costs, and quality variability. CRO relationships are expensive (top CROs charge $150 to $300 per hour for senior statistical programmers) and often subject to scope creep, timeline slippage, and revision cycles.

## Why This Problem Deserves a Company Now

The timing thesis for Astraea is compelling and specific. Three enabling conditions make 2025-2026 the right moment to build this. First, large language models trained on regulatory text (FDA guidance documents, ICH guidelines, CDISC standards documentation) now have sufficient technical depth to generate CDISC-compliant SAS code, validate dataset structures, and cross-reference against regulatory requirements. The domain-specific knowledge required for clinical biometrics is substantial but bounded -- unlike general scientific discovery, it follows well-documented rules that can be encoded into AI systems.

Second, the FDA has signaled openness to technology-enabled efficiency in clinical development, and the regulatory framework for AI-assisted statistical analysis is becoming clearer. Astraea's emphasis on "human-in-the-loop workflows aligned to FDA guidance and Good Clinical Practice expectations" positions the product as augmenting biostatisticians rather than replacing them, which is the regulatory posture that will earn sponsor trust in this early phase of AI adoption.

Third, the CDISC standards themselves (SDTM, ADaM, Define-XML) are machine-readable and well-specified. This is a domain where AI systems can be validated against ground truth in ways that many other scientific domains cannot -- a dataset is either CDISC-compliant or it is not, and there are published validation rules. This makes it possible to build AI systems with measurable accuracy guarantees, which is essential for FDA-facing work.

## What Customers Did Before

Before Astraea, clinical biometrics followed one of three models. The most common for large pharma was internal biostatistics and programming departments -- expensive to maintain, with fixed capacity that either under- or over-stretched depending on the pipeline. For mid-size and smaller biotechs, full-service CRO relationships were the standard, with biometrics outsourced to firms like Covance, ICON, IQVIA, Parexel, or Syneos Health. These CRO relationships typically included a master services agreement, a detailed specification process, a programming phase, a QC phase, and revision cycles -- each transition costing time and money. A third model was functional service provider (FSP) arrangements, where sponsors hired individual programmers or biostatisticians as augmented staff, paying CRO rates but with more direct control.

All of these models shared the same fundamental constraint: every output required human creation, review, and approval, with limited automation of the repetitive mapping and validation work. Sponsors who wanted faster timelines had to hire more staff or pay for more CRO hours -- a linear cost scaling model with no efficiency curve.

## Product Mechanics

Based on the crawled website, Astraea operates as a multi-agent AI platform deployed inside the sponsor's own environment -- meaning Astraea never sees or stores the clinical data, which is a critical architectural choice for FDA-facing workflows and a strong selling point to compliance-sensitive pharma sponsors.

The platform organizes around four "standards-native engines." Astraea Standards handles SDTM and ADaM dataset generation, automating the mapping from raw eCRF data to CDISC-compliant structures. Astraea Compliance handles QC, Define-XML generation, and validation against submission conventions. Astraea Evidence handles SAP development and TFL generation. Astraea Stats handles statistical execution. Each engine is a specialized set of agents that operate within the established workflow, with every step logged, reviewable, and aligned to CDISC standards.

The human-in-the-loop architecture means biostatisticians and statistical programmers retain full review and approval authority over outputs. The system generates draft SDTM datasets, proposed ADaM structures, and TFL shells -- all of which require qualified human sign-off before advancing. Astraea claims to compress the 40 to 60 business day biometrics-to-reporting window when it is on the critical path, and claims trust from "10+ global pharma and biotech sponsors, from first-in-human programs to top-3 global pipelines."

## Key Wedge and Differentiation

Astraea's core wedge is CDISC standards expertise baked into AI agents deployed in the sponsor's own secure environment. This is a fundamentally different positioning from CROs (which take custody of data) and from general-purpose coding AI (which has no regulatory context). The "forward-deployed inside your own environment" architecture directly addresses data sovereignty concerns that would otherwise be a deal-killer for pharma sponsors working with protected clinical data.

The CDISC expertise encoded in the system -- the ability to map raw data to SDTM, generate ADaM derivations, and produce Define-XML aligned to FDA technical conformance guides -- represents a significant accumulated knowledge asset. Building this correctly requires not just AI capability but deep domain expertise. The founding team's background directly supports this: Joshua Wang (Stanford CS/Math, early intern at Salient W23) and Sanmay Sarada (Data Engineer at Baylor College of Medicine, four publications in fetal medicine, CS/Bio at Stanford) bring the technical and domain expertise combination required.

## Customer Profile

The buyer is the Head of Biostatistics, VP of Regulatory Affairs, or COO at a Phase II/Phase III biotech or pharmaceutical company. The evaluator and user is the biostatistician or statistical programmer who would otherwise build these outputs manually or oversee CRO delivery. The primary use case is the biometrics workflow for regulatory submissions -- not Phase I exploratory work but submission-ready biometrics requiring FDA-grade quality.

The claim of "10+ global pharma and biotech sponsors from first-in-human programs to top-3 global pipelines" suggests the customer base spans early-stage biotechs (where cost savings matter most) through large pharma (where speed matters most). Both are valid segments with different primary value levers.

## Business Model and Pricing

No pricing is publicly available, consistent with healthcare enterprise SaaS sold through direct sales. The pricing model is most likely per-study or per-program subscription, potentially with a platform access fee plus usage-based components tied to the number of datasets or submission packages processed (inference). Given that CRO costs for biometrics on a typical Phase III program run $2M to $5M, Astraea would be value-priced against that benchmark even at significant discounts -- making per-program pricing in the $500,000 to $1.5M range economically rational (inference).

## Competitive Landscape

Astraea competes with several distinct categories. Full-service CROs (IQVIA, Covance, ICON, Parexel, Syneos Health) are the primary incumbents and the category that sponsors currently pay. Specialized biometrics software providers like Pinnacle 21, Veeva Vault Clinical, and Medidata offer compliance tools and CDISC validation software, but these are tools that support human programmers rather than autonomous AI systems. Emerging AI competitors include companies like Unlearn.ai and TriNetX that address adjacent parts of the clinical trial workflow but not the biometrics programming and submission workflow specifically.

The most direct competitive dynamic is whether large CROs will build AI biometrics capabilities internally. Given the CRO industry's history of slow technology adoption and their business model incentive to sell hours (AI automation would cannibalize their revenue), this risk may be lower than it appears for the near term.

## Expansion Path

The logical expansion from the current SDTM/ADaM/TFL wedge is to extend into the full clinical development data lifecycle: protocol design and eCRF configuration (upstream), through SAP development, through the submission package, and into post-approval pharmacovigilance data (downstream). Each represents a distinct workflow with similar AI automation potential and similar regulatory requirements. As Astraea accumulates validated outputs across multiple submissions, the dataset of reference datasets and regulatory-approved analyses becomes an increasingly valuable proprietary asset that improves domain accuracy over time.

International expansion is straightforward given that EMA (European Medicines Agency) requirements are broadly aligned with FDA CDISC requirements, and PMDA (Japan) is also moving toward CDISC adoption. The regulatory standards convergence makes geographic expansion a natural growth path.

## What Is Missing from Public Data

Pricing is entirely absent from public data, making it impossible to assess the revenue model precisely. The specific list of pharma/biotech customers is not disclosed. Technical details about accuracy rates on CDISC mapping compared against human programmer outputs are not publicly available. The regulatory validation documentation for use in submission-critical workflows is not described publicly. The timeline from deployment to first submission-ready output is not specified.

## Founder Interview Questions

1. Your claim of "10+ global pharma and biotech sponsors including top-3 global pipelines" is meaningful if true -- can you describe the specific workflows one of your large pharma customers is running on Astraea today, and what their SDTM or ADaM output has been reviewed by?

2. The deployed inside your own environment architecture is a strong selling point -- what does that deployment actually look like in practice, and how long does it take from contract signing to first automated output?

3. How does Astraea handle the most technically challenging aspects of CDISC mapping: non-standard assessments, complex derivations in ADaM, and SDTM domains that lack clean source data mappings?

4. When a regulatory reviewer or FDA inspector looks at a Define-XML or ADaM dataset produced by Astraea, what documentation can the sponsor provide about the provenance and validation of that output?

5. CROs are your primary competitive displacement -- have you won deals where the sponsor was actively comparing Astraea against a named CRO, and what was the deciding factor?

6. How does your cost compare to the CRO alternative for a typical Phase III submission?

7. Who on the team has actually worked in clinical biostatistics programming at a pharma company or CRO, and how do you bridge that specific domain expertise gap?

8. Have you received any informal guidance from FDA on the acceptability of AI-generated SDTM or ADaM datasets, and what is your regulatory strategy for staying ahead of evolving guidance?

9. If a large CRO decided to build a competing AI biometrics platform today with significant investment, how long would it take them and what would you have that they could not replicate?

10. What is the failure mode you are most concerned about -- a sponsor using Astraea for a submission that receives a major deficiency letter from FDA due to data quality, and how have you structured your liability and quality control to protect against that scenario?
