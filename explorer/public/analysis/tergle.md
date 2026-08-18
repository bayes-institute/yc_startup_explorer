# Tergle — VC Investment Memo

**Batch:** YC W25 | **Status:** Active | **Location:** New York City, NY | **Team:** Not disclosed | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

Audit is one of the most information-intensive, labor-intensive, and institutionally entrenched professional services on earth. The global audit market is estimated at over $200 billion annually, dominated by the Big Four accounting firms (Deloitte, PwC, EY, KPMG) and their mid-market equivalents (Grant Thornton, BDO, RSM). Below the Big Four sits a long tail of regional and boutique audit firms serving the millions of companies that require audited financial statements for regulatory compliance, lender requirements, or investor reporting.

The core pain in audit is structural: audits are enormously labor-intensive, with the majority of staff time spent on evidence collection, document review, reconciliation testing, and workpaper preparation — tasks that are repetitive, rule-governed, and time-consuming but require professional judgment at key inflection points. A typical financial statement audit of a mid-market company (revenues of $50M–$500M) consumes hundreds to thousands of staff hours. This labor intensity creates three interrelated problems: audit fees are high (often perceived as poor value by clients), turnaround time is long (audit cycles stretch 60–90 days for year-end engagements), and audit quality is inconsistent because it depends on the skill and attention of individual staff members.

The profession is also facing a supply crisis. Accounting enrollments at universities have been declining for years, and the pipeline of junior auditors entering the profession has tightened significantly. Audit firms are being asked to do more audits with fewer entry-level staff.

---

## 2. Why This Problem Deserves a Company Now

Large language models have crossed a capability threshold that makes audit automation newly tractable. Auditors spend substantial time on tasks that are fundamentally document comprehension and structured analysis: reading contracts to extract key terms, reviewing invoices against purchase orders, tracing transactions through ledgers, and confirming that disclosures in financial statements match underlying support. These are exactly the tasks where frontier LLMs with large context windows now demonstrate near-professional-level accuracy.

Three specific developments make 2025 the right moment:

First, multimodal LLMs can now process scanned documents, PDFs, spreadsheets, and even handwritten records — the messy, unstructured format in which most audit evidence actually exists.

Second, the audit profession's regulatory framework (generally accepted auditing standards, PCAOB standards) is rules-based and well-documented, which means AI agents can be constrained to operate within defined audit methodology — reducing the hallucination risk that would otherwise make AI unusable in a regulated professional context.

Third, audit firms themselves are under pressure from clients to reduce fees and from regulators to improve quality — creating an internal demand for efficiency tools that was not present a decade ago, when billing more hours was a viable revenue strategy.

Tom Blomfield (Monzo founder) as the YC group partner is a notable signal — Blomfield has pattern-matched on regulated financial services disruption and likely sees structural parallels between auditing and other financial services sectors that have been reformed by software.

---

## 3. What Customers Did Before

Auditors currently rely on:

- **Manual document review:** Staff auditors print or download client-provided documents and manually extract relevant data. A single audit may involve thousands of source documents.
- **Excel-based workpaper templates:** Audit firms maintain proprietary workpaper templates in Excel where findings are recorded. Data entry is manual and error-prone.
- **Audit management software:** Platforms like CaseWare, AuditBoard, and TeamMate provide structure for workpaper management and workflow but do not automate the underlying analytical work — they are filing systems, not analysis engines.
- **Data analytics tools:** ACL/Galvanize, IDEA, and more recently Alteryx are used for structured data analytics on transaction populations, but require specialist data skills and are not applicable to unstructured document review.
- **Offshore staffing:** Many mid-market and large firms use offshore teams in India and the Philippines for data entry, document indexing, and preliminary testing, adding coordination overhead and quality risk.

None of these approaches fundamentally reduce the labor intensity of the core audit work. They organize it; they do not automate it.

---

## 4. Product Mechanics

Based on the limited public information available, Tergle is building AI agents that can perform the document-intensive, rule-governed steps of an audit workflow. The product positioning — "AI to replace Auditors" and "AI-powered Auditor" — suggests an agent-based architecture rather than a simple copilot.

