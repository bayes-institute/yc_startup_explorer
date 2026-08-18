# Pearson Labs — VC Investment Memo

**Batch:** F24 (Fall 2024)
**Stage:** Pre-seed / Seed
**Team Size:** 2
**Location:** San Francisco, CA
**Website:** pearsonlabs.ai

---

## 1. Industry Reality and Underlying Pain

Corporate legal transactions — mergers and acquisitions, IPOs, debt and equity financings, restructurings — are among the most document-intensive, deadline-driven, and high-stakes workflows in professional services. A mid-market M&A deal involves hundreds of contracts, thousands of pages of due diligence, coordinated filings across multiple regulators, and a closing process that demands near-perfect document management under time pressure. Large law firms run these transactions primarily with associates billing 200-300 hours per deal, supported by paralegals, document review tools, and a fragile patchwork of shared drives, email threads, and manual checklists.

The economics are brutal on both sides. Law firms cost of delivery is high because the work is labor-intensive and requires expensive credentialed professionals even for tasks that are largely templated or mechanical. Clients — investment banks, private equity funds, public companies — pay those costs at eye-watering rates and still experience delays, errors, and coordination failures that derive not from legal judgment but from administrative overhead.

The pain is specific and measurable: a large law firm running a book of M&A transactions is managing dozens of deals simultaneously, each with its own checklist, timeline, and set of counterparties. The coordination overhead — tracking where every document is in the signing process, surfacing which conditions precedent remain unsatisfied, generating routine closing deliverables — consumes associate time that could be spent on work requiring genuine legal judgment.

---

## 2. Why This Problem Deserves a Company Now

**High document density, low judgment density in the mechanics.** A significant fraction of M&A closing work is templated, rule-based, or easily parameterized. It requires a lawyer's eye only because the tools have not existed to handle it otherwise.

**Outcome measurability.** Transaction milestones are binary and trackable: document received or not, condition satisfied or not, signature obtained or not. This makes it feasible to build agents that reliably execute and report on transaction progress.

**Regulatory modernization.** Electronic signatures, EDGAR API access, and increasingly digital closing processes mean the underlying data is increasingly machine-readable.

**Law firm economics under pressure.** Clients are pushing back on associate billing rates. Alternative legal service providers have captured document-heavy work from large firms for years. A tool that lets a large law firm run more transactions with fewer associates — and at higher margin — is a compelling buy rather than a threat.

**Founder timing.** Stephanie Young went through an M&A as a founder (with Riva), experienced the transaction from the client side, and identified the friction firsthand. That domain credibility matters in a sector where buyers are skeptical of generalist AI vendors.

---

## 3. What Customers Did Before

Large law firms executing corporate transactions relied on:

- **Associate labor:** Junior lawyers reviewing documents, tracking conditions, generating closing deliverables, and chasing counterparties — at $400-600/hour blended rates.
- **Virtual data rooms (Intralinks, Datasite, Ansarada):** Secure document repositories that organize diligence but do not analyze, route, or track documents intelligently.
- **Legal project management software (HighQ, Litera, Closing Folders):** Transaction management tools that help coordinate checklists but remain largely manual.
- **Generalist document AI (Kira, Luminance, eBrevia):** Contract analysis tools that extract provisions but do not orchestrate the full transaction lifecycle.
- **Email, spreadsheets, and shared drives:** The de facto coordination layer for most firms.

None of these tools automate the execution of transactions — they support humans doing it manually. The gap is an agent that reads deal documents, understands the transaction structure, tracks the closing checklist, identifies what is outstanding, generates routine deliverables, and manages counterparty follow-up autonomously.

---

## 4. Product Mechanics

Pearson Labs builds AI agents that execute corporate transactions. Based on public materials, the core product:

- **Ingests transaction documents:** Reads purchase agreements, ancillary documents, disclosure schedules, regulatory filings, and counterparty correspondence.
- **Maps the closing checklist:** Understands what conditions precedent, deliverables, and consents are required for the transaction to close.
- **Tracks and routes:** Monitors which items are outstanding, follows up with counterparties, and routes documents to the right attorneys for review.
- **Generates deliverables:** Produces routine closing documents — officer certificates, bring-down certificates, signature pages, legal opinions in templated form.
- **Operates filing systems:** Interacts with EDGAR, state filing systems, and regulatory portals.

The 40-60% cost reduction claim implies that a meaningful fraction of associate hours on a transaction can be automated — consistent with the portion of time that goes to mechanical work rather than legal judgment.

---

## 5. Key Wedge and Differentiation

**Transaction-specific, not general legal AI.** The corporate transaction workflow is a specific, defined process with known inputs and outputs. Building a purpose-built agent for this workflow allows Pearson to train on the right data, build the right integrations, and earn trust in a narrower domain before expanding.

**Cost-reduction framing that law firms can sell internally.** A 40-60% cost reduction in delivery cost allows a law firm to either improve margins on existing deals or compete more aggressively on price. This is a CFO-level argument, not just a technology argument.

**Founder lived experience.** Stephanie Young went through an M&A with her prior company (Riva). She understands the client experience of being in a transaction, which is different from the firm experience of running one. That dual perspective is unusual and valuable.

