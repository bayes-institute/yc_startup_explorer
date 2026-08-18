# Raycaster -- VC Investment Memo

**Batch:** YC Fall 2024 | **Stage:** Seed | **Sector:** AI / Life Sciences / Enterprise SaaS | **Location:** New York City, NY | **Team:** 3 | **Founded:** 2024

---

## 1. Industry Reality and Underlying Pain

Life sciences is one of the most document-intensive industries on earth. A single NDA can run to hundreds of thousands of pages. Regulatory submissions covering CMC, clinical study reports, quality dossiers, and labeling are produced by teams spending most of their time in Microsoft Word, manually assembling, cross-referencing, and version-controlling documents that are legally consequential and scientifically complex.

The core pain is structural: regulated documents must be internally consistent, cite source data precisely, and survive regulatory scrutiny. A single inconsistency between a clinical summary and a study report can trigger a Complete Response Letter from the FDA, adding twelve to twenty-four months to approval and costing tens of millions of dollars. Manual review is both necessary and insufficient.

No general-purpose AI tool works here. Hallucination is unacceptable in a regulatory dossier. Generic document editors have no understanding of ICH eCTD submission hierarchies or GxP control objectives. Enterprise LLM wrappers miss the workflow: they answer questions about documents but cannot draft within the submission artifact itself, enforce version traceability, or surface citations to underlying study data.

---

## 2. Why This Problem Deserves a Company Now

**Foundation model maturity.** Long-context reasoning, citation grounding, and structured document generation reached a production threshold circa 2023-2024. Systems can now generate regulatory-quality prose grounded in source documents without unacceptable hallucination rates, given domain-specific guardrails.

**Regulatory submission volume is growing.** The FDA processes hundreds of NME/BLA applications per year alongside millions of amendments and post-marketing commitments. Biosimilars, combination products, and accelerated approval pathways are adding complexity faster than headcount can absorb.

**Talent scarcity and cost.** Experienced regulatory writers and CMC specialists are chronically scarce and command premium salaries. Outsourcing to CROs runs hundreds of dollars per hour. Every pharma company has a regulatory writing backlog.

The Cursor analogy is instructive: Cursor did not replace the code editor -- it embedded AI into the edit-compile-run loop. Raycaster makes the same bet: AI embedded directly in the document authoring workflow, not bolted on as a chat sidebar, is the right model for regulated content.

---

## 3. What Customers Did Before

- **Microsoft Word + Veeva Vault** -- dominant combination; no meaningful AI assistance for drafting; cross-referencing is manual; neither has submission-grade intelligence
- **Regulatory writing CROs (PAREXEL, Syneos, boutiques)** -- expensive, slow, requires onboarding to each compound; creates external dependency on critical-path work
- **Internal medical writing teams** -- adequately staffed only at large pharma; small and mid-size biotechs have one or two writers supporting ten or twenty programs simultaneously
- **General AI tools (ChatGPT, Copilot)** -- used informally, not endorsed at enterprise level; blocked in many regulated environments due to data security and hallucination risk

The status quo is deeply inefficient and creates bottlenecks that delay submissions and patient access to medicines.

---

## 4. Product Mechanics

Raycaster is an AI document workspace -- AI lives inside the workspace where documents are produced, not as an external query interface.

**Workflow-first architecture.** Organized around specific high-stakes workflows (CMC dossiers, clinical summaries, regulatory submissions, contract review) rather than generic file upload. Each workflow brings domain-specific templates, rubrics, and review criteria.

**Citation grounding.** Outputs are tied to source documents in the workspace, materially reducing hallucination risk in consequential content. Findings reference specific sources rather than model weights.

**Human review integration.** Product is explicitly designed with human approval in the loop. Review trails maintained for audit purposes. Raycaster is not a GxP-validated system of record -- it supports pre-submission workflows and interfaces with validated systems.

**Judgment measurement.** Tracks output quality on finished artifacts, creating a feedback loop that improves precision over time on a customer document corpus.

**Enterprise security.** ISO 27001-aligned controls, SOC 2-aligned design, no training on customer content, regional data residency options. Purpose-built for clinical and quality document sensitivity requirements.

---

## 5. Key Wedge and Differentiation

**Domain specificity.** Building for regulated life sciences content requires deep understanding of ICH guidelines, eCTD structure, FDA reviewer expectations, and failure modes that cause regulatory rejection. This domain depth is hard for a horizontal player to replicate without the same sustained investment.

**Workflow-first, not chat-first.** The founder public thesis -- vertical AI is workflows first and chat last -- is a real architectural distinction. Workflow interfaces are embedded in the artifact, accumulating institutional knowledge about compounds, templates, and review standards. This creates durable switching costs that chat interfaces cannot match.

**Submission-grade judgment moat.** The AI Fellows network of practitioners contributes domain-specific rubrics and adjudication criteria, improving the system in ways a pure ML team cannot. This is a compounding quality advantage that becomes a defensible data moat over time.

**Technical credibility.** AgentX winner at Berkeley RDI, Agentic AI Summit main stage speaker, Sacra coverage positioning as vertical AI leader. Strong signal in a crowded AI landscape.

---

## 6. Customer Profile

**Primary buyers:** Regulatory affairs teams and medical writing functions at pharma, biotech, and medical device companies. Champion: VP of Regulatory Affairs or Director of CMC who owns submission timelines. Economic buyer: CMO or CFO approving outsourced writing spend.