The likely workflow:
- Client provides documents (financial statements, general ledger, contracts, invoices, bank statements) through a secure intake portal.
- AI agents process the document set, extract relevant data, perform reconciliations and comparisons, identify anomalies or exceptions, and generate structured workpapers or findings reports.
- Human auditors (or audit firm partners) review the AI-generated output, apply professional judgment to flagged exceptions, and sign off on conclusions.

The "white-glove onboarding" and "year-round support" language on the Tergle website suggests the current product requires significant implementation support — likely still in an early deployment phase where the AI system is being configured to specific audit workflows and client environments.

The three-step process described on the website (white-glove onboarding, AI Solution, year-round support) reflects an enterprise SaaS model with a managed service component, appropriate for a regulated professional services context where trust and accuracy are paramount.

---

## 5. Key Wedge and Differentiation

Tergle's positioning ("AI to replace Auditors") is provocative and positions the product at the automation end of the spectrum rather than the assistance end — a bold claim that will resonate with clients frustrated by high audit fees, even if the actual product initially automates a subset of audit tasks.

The founder's background as an ex-NASA engineer (Adam Bowen) is unconventional for audit automation — most competitors are founded by ex-Big Four accountants or enterprise software veterans. A NASA engineering background signals rigorous systems thinking, comfort with regulated environments where errors have serious consequences, and the ability to build reliable, auditable software systems. The willingness to opt out of Ivy League at 17 to move solo to Tokyo signals an unconventional, high-conviction personality profile that may be suited to taking on an entrenched professional services sector.

Tom Blomfield's involvement as YC group partner adds credibility in regulated financial services and likely provides introductions to fintech and institutional investors who are also potential customers of audit services.

---

## 6. Customer Profile

Two plausible customer profiles emerge:

**Audit firms as the primary customer:** Tergle sells to audit firms (regional, boutique, or mid-market) that want to reduce the labor cost of delivering audits, improve margins, and compete for clients on price. In this model, the audit firm is the buyer and their staff auditors are the users. This is an enterprise software sale with professional services firm procurement dynamics (long cycles, risk-averse buyers, strong emphasis on professional liability).

**Auditees as the primary customer:** Companies that need audits (for SEC compliance, lender requirements, or investor demand) buy Tergle to prepare for and accelerate audits — reducing the time and internal burden of the audit process. This is a more novel positioning and closer to the "replace the auditor" framing, which implies companies could conduct internal or agreed-upon procedures using Tergle's AI in lieu of engaging a traditional audit firm.

The most likely initial wedge is the first model: selling to audit firms as a productivity tool, with the longer-term aspiration being the second model as AI capability matures.

---

## 7. Business Model and Pricing

No pricing information is publicly available. In the professional services software market, comparable platforms use:

- **Per-engagement pricing:** A fee per audit engagement completed through the platform, potentially indexed to the complexity or document volume of the engagement.
- **Annual SaaS subscription:** Per-seat or per-firm pricing with a flat annual fee.
- **Outcome-based pricing:** A percentage of the audit fee savings generated — aligning Tergle's revenue with the value delivered.

Given the early stage of the company (W25 batch, founded 2025), pricing is likely still being tested and the initial customers may be on custom pilot arrangements rather than standardized plans.

---

## 8. Competitive Landscape

**AuditBoard:** The dominant audit management platform for internal audit and SOX compliance — does not automate audit analysis but organizes workflows. A potential integration partner or acquisition target from a large audit tech acquirer.

**CaseWare:** Legacy audit management platform used by many mid-market firms — represents the incumbent being disrupted.

**Deloitte, PwC, EY, KPMG internal AI tools:** All Big Four firms have announced internal AI investments for audit automation, but internal tools typically lag behind purpose-built startups in speed of iteration and willingness to share with competitors.

**Harvey AI:** Legal AI that is adjacent to audit in professional services document processing — has established a model of selling AI to professionals rather than replacing them, which Tergle's "replace auditors" framing contrasts with.