**Early enterprise validation.** The claim that "large law firms use us" (at F24 batch, team size 2) suggests early design partner relationships with credible buyers — the hardest early milestone in enterprise legal tech.

---

## 6. Customer Profile

**Primary buyer:** Am Law 100-200 law firms with substantial corporate practices (M&A, capital markets, private equity). These firms have the transaction volume to justify automation and the billing rate sensitivity to make the ROI compelling.

**Secondary buyer:** In-house legal teams at large corporations that manage their own M&A processes, or boutique M&A advisory firms that want to punch above their weight.

**Economic buyer:** Managing partners, practice group leaders, or chief operating officers of law firms who own the economics of the transaction practice.

**End users:** Associates, paralegals, and legal project managers who currently do the manual work the agent replaces or repurposes.

---

## 7. Business Model and Pricing

No pricing data is publicly available. The likely models for this category:

- **Deal-based pricing:** Charge per transaction closed (percentage of deal value or flat fee per closing). This aligns with how law firms bill clients.
- **Seat/subscription:** Annual subscription per attorney or paralegal using the platform.
- **Platform plus usage:** Base subscription plus variable usage as transaction volume scales.

The cost-reduction framing (40-60%) suggests pricing anchored against associate hours saved, with significant room for margin above cost. A single mid-market M&A deal at a large firm might involve 500-1,000 associate hours; automating 40-60% implies tens of thousands of dollars of value per deal.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Harvey AI:** Broad legal AI platform with significant funding; attempting to cover the full spectrum of legal work including M&A.
- **Leya:** European legal AI focused on transaction work.
- **Ironclad plus AI:** Contract lifecycle management with AI, focused on commercial contracts rather than M&A.
- **Closing Folders:** Transaction management SaaS for legal teams.

**Adjacent threats:**
- **Big 4 and ALSPs (Axiom, UnitedLex):** Already take high-volume, process-heavy legal work from large firms; may adopt AI tools to further compete.

**Pearson defensible position:** Transaction-specific depth. A tool built specifically for M&A and financing closings handles edge cases, document formats, and regulatory nuances that a general legal AI gets wrong.

---

## 9. Expansion Path

**Phase 1:** Establish depth in one transaction type (most likely M&A) with a small number of large law firm customers. Build reputation for reliability and cost reduction.

**Phase 2:** Expand across transaction types — IPOs, debt financings, leveraged buyouts — which share the same structural pattern of document-intensive, checklist-driven closings.

**Phase 3:** Move from agent execution to full transaction orchestration — Pearson becomes the system of record for the deal. At this point it competes with virtual data room providers.

**Phase 4:** Expand from large law firms to in-house legal teams and boutique advisors who currently cannot afford large-firm execution capabilities.

---

## 10. What Is Missing from Public Data

- **Current customer count and ARR.** The "large law firms use us" claim is unverifiable from public sources. Knowing how many firms are paying, at what ACV, and for how long is critical.
- **The scope of automation.** Is the 40-60% cost reduction live or aspirational?
- **Accuracy and reliability.** In legal transactions, errors can kill deals or create liability. Understanding error rates and edge case handling is essential.
- **Second founder or team.** With a team of two, execution risk on a technically complex product is meaningful.
- **Regulatory and malpractice risk.** AI-generated legal deliverables raise unauthorized practice of law questions in some jurisdictions.

---

## 11. Founder Interview Questions

1. Walk me through a specific M&A deal that Pearson has run end-to-end — what the agent did, what a lawyer still had to do, and where the 40-60% cost reduction actually materialized in hours saved.

2. The unauthorized practice of law risk is real for AI tools that draft legal documents. How are you structuring the product so that it is the law firm tool — not a competing provider — and have you received any regulatory guidance on where the line is?

3. Your background includes both building a company that went through an M&A (Riva) and working at Google and Lyft. Which of those experiences most shaped the Pearson product, and where did your intuition about the problem come from?

4. Harvey is extremely well-funded and has broad enterprise legal AI ambitions. What is Pearson specific strategy for staying ahead of a well-resourced competitor that adds transaction-specific capabilities to a general legal AI platform?

5. With a team of two, how are you managing the tension between going deep on the product and going wide on sales to enough law firms to validate the model?

6. What does a law firm evaluation process for a tool like Pearson look like in practice — who has to sign off, what is the procurement timeline, and what is the single biggest objection you encounter in the sales cycle?

7. Transaction closings have hard deadlines. What happens when an agent fails during a closing — a document is mis-routed or a condition precedent is flagged incorrectly? Who is liable, and how does the product handle graceful failure?

8. You mentioned that going through an M&A with Riva inspired this company. What specifically did you experience as a founder-client that the law firm handling your transaction did poorly, and how does Pearson directly address that failure mode?

9. Is the 40-60% cost reduction to the law firm passed to the client as lower fees, or is it captured as margin by the firm? How does that answer affect your sales strategy?

10. What is the one metric you track internally to know that the product is working — not usage, but actual transaction quality or speed improvement — and what is it telling you today?
