# Investment Memo: Scoop

**Prepared:** August 2026  
**Batch:** YC F25  
**Stage:** Pre-seed / Early  
**Location:** San Francisco, CA  
**Team Size:** 2  
**YC Partner:** Tom Blomfield

---

## 1. Executive Summary

Scoop is building AI agents that automate the preparation and submission of Investigational New Drug (IND) applications -- the regulatory gateway required before any drug can enter human clinical trials. The company's initial wedge is the document consolidation and preparation process that currently requires months of manual effort by biotech teams, regulatory consultants, and contractors. Founded by Vincent Park (ex-Persona, ex-Dropbox) and Jay Kwon (ex-Google Search AI/Gemini CoT; ex-Genentech; ex-Corestem ALS trial design; MS in CS plus Biotechnology from Penn), Scoop has exceptional founder-market fit: one founder has deep regulatory/biotech expertise and the other has frontier AI engineering experience. The market is real, the pain is acute, and the regulatory submissions workflow is structurally underdigitized. The company is at its earliest stage, but the thesis is tight and the founders are credible.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC F25 (Fall 2025) |
| Website | scooplabs.ai |
| Tagline | Automating regulatory submissions for life sciences |
| Status | Active |
| HQ | San Francisco, CA |

Scoop's initial product automates the IND submission process -- the document-heavy, multi-party workflow that biotechs must complete before initiating first-in-human clinical trials. The company frames the IND as its entry point into the broader regulatory submissions lifecycle, which includes NDAs, BLAs, MAAs, and other submissions to FDA, EMA, and global health agencies.

---

## 3. Problem and Market Opportunity

**The Problem:** Before a drug compound can enter a Phase I clinical trial with human subjects, the sponsoring company must file an IND application with the FDA. This involves compiling preclinical pharmacology and toxicology data from multiple contractors and CROs, Chemistry, Manufacturing, and Controls (CMC) documentation, clinical protocols, and safety data reports. The IND dossier can run to hundreds or thousands of pages assembled from a dozen-plus data sources. Today, this process is predominantly manual: a regulatory affairs team works with regulatory consulting firms, CROs, and internal scientists to gather, reconcile, format, and assemble the submission. This takes months and is highly error-prone. A single deficiency letter from FDA can delay a program by months, which in drug development can cost tens of millions of dollars.

**The Market Opportunity:** Approximately 1,000-1,500 IND applications are filed annually with the FDA; global volume adds significant additional submissions. Average cost of regulatory affairs consulting for an IND is reported in the range of $200K-$500K in external spend. The broader regulatory submissions software market is estimated at $2-3B globally. If Scoop captures $50K-$200K in fees per IND, the TAM per IND cohort is $50M-$300M/year in the US alone, before considering downstream submissions (NDAs, BLAs, global regulatory).

---

## 4. Product and Technology

Scoop's product ingests documents from contractors, internal teams, and CROs; consolidates and formats them according to FDA IND requirements; prepares the submission-ready dossier; and converts static documents into living submissions (dynamic updates as data changes). The regulatory submissions use case is well-suited for AI agents: document ingestion and parsing (PDFs, lab reports, raw data files), structured extraction and cross-document reconciliation, template population (eCTD format has well-defined schemas), quality and completeness checking against FDA guidance documents, and version control and audit trail generation. Jay Kwon's background at Google Search in applied AI (Gemini CoT) is directly relevant: chain-of-thought reasoning and information extraction from complex multi-source document sets is the core technical challenge.

---

## 5. Business Model

Scoop's most likely model is per-submission pricing (charge per IND prepared, aligning incentives with customer value) or a hybrid SaaS plus services model (platform fee plus white-glove service layer for initial submissions). The per-submission model is attractive because it directly captures the value created (reducing a months-long, $200K-$500K consulting engagement). Tom Blomfield (Monzo founder, YC partner) as the group partner suggests business model maturity and go-to-market structure were important selection criteria for YC.

---

## 6. Traction and Validation

- YC launch: Scoop: AI agents that speed up drug trials, starting with IND filings.
- 2-person founding team at F25 -- very early stage, company was founded in 2025.
- Website describes the product in specific, technically credible detail consistent with having worked through actual IND submissions.
- Jay's prior work at Corestem (IND and Phase III clinical trial design for an ALS therapy) has generated warm introductions to potential early customers.

No revenue or customer metrics are publicly disclosed. At F25, this is expected. The very specific product language suggests founders have done customer discovery with regulatory affairs teams and are reflecting real workflow pain.

---

## 7. Team

**Vincent Park -- Co-founder and CEO:** Previously at Persona (identity verification infrastructure) and Dropbox. Brings enterprise SaaS and compliance-adjacent background, leading commercial and go-to-market.

**Jay Kwon -- Co-founder and CTO:** Ex-Google Search applied AI (specifically Gemini Chain-of-Thought). MS in Computer Science and Biotechnology from Penn. Supported IND and Phase III clinical trial design for an ALS therapy at Corestem. Previously at Genentech and CJ Bioscience. Deep biotech operations background.