**Casetext / Thomson Reuters:** Legal and accounting AI platforms that are moving toward automated document analysis in professional services.

**Fieldguide:** Audit management and workflow software targeting CPA firms with AI assistance features — a more direct competitive overlap.

The competitive landscape is still forming. Tergle's early mover advantage in the W25 YC batch is modest, as the sector will attract more entrants given the size of the market and the current AI capability trajectory.

---

## 9. Expansion Path

**From financial statement audit to adjacent assurance services:** Tax compliance, SOX internal controls testing, regulatory compliance reviews, and ESG assurance all share structural similarities with financial statement audit — document-intensive, rule-governed, and highly labor-intensive.

**From audit firms to in-house internal audit teams:** Companies maintain internal audit functions for SOX compliance and risk management; these teams have the same document review pain as external auditors and may be easier to sell to than regulated external audit firms.

**From private company audit to SEC registrants:** Publicly traded companies face PCAOB-regulated audits with much higher documentation requirements and scrutiny — a harder but much larger market.

**International expansion:** Audit standards vary by jurisdiction (IFRS vs. GAAP, local GAAS vs. PCAOB), but the underlying document review pain is universal. Once Tergle's models are trained on US audit workflows, expanding to UK, EU, and APAC markets is a natural geographic extension.

**Data and benchmarking:** As Tergle processes audit data across many companies, it accumulates a unique dataset of financial statement patterns, common errors, and industry benchmarks — a potential basis for risk scoring and anomaly detection products sold to auditors or their clients.

---

## 10. What Is Missing from Public Data

Tergle is extremely early-stage with minimal public information. Critical unknowns include:

- **Product maturity:** Whether Tergle has a deployed production product with paying customers or is still in development/pilot phase is unclear from public data.
- **Customer count and revenue:** No disclosed customers, ARR, or even reference customers.
- **Regulatory strategy:** Audit is a heavily regulated profession. Whether Tergle's AI output constitutes "auditing" under GAAS/PCAOB standards — and therefore whether audit firms can sign off on AI-generated workpapers — is a fundamental legal and regulatory question.
- **Professional liability:** Audit firms carry significant professional liability exposure. How Tergle addresses errors or omissions in AI-generated work product is unknown.
- **Team beyond the founder:** Adam Bowen appears to be a solo or near-solo founder. Team composition is undisclosed.
- **Domain expertise:** The founder's NASA engineering background is impressive but not audit-specific. Whether Tergle has hired experienced auditors to train and validate the AI models is unknown.

---

## 11. Founder Interview Questions

1. What does your current product do today — can you walk me through a live demonstration of an AI agent completing an actual audit procedure, from document ingestion to workpaper output?

2. Who are your current customers — are any of them paying, and if so, what is the contract structure and what does ARR look like today?

3. The "replace auditors" framing is bold. Realistically, what percentage of a typical audit workflow can your AI handle autonomously today versus flagging for human review — and where is that line expected to be in 24 months?

4. Audit firms carry professional liability for their signed opinions. How does your platform handle errors in AI-generated workpapers — and have you had a legal or regulatory review of whether AI-assisted audit work meets GAAS or PCAOB standards?

5. Your background is ex-NASA engineering, not accounting. How did you develop domain expertise in audit methodology, and who on your team has hands-on experience as a practicing auditor?

6. Are you selling to audit firms (who use your AI to deliver audits) or to companies being audited (who use your AI to replace the need for external auditors) — and which of these models have you validated with actual customer conversations?

7. Tom Blomfield is your group partner. How has his network specifically opened doors for Tergle — have any of his fintech or financial services connections become customers or advisors?

8. Audit software procurement at mid-market firms is notoriously slow and risk-averse. What is your strategy for shortening the sales cycle with a regulated buyer who is worried about professional liability if your AI makes an error?

9. The Big Four have all announced internal AI programs for audit automation. Why will they not build the capability you are building in-house, and how do you reach the long tail of smaller audit firms who might be more willing to adopt external software?

10. What is your 18-month plan — how many customers, what ARR, and what specific capabilities will the product have that it does not have today?
