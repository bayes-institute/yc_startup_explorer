# Punchcard -- Investment Memo

**Batch:** S23 | **Stage:** Seed | **Team:** 6 | **Location:** Provo, UT
**Tagline:** Agentive assurance system for auditors, risk consultants, and clients.
**Website:** punchcard.com (formerly goagentive.com)

---

## 1. Industry Reality and Underlying Pain

Financial statement audits, SOX compliance programs, and assurance engagements are among the most information-intensive and labor-intensive professional services on earth. A typical Big Four audit team spends the majority of its engagement time on mechanical evidence work: requesting documents from clients, extracting data from contracts and invoices, comparing ledger entries to source documents, formatting workpapers to firm standards, and building schedules -- none of which requires professional judgment, but all of which has historically required a licensed CPA to execute and sign off on.

The audit industry faces a structural productivity crisis. The pipeline of qualified auditors is shrinking: accounting enrollments at US universities fell for the eighth consecutive year through 2023, PCAOB inspection deficiency rates remain elevated, and audit firms routinely operate at overcapacity during busy season. Meanwhile, audit complexity is increasing -- revenue recognition under ASC 606, lease accounting under ASC 842, and crypto asset valuation are all areas where documentation requirements have expanded dramatically. The result is a profession where senior partners spend a disproportionate amount of their time reviewing mechanical work that junior associates spent disproportionate amounts of their time preparing -- an inefficient, error-prone, and talent-destroying loop.

Client experience is equally poor. The evidence request process -- Prepared by Client (PBC) lists -- is typically managed through email attachments, shared drives, or clunky portals. Clients find audits painful: poorly specified requests, time spent hunting down documents, multiple resubmission rounds, and no visibility into whether submissions were actually reviewed.

---

## 2. Why This Problem Deserves a Company Now

Audit documentation is fundamentally a document-intensive extraction and comparison problem -- exactly the class of problem that modern large language models have become extraordinarily good at. A GPT-4 or Claude 3-class model can read a lease agreement, extract the key terms specified in an audit procedure, populate a schedule, and flag discrepancies -- not just faster than a junior associate, but more consistently.

Three developments make 2023-2024 the right moment: First, multimodal LLMs can now process PDFs, scanned documents, bank statements, and financial exhibits with high accuracy -- the document formats that audit evidence actually arrives in. Second, enterprises (including audit firms) have become serious about AI adoption with real budget and executive sponsorship. Third, regulators (PCAOB, AICPA) have begun providing guidance on AI use in audit rather than prohibiting it, creating a compliance-permissive environment for early adoption.

The audit-specific insight that Punchcard has embedded is the assertion-driven testing model: audit procedures test specific assertions (completeness, existence, valuation, rights and obligations) against specific risks. Structuring AI agent behavior around assertions rather than generic task completion produces traceable, reviewable, auditable AI work -- exactly what the profession requires to trust the output.

---

## 3. What Customers Did Before

Audit firms managed evidence collection and testing through: (1) emailed PBC request lists (often in Excel) followed by multiple rounds of clarification and document resubmission; (2) basic portals like Suralink, which organized document collection but did nothing with the documents once received -- testing was still entirely manual; (3) firm-developed Excel workpapers where associates manually extracted values from documents and populated templates -- error-prone and time-consuming; (4) junior associates spending 60-80% of busy season on mechanical extraction and comparison work with no AI assistance; and (5) engagement managers reviewing those workpapers line by line before partner sign-off.

The Big Four have invested in proprietary analytics tools (EY Canvas, Deloitte Omnia, PwC Aura) but these are primarily data analytics platforms for sampling and exception identification -- they do not automate the document extraction and workpaper preparation that constitutes the bulk of associate time. Mid-market and regional firms have no equivalent investment and are even more dependent on manual processes.

---

## 4. Product Mechanics

Punchcard operating model is built around the "punchcard" as the atomic unit of audit work. A punchcard is a structured, self-contained piece of audit work -- a request, test, or review step -- that bundles together everything needed: the assertion being tested, the evidence required, the extraction fields, the comparison logic, and the output format.