**Assessment:** This is one of the strongest technical plus domain founder combinations in this batch. Jay Kwon is exceptionally rare: someone who has worked on frontier AI (Gemini CoT at Google) and has personally supported an IND filing for a clinical trial. That background is not easily found or hired. Vincent's enterprise SaaS and compliance background (Persona) is directly relevant to selling into regulated biotech organizations.

---

## 8. Competitive Landscape

| Competitor | Positioning | Weakness vs. Scoop |
|---|---|---|
| Veeva Vault Regulatory | Enterprise regulatory information management | Legacy architecture; document management, not AI-driven preparation |
| DocuBridge / Aris Global | Regulatory submission software | Not AI-native; focused on eCTD formatting, not content generation |
| Regulatory consulting firms (Parexel, Covance, Halloran) | Human-driven IND preparation services | Expensive, slow, not scalable -- Scoop competes with their cost structure |
| Inato / Medidata | Clinical trial operations | Focused on clinical, not pre-IND regulatory filings |
| General AI document tools (Harvey, etc.) | AI for legal/regulatory documents | Not biotech-specific; no regulatory workflow context |

The regulatory submissions software market is dominated by legacy enterprise players with no AI-native competitors focused specifically on the IND preparation workflow. Scoop has a clear first-mover opportunity.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| AI hallucinations in regulatory documents -- FDA rejection or worse | Very High | Must build with human-in-the-loop review; all AI outputs need expert validation before submission |
| Sales cycle -- biotech regulatory affairs is conservative and slow to adopt new tools | High | Starting with IND (earlier-stage companies more willing to try new tools); Jay's network may shorten cycles |
| Regulatory liability -- if a submission error causes a delay or rejection | High | Clear Terms of Service; position as decision support not decision maker; build audit trail into core product |
| 2-person team at a complex domain-specific product | Medium | YC resources and network; Jay's domain depth means the team knows what they're building |
| Veeva or another well-capitalized player could add IND automation as a feature | Medium | Scoop's advantage is speed and AI-first architecture; Veeva's customers are typically larger pharma companies |
| Customer volume -- IND filings are relatively infrequent per company | Medium | Expansion into NDA/BLA, annual reports, and amendments increases revenue per customer |

---

## 10. Investment Thesis

**Bull Case:** Every drug that reaches a patient had to pass through an IND. The submission workflow is universally painful, universally expensive, and structurally unchanged for decades. Scoop has the right founders at the right time: Jay Kwon's combination of Gemini CoT AI engineering and hands-on IND filing experience is a once-in-a-decade founder profile for this specific problem. If Scoop can automate even 50% of the manual work in IND preparation, it creates enormous value (reducing a $200K-$500K consulting engagement to a $50K-$100K software fee). Land on IND, expand to the full submissions lifecycle, and become the regulatory intelligence platform for biotech.

**Bear Case:** Regulatory affairs teams are deeply conservative. A hallucination in an IND submission can delay a trial by months and cost tens of millions. Getting to good enough to trust in this domain is a very high bar. The company may spend its first 12-18 months building trust and compliance infrastructure rather than scaling revenue.

---

## 11. Verdict / Recommendation

**Rating: High Conviction -- Lead or Participate in Seed Round**

Scoop is a textbook pre-seed investment: tiny team, big pain, perfect founder-market fit, and a specific wedge into a large downstream market. The combination of Vincent's enterprise SaaS experience and Jay's frontier AI plus regulatory domain background is not easily replicated. The risk profile is appropriate for pre-seed: primary uncertainties are execution speed, customer acquisition pace, and whether the AI accuracy bar can be met for regulatory submissions.

**Pass threshold:** No evidence of customer discovery or pilot conversations; AI accuracy concerns without a credible solution.
**Invest threshold:** At least one biotech pilot (even unpaid), a clear regulatory liability framework, and a credible model for AI accuracy in submission-grade documents.

---

## 10 Founder Questions

1. Have you completed any IND submissions using your platform, even in pilot or shadow mode? What was the outcome?
2. Jay, you personally supported an IND at Corestem -- how much of your approach is based on that specific experience, and how have you validated that it generalizes to other drug modalities (small molecule, biologic, cell therapy)?
3. How do you position the AI in the submission workflow -- is Scoop preparing a draft that a regulatory professional reviews and approves, or are you positioning toward fully automated submission preparation?
4. What is your approach to handling FDA deficiency letters -- can Scoop help prepare responses to FDA queries as part of the submission management lifecycle?
5. How are you thinking about liability when an AI-generated document contributes to a submission that receives an FDA hold or clinical hold?
6. What is your go-to-market strategy -- are you targeting early-stage biotechs (Series A/B, first IND), or are you also going after regulatory consulting firms as distribution partners?
7. The eCTD format is standardized, but underlying data sources (CRO reports, CMC packages, clinical protocols) are highly variable -- how does Scoop handle ingestion and normalization of data from multiple contractors in different formats?
8. What does your pricing model look like, and how are you thinking about the per-submission versus subscription tradeoff?
9. Vincent, how does your experience at Persona (compliance infrastructure) inform how you're building Scoop's trust and audit capabilities?
10. What is the path from IND to the full regulatory submissions lifecycle (NDA, BLA, post-market), and is there a natural sequence that makes your platform increasingly sticky over a drug's development timeline?