**Secondary buyers:** Legal teams doing pharma licensing diligence; energy companies managing engineering packages; healthcare payers doing clinical documentation reconciliation.

**Firmographic profile:** Mid-size and large biopharma (Series B biotech and above) with active regulatory pipelines. Small biotechs have the highest per-submission pain due to limited internal writing capacity. Large pharma has volume and pays for quality consistency at scale.

**Expansion wedge:** Life sciences commercial teams in business development, medical affairs, and market access also produce high-stakes documents (payer dossiers, scientific exchange materials) outside regulatory systems but with similar quality constraints.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Inferred structure:

**Expected model:** Annual subscription with per-seat or per-workflow-volume pricing. Enterprise agreements likely include a platform fee plus usage tiers tied to document volume or active programs.

**Value metric:** Regulatory writers bill at premium hourly rates internally and even higher externally. A single submission cycle involves hundreds of hours of writing work. ROI math supports significant annual contracts per enterprise customer.

**Expansion dynamics:** CMC onboarding leads naturally to clinical summaries, then labeling, then post-marketing -- the full regulatory writing stack. Compound-specific context accumulates in the workspace, making expansion natural and churn difficult.

**Pricing sensitivity:** Healthcare AI buyers in regulated settings are less price-sensitive than SMB and more focused on risk mitigation. They pay a premium for demonstrable reduction in regulatory rejection risk.

---

## 8. Competitive Landscape

**Direct competitors:**
- Veeva Vault: dominant DMS in pharma; adding AI features but remains a storage/workflow system; major incumbent but slow to change core UX
- Regulatory writing CROs (PAREXEL, Syneos, boutiques): services competitors; Raycaster displaces outsourced writing spend or makes internal teams dramatically more productive

**Horizontal AI threats:**
- Microsoft Copilot embedded in Word/SharePoint: credible long-term threat if Microsoft builds regulatory-specific guardrails; Microsoft has historically not succeeded in building deep verticals in heavily regulated industries
- Glean, Notion AI, Google Workspace AI: productivity AI lacking domain specificity and enterprise-grade regulatory posture

**Adjacent entrants:** Several stealth pharma AI startups. Raycaster workflow-first architecture and domain expertise appear ahead of most entrants as of 2024-2025.

---

## 9. Expansion Path

**Near-term (0-18 months):** Deepen biopharma regulatory and CMC workflows. Land flagship enterprise customers for large pharma credentialing. Build AI Fellows network as quality moat.

**Medium-term (18-36 months):** Expand to medical devices (510(k), De Novo), combination products, and post-marketing obligations. Add regulatory intelligence layer tracking agency guidance updates.

**Long-term:** Become system of record for regulated document production, competing with Veeva Vault DMS revenue. Expand to energy (FERC filings), financial services (regulatory filings), and legal -- wherever regulated document quality has high economic stakes.

**International:** EMA, PMDA, Health Canada submissions follow similar document structures. International expansion multiplies TAM without requiring fundamental product changes.

---

## 10. What Is Missing from Public Data

- Revenue or ARR figures -- no public disclosure of customer count, revenue, or growth rate
- Named customer references -- no public case studies from pharma companies (understandable given confidentiality culture)
- Accuracy/quality benchmarks -- no published data on error rates or regulatory acceptance rates vs. human-written submissions
- Fundraising details -- no announced round size or lead investors
- Technical implementation -- foundation models used, RAG architecture, and validation approach not disclosed
- Competitive win rate -- unknown whether primarily displacing CRO spend, Word workflows, or winning against other AI tools
- GxP validation strategy -- website states Raycaster is not GxP-validated; enterprise pharma may require a validation roadmap before full adoption

---

## 11. Founder Interview Questions

1. You describe Raycaster as Cursor for regulatory documents. Cursor breakthrough was the composer/agent model operating on the entire codebase. What is the equivalent architectural breakthrough for regulatory submissions, and how close are you to building it?

2. Enterprise pharma procurement for anything touching regulatory submissions is notoriously slow. What is your average sales cycle length today, and which specific personas are accelerating or blocking deals?

3. You have positioned the product as supporting pre-submission workflows and explicitly not a GxP-validated system of record. Is that a temporary positioning choice or a permanent boundary? What would becoming 21 CFR Part 11 compliant require, and is that on the roadmap?

4. The Veeva Vault relationship is complicated -- it is both an incumbent you displace and potentially an integration partner. How are your target customers currently using Vault, and are you building toward Vault integration or positioning against it?

5. The AI Fellows model is interesting as a data and quality moat. How many active Fellows do you have, and what does their economics look like -- paid, equity-compensated, or contributing for reputational reasons?

6. What percentage of current revenue or pipeline comes from biopharma vs. energy/EPC vs. legal? Is the multi-domain positioning a genuine near-term revenue strategy or primarily optionality?

7. Your founder background is AI infrastructure combined with life sciences empathy from a medical family. Do you have a regulatory affairs professional or medical writer in a senior advisory role, and how do you stress-test submission-grade judgment?

8. Where specifically are agents deployed in the current product -- generating draft content, running quality checks, or orchestrating multi-step review workflows?

9. How much customer document data are you accumulating, and what are the contractual terms around that data use for model improvement?

10. If Microsoft ships a Regulatory Copilot embedded in Word/Vault within 18 months, what is your durable competitive advantage -- the workflow architecture, the domain data, the rubric library, or something else?