**The three-step workflow:**
1. **Send:** The auditor defines a punchcard -- specifying what evidence is needed, what fields to extract, and what comparisons to run -- and sends it to the client through the Punchcard portal. Clients see exactly what is needed and receive instant feedback if a document does not match.
2. **Complete:** An AI agent reads the submitted evidence, extracts specified fields, runs comparisons, performs the testing procedure, and prepares a workpaper with citations back to the source document -- down to the specific page, paragraph, and line.
3. **Review:** The auditor reviews agent output, validates conclusions, overrides as needed, adds comments, and signs off. Every agent conclusion carries a reasoning trace and a clickable citation. Standardized workpapers export without leaving the spreadsheet environment.

**CoAudit** is the flagship punchcard: plain-English audit procedure in, workpaper with citations out. Claimed efficiency: up to 10x on substantive testing. Supported document types include contracts, invoices, bank statements, payroll records, debt agreements, revenue documents, and offering memoranda.

**SOX and control testing** are supported in addition to financial statement audit work -- a meaningful expansion since SOX compliance programs at public companies are ongoing and managed by internal audit teams rather than external audit firms.

**Security:** SOC 2 certified, GDPR compliance available, bank-grade security. These are table stakes for a product handling client financial data.

The product is purposefully narrow: it does not replace the auditor judgment, only the mechanical work. Every AI action is citable and reviewable. This is the right architectural choice for regulatory acceptance.

---

## 5. Key Wedge and Differentiation

Punchcard wedge is specificity. Unlike horizontal AI document tools, Punchcard is built around audit-specific workflows: the assertion framework, the workpaper format, the evidence request process, the sign-off and review chain. This specificity matters because: (1) it produces better outputs because the AI is prompted, constrained, and evaluated within a domain-specific framework; and (2) it produces auditor trust, which is essential for adoption in a profession where professional skepticism is a legal requirement.

The CEO background -- EY auditor, then Facebook PM for AR glasses -- is the differentiation at the founding level. He knows exactly which workflows are mechanical enough to automate, which require judgment, and what an auditor needs to see to trust and sign off on AI-generated work. This is genuinely rare and directly embedded in the product design.

The citation-to-source feature is a particularly strong trust-building mechanism. Auditors cannot rely on AI output they cannot verify -- regulators and courts may ultimately inspect workpapers. A system that tells you the exact page and line the conclusion was drawn from is not just a nice UX feature; it is the credibility architecture that makes professional use possible.

---

## 6. Customer Profile

**Primary buyers:** Mid-market and regional audit firms (50-500 person firms, non-Big Four) handling financial statement audits for private companies, municipalities, nonprofits, and smaller public registrants. These firms lack the budget for proprietary Big Four analytics platforms and the associate pipeline to absorb busy-season surges -- they are most acutely feeling the profession talent shortage.

**Secondary buyers:** Internal audit and risk consulting teams at companies subject to SOX compliance. The CFO or VP Internal Audit at a mid-cap public company managing an internal SOX program is a strong ICP -- they have ongoing, repeatable testing work and budget to reduce external audit fees and internal labor.

**Tertiary buyers:** Big Four and large regional firm innovation teams piloting the technology for specific engagement types before broader rollout.

**The client-side buyer:** Punchcard also serves the client as a better evidence submission experience -- this creates a two-sided dynamic where audit firms adopt the tool and clients benefit from a more structured, less painful request process. Clients who like the experience may recommend it to other audit firms.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but the likely structure for an audit workflow SaaS includes:
- Per-engagement or per-punchcard pricing: audit firms are accustomed to per-engagement billing; a model tied to the number of punchcards created or completed aligns with variable workload.
- Per-seat SaaS for audit firms: annual or seasonal seats for auditors using the platform, with tiered pricing by firm size.
- Platform fee for client portals: evidence collection and client-facing experience as a separate tier or add-on.
- Enterprise agreements for larger firms: annual contracts with RSM, Grant Thornton, or regional firm networks.

The 6-person team and Provo location suggest a lean, capital-efficient operation. With zero open job postings, the company is not in aggressive scaling mode -- this may reflect a deliberate approach to reaching a revenue milestone before hiring, or capital constraints.

---

## 8. Competitive Landscape

