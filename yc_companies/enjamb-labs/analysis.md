# Investment Memo: Enjamb Labs

**Date:** August 2026
**Batch:** YC P26 (Spring 2026)
**Stage:** Pre-Seed
**Sector:** Biopharma AI / Regulatory Technology / Enterprise SaaS
**Location:** San Francisco, CA
**Total Raised:** Not disclosed
**Team Size:** 2
**YC Partner:** Nicolas Dessaigne

---

## 1. Company Overview

Enjamb Labs is building an AI platform that runs the entire drug development program for biopharma teams, from discovery through FDA approval. The company operates as a connection layer between existing pharmaceutical software systems (Benchling, Veeva, Medidata, SAS) and AI agents that execute substantive work across those systems: clinical evidence synthesis, trial design, statistical programming, and regulatory submissions. Critically, Enjamb requires no data migration; it layers AI capability on top of existing systems in place.

Founded in 2025 and selected for YC Spring 2026, Enjamb reports that within three weeks of launch, over 500 employees at major pharma companies including Johnson and Johnson, AbbVie, Bristol Myers Squibb, Merck, and Sanofi are already using the platform. This is an exceptional early signal for a deep B2B vertical.

---

## 2. Problem and Market Opportunity

Drug development is one of the most expensive, time-consuming, and documentation-heavy processes in the world. The average drug takes 10-15 years and costs $2.6B to bring to market, with a significant portion attributable to clinical trial design, statistical analysis, and regulatory submission preparation. The operational environment is defined by legacy software:

- **Benchling:** Lab data management
- **Veeva Vault:** Regulatory document management
- **Medidata (Rave):** Clinical data capture and trial management
- **SAS:** Statistical programming and analysis

These systems are decades old, closed, siloed, and have no native AI layer. There is no MCP or API infrastructure that would allow AI agents to interact with them programmatically. Drug teams spend enormous human hours manually transferring data between these systems, reformatting outputs, and producing regulatory documents by hand.

The problem has four dimensions: an integration gap with no AI connectivity to legacy systems; regulatory complexity requiring precise FDA submission document assembly; a statistical programming bottleneck (a single Phase 3 trial can require hundreds of SAS programs); and manual evidence synthesis that is slow and error-prone.

The global CRO market, which largely exists to provide human labor for these tasks, is a $70B+ industry. Regulatory affairs software is a $5B+ market. Biopharma R&D spending exceeds $250B annually. Even capturing a low single-digit percentage of the labor cost associated with clinical and regulatory work represents a multi-billion-dollar revenue opportunity.

---

## 3. Solution and Product

Enjamb's platform is positioned as a connection layer with agents, not a replacement for existing systems:

**Integration without migration:** Enjamb connects to Benchling, Veeva, Medidata, and SAS through proprietary integration connectors. Drug teams do not need to migrate data, retrain their workforce on a new system, or get IT approval to replace a validated system. The agents run on top of existing systems in read/write mode.

**Clinical evidence agents:** Synthesize published literature, internal study reports, and competitor data to produce clinical overviews, study synopses, and evidence packages required for regulatory submissions, replacing weeks of manual work by medical writers and clinical scientists.

**Trial design agents:** Use historical internal and external data to recommend trial designs (patient populations, endpoints, dosing regimens, statistical assumptions) that maximize probability of success and regulatory approval. Interfaces with Medidata for protocol configuration.

**Statistical programming agents:** Generate SAS programs for statistical analyses defined in the Statistical Analysis Plan. A senior SAS programmer costs $150-200/hour and a single Phase 3 program can require 1,000+ hours of programming.

**Regulatory submission agents:** Assemble and format regulatory submissions (eCTD format for FDA/EMA) by pulling data from Veeva Vault and other source systems, applying regulatory templates, and producing reviewer-ready dossiers.

The no-migration approach eliminates the single largest objection to enterprise software adoption in pharma: the multi-year, multimillion-dollar effort of system migration and re-validation under FDA 21 CFR Part 11 requirements.

---

## 4. Business Model

Enjamb has not publicly disclosed pricing, but the revenue architecture is well-understood:

**Enterprise SaaS subscriptions:** Annual contracts with pharma companies at the department or program level. Regulatory affairs, biostatistics, and clinical development departments are the primary buyers. Contracts in this space typically run $500K-$5M annually for enterprise-wide access at a top-10 pharma company.

**Per-program or per-submission pricing:** Regulatory submissions are discrete, high-value events. Pricing per NDA/BLA submission (which costs $5-30M in professional services today) could be a powerful wedge.

