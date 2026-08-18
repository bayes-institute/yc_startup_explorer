# Tower — Investment Memo

**Batch:** YC W24
**Stage:** Seed / Post-seed
**Location:** Toronto, Canada
**Team Size:** 3
**Tagline:** M&A due diligence platform powered by AI

---

## 1. Industry Reality and Underlying Pain

Mergers and acquisitions due diligence is one of the most document-intensive, time-critical, and high-stakes workflows in professional services. A typical M&A transaction involves a data room of thousands to tens of thousands of documents — financial statements, contracts, leases, employment agreements, IP registrations, regulatory filings, litigation records, environmental reports, and more — which must be reviewed, analyzed, and summarized under significant time pressure, often in 30-60 days, by deal teams who are simultaneously managing other active matters.

The pain is threefold. First, the volume of documents is enormous relative to the human resources available. Junior lawyers and analysts spend the majority of their diligence hours in low-value document review — reading contracts to extract key terms, summarizing findings in standardized formats, and flagging exceptions. This is both expensive (billing rates of $300-600/hour for junior associates doing indexing work) and error-prone (fatigued reviewers miss things).

Second, the workflow is fragmented across incompatible systems. The data room lives in a virtual data room (VDR) platform (Intralinks, Datasite, Box). Diligence requests are tracked in Excel or email. Issues are logged in separate issue trackers. Legal analysis is drafted in Word. Collaboration happens in email and Teams. The deal team lead must maintain a mental model assembled from disparate sources with no unified view.

Third, the stakes are catastrophic when things are missed. A missed environmental liability, an unreviewed change-of-control clause, or an overlooked pending litigation can make the difference between a successful acquisition and a billion-dollar mistake. The pressure to move fast conflicts directly with the need to be thorough.

This is a large market: global M&A advisory fees alone are $25-40B annually, and the legal diligence layer is a substantial portion of transaction costs.

---

## 2. Why This Problem Deserves a Company Now

M&A diligence has been a candidate for AI disruption for several years, but two enabling conditions have only recently been met.

The first is document AI quality. LLMs powerful enough to read a 50-page commercial lease, extract all key provisions, flag any provisions that deviate from standard market terms, and summarize findings in deal-memo format with verifiable citations did not exist at adequate quality before GPT-4 class models in 2023. The combination of accuracy, context length, and instruction following required for legal document review has crossed a threshold where the outputs are genuinely useful to lawyers rather than requiring more correction than they save.

The second is enterprise-grade security infrastructure. Law firms and banks will not deploy AI on transaction documents without airtight security: data isolation, no model training on customer data, encryption at rest and in transit, and strict access controls. The maturation of enterprise AI infrastructure has made it possible to build compliant legal AI products.

The W24 batch timing means Tower has been in market for roughly 2+ years as of mid-2026 — long enough to have iterated on product-market fit and should have early revenue data to examine.

---

## 3. What Customers Did Before

Pre-Tower M&A due diligence relied on a combination of virtual data room software, manual review, and disconnected collaboration tools.

Virtual data rooms (VDRs) — Intralinks, Datasite, Ansarada — provide secure document repositories with access logging, watermarking, and download controls. They solved the document access and security problem but provided no analytical layer: documents were stored, not understood.

Diligence request tracking was done in Excel spreadsheets (often called diligence trackers or due diligence request lists). Deal teams issued requests to targets, tracked responses, and noted outstanding items in these spreadsheets — updated manually, version-controlled poorly, and siloed from the actual documents.

Document review was performed by teams of junior lawyers or paralegals reading documents one by one, extracting key provisions into standardized templates, and escalating issues to senior reviewers. Third-party legal process outsourcing (LPO) firms were sometimes engaged for high-volume first-pass review to reduce cost.

Some firms used legacy contract analysis tools (Kira Systems, Luminance, Litera) for clause extraction, but these required extensive training on proprietary clause libraries, were expensive, and did not address the workflow orchestration problem.

None of these approaches integrated document analysis, request tracking, issue logging, collaboration, and decision-making into a single coherent workspace.

---

## 4. Product Mechanics

Tower is an AI-powered, centralized diligence management platform with the following capabilities:

**Unified workspace**: Every transaction gets a dedicated workspace that consolidates all diligence workflows — document organization, request tracking, Q&A, issue management, and team collaboration — in one place.

**Document organization**: Tower can rename and reorganize entire data rooms or client document sets using custom naming conventions and folder structures. This transforms disorganized dumps of client documents into structured, searchable repositories without manual labor.