- **Suralink / Fieldglass:** Incumbent PBC request portals. Handle document collection but not testing or workpaper preparation. No AI. Punchcard replaces the entire workflow.
- **Caseware:** Audit management software used by many regional firms. Complex, expensive, not AI-native.
- **Thomson Reuters Checkpoint / Wolters Kluwer:** Research and compliance content companies adding AI; not workflow automation for evidence testing.
- **Botkeeper:** AI-native bookkeeping automation; adjacent buyer (accounting firms doing bookkeeping, not audit).
- **MindBridge:** AI-powered audit analytics for anomaly detection in transactional data. Complementary to Punchcard (analytics layer vs. document testing layer) but both compete for AI budget within audit firms.
- **Harvey (legal):** The analogous play in legal -- domain-specific AI for a highly regulated, document-intensive profession. Harvey success ($100M+ ARR, multi-hundred-million-dollar valuation) is a strong market signal for Punchcard thesis.
- **Big Four proprietary tools:** EY Canvas, Deloitte Omnia, etc. These firms will develop in-house solutions, but for the thousands of non-Big Four firms, proprietary development is not an option.

The market is relatively uncrowded at the specific intersection Punchcard occupies: AI-native, evidence-testing-focused, assertion-driven workpaper automation.

---

## 9. Expansion Path

Near-term expansion: (1) add more punchcard types beyond substantive testing and SOX (going-concern procedures, related-party transaction testing, fraud inquiry documentation); (2) integrate with existing audit management platforms (CaseWare, ProSystem fx Engagement) via API so firms can adopt Punchcard without replacing their full tech stack; (3) expand to internal audit and risk consulting engagements (GRC, third-party risk, ITGC testing) which have the same document-testing workflow.

Medium-term: (1) build network effects between audit firms and their clients -- a client submitting evidence through Punchcard for one audit firm is already partially onboarded for the next; (2) expand internationally, starting with Canada, UK, and Australia where similar audit standards (IFRS, ISAs) apply; (3) develop analytics on aggregate (anonymized) audit data to surface benchmarks and risk signals.

Long-term: (1) the system of record for audit engagements, accumulating data that makes each subsequent audit faster and more accurate; (2) continuous assurance -- moving beyond the annual audit toward real-time or quarterly verification of financial controls, enabled by always-on agents.

---

## 10. What Is Missing from Public Data

- No customer names, customer count, or ARR data are public
- Pricing is entirely undisclosed
- The company formerly operated as "Agentive" and rebranded to Punchcard -- the rationale and timing are unclear
- Regulatory stance of PCAOB and AICPA on AI-generated workpapers is evolving; the current acceptance level for PCAOB-registered audits is not publicly documented
- No information on partnerships with audit firm networks, software resellers, or state CPA societies
- Second co-founder (if any beyond Daniel Alberson) not identified in public materials
- Zero open job postings raises a question about growth pace

---

## 11. Founder Interview Questions

1. You were an auditor at EY, then a Facebook PM, then you dropped out of Northwestern MS to build this -- walk me through the specific moment you realized this was a venture-scale opportunity rather than a services or lifestyle business.

2. The PCAOB inspects audit workpapers; if an inspection team reviewed a workpaper prepared by your AI agent, how would the firm document its supervision and review of the AI work in a way that satisfies existing standards, and have you tested this with any PCAOB-registered firm?

3. What is your current ARR, how many audit firms are live on the platform, and what does your NRR look like after the first full audit cycle?

4. You renamed from Agentive to Punchcard -- what drove the rebrand, and does it reflect a shift in your target buyer, your product scope, or your competitive positioning?

5. CoAudit claims up to 10x efficiency on substantive testing -- what does that translate to in dollar savings per engagement for a mid-size firm, and how are you using that ROI quantification in your sales process?

6. How are the Big Four engaging with you -- are they potential customers, investors, or the most dangerous competitive threat if they build similar tools in-house?

7. The Harvey model (legal AI) suggests that law firm partner buy-in is the unlock -- is the equivalent in audit the engagement partner, the firm managing partner, or the technology committee, and how does your sales motion reach the right decision-maker?

8. Audit evidence is some of the most sensitive financial data that exists -- a breach or AI hallucination on a material number would be catastrophic. How is your liability structured, what insurance do you carry, and what technical safeguards prevent an agent from fabricating a citation?

9. With 6 people and no open roles, what is your capital situation and hiring plan -- are you profitable, near profitability, or managing to a specific ARR milestone before the next raise?

10. If you could replace any one workflow in the audit process that Punchcard does not yet touch, what would it be, and what is preventing you from building it today?