**Consumption-based agent usage:** As agents perform statistical programming, evidence synthesis, and submission assembly, usage-based billing captures the value delivered relative to professional hours displaced.

The structural advantage of this market is that pharma companies are highly cost-insensitive relative to drug development timelines. Compressing a regulatory submission by even 3 months is worth tens to hundreds of millions in revenue for a blockbuster drug.

---

## 5. Traction and Milestones

The most striking data point: 500+ employees at J&J, AbbVie, BMS, Merck, and Sanofi within 3 weeks of launch. This is extraordinary because:

- Pharma enterprise sales cycles are notoriously long (12-24 months is typical for new software deployments)
- These are the largest, most compliance-conscious companies in the world
- 500 employees using the product suggests bottom-up adoption from clinical and regulatory professionals using it as a productivity tool

The no-migration approach is the likely explanation: if Enjamb requires no system change and no data migration, individual scientists and regulatory professionals can begin using it with minimal organizational friction. The 500-user figure is a proof of organic demand that most enterprise software companies take years to achieve.

---

## 6. Competitive Landscape

| Competitor | Approach | Enjamb Advantage |
|---|---|---|
| Veeva Vault AI | Native AI within Veeva | Veeva covers only its own platform; Enjamb spans all systems |
| BenchSci | AI for preclinical evidence | Focused on early discovery; does not cover clinical/regulatory |
| Certara | Regulatory science software and services | Legacy system, no AI-native approach, services-heavy |
| Insilico Medicine | AI drug discovery | Focused on discovery/design; not clinical or regulatory |
| Medidata AI | AI within Medidata platform | Confined to clinical trial operations, not end-to-end |
| Manual CROs (ICON, PAREXEL, PRA) | Human labor | Enjamb is 100x faster and a fraction of the cost for specific tasks |

The competitive landscape is fragmented by function, with different tools for different stages of drug development and no current competitor covering the full program in a single platform with an integration layer that works on existing systems. Enjamb's horizontal integration play is genuinely differentiated.

---

## 7. Team Assessment

**Rayan Mubarak (Co-Founder):** Published a first-author cancer machine learning paper in JMIR at age 17, beating state-of-the-art models by 20%. Conducted drug-therapeutics research for pesticide poisoning (30% efficacy improvement). Presented at SOT (Society of Toxicology) and ISCB (International Society for Computational Biology). This is an unusually accomplished scientific profile for a 2025-era founder; it provides deep domain credibility with PhD-level scientists and regulatory professionals.

**Maadhav Deekshitha (Co-Founder):** The youngest engineer at Dell's AI Lab, building AI CPU optimization for supercomputing infrastructure. Worked at Broadcom R&D developing state-of-the-art AI ASICs. Built a Rocket League AI trained on 1M+ sessions that beats the top 1% of players. His combination of hardware and systems AI background makes him credible as the technical architect for the integration infrastructure Enjamb requires.

The team profile (one founder with deep biology and pharma domain expertise, one with deep AI systems engineering expertise) is the ideal combination for this problem. Most pharma AI startups fail because they have one without the other. YC partner Nicolas Dessaigne provides enterprise SaaS go-to-market expertise.

---

## 8. Technology and Moat

**System integration depth:** Building reliable integrations with Benchling, Veeva, Medidata, and SAS that are stable across version updates and work within pharma IT security constraints is a significant technical achievement. Medidata and SAS in particular are notoriously difficult to integrate without vendor cooperation.

**Regulatory domain knowledge encoded in agents:** The agents must understand not just the data in these systems, but the regulatory reasoning: ICH guidelines, FDA expectations for specific therapeutic areas, eCTD formatting requirements, and statistical methodology standards. This domain knowledge, embedded in prompts, training data, and validation logic, accumulates over time.

**21 CFR Part 11 compliance:** Pharma AI tools must operate within FDA electronic records and signatures regulations. Building an audit trail, user authentication, and validation documentation that satisfies 21 CFR Part 11 is a regulatory moat that competitors must invest months to clear.

**Data network effects:** As Enjamb processes more submissions, trial designs, and statistical programs across multiple companies, the agents improve at recognizing successful patterns, anticipating FDA feedback, and optimizing for approval probability.

---

## 9. Risks and Mitigations

**Risk 1: Legacy pharma system vendors close the integration surface.** If Veeva or Medidata revokes API access or builds competing AI features, Enjamb's access to the underlying data is threatened. Mitigation: Pursue formal partnership agreements with these vendors early. Veeva and Medidata have a history of allowing and monetizing third-party integrations.