**AI Q&A across thousands of documents**: Users can ask questions against the full document corpus and receive structured answers in a preferred format, backed by verifiable citations. This is the core AI capability — turning a passive document archive into an active knowledge base.

**Collaborative diligence request management**: Assign responsibilities, track progress, manage external party access, and collaborate with granular role-based access controls. This replaces the Excel tracker and email-based coordination model.

**Integration with existing systems**: Tower integrates with record systems, communications, and disclosures into a unified workspace rather than requiring data migration.

**Security posture**: AES-256 encryption at rest, TLS 1.2+ in transit, no AI training on customer data, US and Canadian data residency options, isolated per-customer databases. This is a well-described, credible enterprise security stack for a 3-person team.

---

## 5. Key Wedge and Differentiation

Tower’s wedge is workflow completeness combined with deal team usability. Prior AI tools for legal document review (Kira, Luminance) were point solutions: extract clauses, yes; manage the rest of the deal workflow, no. Deal teams had to use these tools alongside their Excel trackers, data rooms, and email — adding another tool without eliminating the coordination overhead.

Tower positions as the replacement for the entire coordination layer, not just the document review layer. If it can genuinely consolidate document organization, request tracking, issue management, and AI Q&A into one workspace, the value proposition is workflow replacement rather than capability addition — a much stronger reason to switch and a much higher switching cost once embedded.

The Canadian data residency option is a meaningful differentiator for the Canadian M&A market, which is Tower’s home court. Canadian financial institutions and law firms have regulatory preferences for domestic data residency that US-only competitors cannot easily satisfy.

Adam Dorfman’s background at DarwinAI (acquired by Apple, computer vision AI) and Apple (speaker/microphone software) combined with early engineering pedigree at Float (corporate card infrastructure) gives the founding team credibility in building AI products and financial infrastructure.

---

## 6. Customer Profile

Primary customers are the professionals conducting M&A due diligence:

**Law firms**: M&A lawyers at mid-market and large law firms who conduct legal diligence on acquisition targets. The economic buyer is a managing partner or chief operating officer who controls technology purchasing decisions.

**Investment banks**: M&A associates at boutique or mid-market banks who conduct financial and operational diligence. Technology decisions at banks involve IT procurement, compliance review, and legal approval.

**Private equity firms**: Deal teams at PE funds who conduct diligence across multiple portfolio company acquisitions annually. PE firms often have more technology budget flexibility and move faster on adoption than law firms.

**Corporate M&A teams**: Business development and legal teams at large companies with active M&A programs who conduct internal diligence or manage relationships with external advisors.

YC W24 and Toronto location suggest early traction is likely in the Canadian market — Bay Street law firms, Canadian PE, and mid-market M&A transactions — before expansion to the US market.

Deal size (transaction value) is a proxy for diligence complexity and willingness to pay. Tower is most valuable on complex transactions (greater than $50M deal value) where document volume justifies AI assistance and stakes justify premium tooling.

---

## 7. Business Model and Pricing

No pricing is published on the website. The standard models for legal tech / deal workflow software are:

**Per-transaction pricing**: Charge per deal or per data room created. Natural alignment with deal teams who work transaction-by-transaction. Typical range for VDR pricing (a direct analog) is $2K-$20K per transaction depending on size.

**Annual SaaS by seat**: Annual subscription per user or per team, appropriate for heavy M&A users (PE firms, active M&A law practices) who have consistent volume.

**Annual SaaS by firm**: Enterprise licensing for law firms or banks who want Tower available to all deal teams. The higher-value model requiring multi-stakeholder enterprise sales.

Legal tech comparable pricing: Harvey (AI for lawyers) charges $100K+ per year for enterprise law firm deployments. Kira Systems historically charged $1K-$3K/user/year per seat. VDR platforms charge $5K-$50K per transaction depending on size and duration.

Tower, positioning as a full workflow replacement rather than a point tool, should be able to command pricing in the range of leading VDR platforms.

---

## 8. Competitive Landscape

**Virtual data room providers (VDRs):**
- Intralinks, Datasite (formerly Merrill DataSite), Ansarada: Market leaders in secure document sharing for M&A. AI is being added to these platforms from a document repository starting point, not workflow intelligence.
- Box, SharePoint: General-purpose file storage with collaboration features; lacks M&A-specific workflow or AI.

**AI legal document review:**
- Kira Systems (now Litera): Early ML-based contract analysis, focused on clause extraction, lacks workflow orchestration
- Luminance: Legal AI platform with broader scope including some due diligence workflows; well-funded UK-based competitor and the most credible direct analog
- Harvey AI: General legal AI assistant widely adopted in law firms; does not focus on due diligence workflow management specifically

**Deal management platforms:**
- Ansarada: Has added workflow features including AI; the most direct analog to Tower’s positioning

**Key competitive risk**: The VDR platforms (Datasite, Intralinks) are well-funded, have existing customer relationships with every major deal team, and are investing in AI. If they add Tower’s AI Q&A and workflow orchestration capabilities, they have a distribution advantage Tower cannot match with a 3-person team. The counter is that VDRs are fundamentally document repositories, and their culture and architecture make it hard to pivot to workflow intelligence.

---

## 9. Expansion Path

Near term: Establish market position in Canadian M&A (Bay Street) and expand to US mid-market M&A. Deepen integrations with leading VDR platforms to reduce friction for deal teams already using Datasite or Intralinks, positioning Tower as the intelligence layer on top of the VDR rather than a replacement.

Medium term: Expand from M&A diligence into adjacent transaction types: real estate due diligence, private credit underwriting, insurance risk review, and regulatory compliance reviews. These are structurally similar (large document volumes, time pressure, structured extraction) and accessible through the same buyer profiles.

Longer term: Become the deal management operating system — not just diligence but post-signing integration tracking, portfolio monitoring, and exit preparation. If Tower owns the diligence phase, it has natural expansion into the deal lifecycle on both sides (pre-sign and post-close).

Geographic expansion: The UK (active M&A market, favorable to LegalTech given Luminance precedent), Australia (similar Commonwealth legal system, active M&A), and continental Europe are natural follow-ons after North American traction.

---

## 10. What Is Missing from Public Data

- No revenue, ARR, or customer count disclosed despite being a W24 company (2+ years in market)
- No named customers or case studies on the website
- The YC launch provides no traction data
- No pricing information, making it impossible to assess deal economics
- No information on which specific VDRs or data sources Tower integrates with today
- Team of 3 raises the question of whether the company has been able to close enterprise deals
- No details on AI model provider or whether Tower uses a proprietary fine-tuned model or a general frontier model with RAG
- No clarity on the differentiation from Luminance, the most similar well-funded competitor
- No mention of regulatory or bar association compliance considerations for law firm deployments

---

## 11. Founder Interview Questions

1. Two years post-YC W24 with a 3-person team: what is your current ARR, how many active paying customers do you have, and what does the revenue split look like across law firms, PE, and banks?

2. Luminance is a well-funded direct competitor in legal AI with M&A due diligence functionality and Commonwealth market focus. How does Tower differentiate against Luminance specifically, and have you lost deals to them?

3. Your description of integrating disconnected record systems, communications, and disclosures into a unified workspace sounds technically complex. Which specific integrations are live today — which VDR platforms, email systems, and data sources — and how deep are those integrations?

4. The biggest risk in legal AI is hallucination: a confident wrong answer with a fabricated citation could create malpractice exposure. How does Tower’s citation system work — is it retrieval-backed with source verification, or generative — and have you had any instances of factual errors in customer deployments?

5. Law firm technology decisions typically involve IT, procurement, the firm’s professional responsibility committee, and often individual partner champions. What is your average sales cycle length, how many stakeholders need to approve, and what is the typical deal size for a signed customer?

6. You mention both US and Canadian server options. Is Tower SOC 2 certified, and do you have any formal security certifications that law firms’ IT and compliance teams require for approval?

7. On the AI Q&A feature: when a deal team asks a question across thousands of documents, what is the end-to-end latency, and what happens when the relevant document is in a format the model handles poorly — complex tables, non-searchable PDFs, handwritten documents?

8. The workflow management side (request tracking, role-based access, progress monitoring) competes with general-purpose tools like Notion, Asana, or even Excel that deal teams already use. What has driven teams to adopt Tower’s workflow features rather than continuing their existing tools alongside an AI Q&A add-on?

9. Given the 3-person team, how are you balancing product development against enterprise customer support, implementation, and sales? What is the hire that would unlock the next phase of growth?

10. If a large VDR platform (Datasite, Intralinks) announced they were acquiring a company and building Tower’s AI Q&A and workflow management capabilities natively, what is Tower’s response — and does it accelerate your interest in an acquisition outcome or sharpen your standalone path?