**Risk 2: Pharma companies are extremely slow to formally procure new software.** Despite the 500-user organic adoption signal, converting informal usage to enterprise contracts will require navigating procurement, legal, IT security, and validation teams. Mitigation: The no-migration approach eliminates the single largest objection. The high ROI of regulatory acceleration reaches CFO level.

**Risk 3: FDA regulatory submissions require validated software under 21 CFR Part 11.** If Enjamb's AI is used in the preparation of regulatory submissions, it may need to be validated as a regulated computer system. Mitigation: Engage a regulatory consultant early to define which activities trigger validation requirements.

**Risk 4: AI hallucination in regulatory content could cause patient safety concerns or FDA rejection.** Errors in clinical evidence synthesis or submission documents could have severe consequences. Mitigation: Human-in-the-loop review workflow design, explicit uncertainty flagging, and output traceability (every claim linked to source documents) are architectural requirements.

**Risk 5: Very small team serving multiple top-10 pharma companies simultaneously.** Serving J&J, AbbVie, BMS, Merck, and Sanofi simultaneously as a 2-person company is operationally impossible without automation. Mitigation: Self-serve onboarding and deliberate sequencing of enterprise engagement.

---

## 10. Investment Thesis

Enjamb is attacking one of the most valuable, time-sensitive, and underserved problems in enterprise software: the complete absence of an AI layer across the legacy software stack that governs pharmaceutical drug development. The $250B+ global biopharma R&D market runs on systems built 20-30 years ago with no AI integration and enormous human labor overhead.

The connection layer thesis is architecturally elegant: by not requiring migration, Enjamb eliminates the primary barrier to enterprise adoption and can deploy in days rather than years. The 500-employee organic adoption across five top-10 pharma companies within three weeks of launch is a signal of acute demand that is extremely rare at this stage.

The founders possess the ideal combination of domain expertise (Rayan's published biology and ML research, SOT/ISCB conference presence) and engineering depth (Maadhav's systems AI at Dell and Broadcom). The risk-adjusted return profile at pre-seed is highly attractive: if even one of the five named pharma companies converts to an enterprise contract at $1M+ annually, the company's trajectory is transformed.

---

## 11. Recommendation

**Verdict: High-conviction pre-seed investment. Move quickly.**

Enjamb is the type of company that appears obvious in retrospect: a massive, underserved market with decades of technical debt, a non-disruptive integration approach, exceptional early traction, and a uniquely credentialed founding team. The 500-user adoption signal at top pharma companies within three weeks is the strongest early-stage indicator we have seen in this cohort. We recommend leading or co-leading the pre-seed round with a follow-on reserve for seed.

---

## 10 Founder Questions

1. **How are the 500 users currently accessing the product: individually, through informal team adoption, or via a sponsored pilot?** Understanding whether this is grassroots adoption or a formal sponsored pilot shapes the path to enterprise contract conversion.

2. **Which workflows are users spending the most time in: evidence synthesis, trial design, statistical programming, or regulatory submissions?** Identifying the highest-value workflow lets us understand where to concentrate product investment.

3. **Have any of the named pharma companies initiated a formal procurement conversation?** Organic usage is excellent, but we want to understand the timeline to formal enterprise contracts and what procurement milestones are ahead.

4. **How does Enjamb handle the 21 CFR Part 11 validation requirement for AI-assisted regulatory submissions?** This is the critical compliance question. What is your current approach: human-in-the-loop review, output traceability, or a formal validation framework?

5. **What is the mechanism by which you integrate with Veeva, Medidata, and SAS today: official APIs, browser automation, or proprietary connectors?** The reliability and stability of these integrations is a core business risk.

6. **Have you engaged Veeva or Medidata directly about a partnership or official integration program?** These vendor relationships could transform a technical risk into a moat.

7. **What is your revenue model, and do you have any paying customers yet?** With 500 users and top pharma companies involved, have you had any revenue conversations or signed any contracts?

8. **How do you prevent AI hallucination in clinical and regulatory content?** A single error in an FDA submission could trigger a complete rejection. What architectural and process safeguards are in place?

9. **What is your hiring plan, and which functions are most urgent?** Two founders serving five top-10 pharma companies simultaneously is not sustainable. What are the first 3-5 hires?

10. **Do you plan to eventually build or acquire SAS expertise internally, or will you always run SAS as an external system?** SAS is the gold standard in biostatistics. Is there a long-term path to replacing SAS with open-source or proprietary statistical tooling as AI improves?