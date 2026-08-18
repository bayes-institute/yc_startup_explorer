# Vespper Investment Memo

**Batch:** Fall 2024 (F24) | **Stage:** Early | **Location:** Tel Aviv-Yafo, Israel | **Team:** 2

---

## 1. Industry Reality and Underlying Pain

AI agents are being deployed at scale across regulated industries — legal, compliance, financial services, and insurance — where the final deliverable is almost always a Microsoft Word document. DOCX is the lingua franca of professional documentation: it supports tracked changes, revision history, comment threads, and complex formatting that are legally and operationally required in these workflows.

The problem is structural. Word's file format (Office Open XML) is technically a compressed directory of XML files. Parsing, editing, and generating well-formed DOCX programmatically requires handling a deeply nested, verbose, and inconsistency-prone specification. Agents built on top of LLMs have no native understanding of this format; when developers try to enable agent-driven document editing, they are forced to expose raw XML to the model, which consumes enormous token counts, degrades output quality, and produces malformed documents that fail in production environments.

The pain is concentrated at the developer layer: any team building an AI agent that touches Word documents is currently solving this same infrastructure problem from scratch, over and over, with brittle custom parsers. In regulatory, compliance, and legal workflows — where document integrity is non-negotiable — malformed XML or lost formatting is a critical failure, not a minor bug.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this an urgent infrastructure problem in 2024:

First, the MCP (Model Context Protocol) ecosystem is maturing rapidly. Anthropic's standardization of MCP as an interface layer for connecting tools to AI agents means there is now a recognized, widely-adopted pattern for exposing document manipulation capabilities to agents. The timing aligns with a wave of enterprise agent deployments.

Second, agent builders in regulated industries are discovering the DOCX problem at exactly the moment they are trying to move from prototypes to production. A legal tech team at a law firm, a compliance automation team at a bank, or a contract generation startup all hit the same wall: their agents cannot reliably produce clean, tracked, review-ready Word documents.

Third, the cost of the alternative — feeding raw XML to LLMs — has become quantifiably expensive and measurably lower-quality. As enterprises run cost-benefit analyses on agent deployments, a purpose-built abstraction layer that reduces token consumption and improves reliability has a clear ROI case.

This is a developer infrastructure problem that becomes an enterprise procurement problem — a wedge that Vespper is positioned to occupy before the large document platform vendors (Microsoft, Adobe) build native MCP connectors that abstract this problem away.

---

## 3. What Customers Did Before

Before Vespper, agent builders working with DOCX had three imperfect options:

1. **Raw XML manipulation via python-docx or similar libraries:** Parse and write DOCX XML manually. Extremely brittle, requires specialist knowledge of the OOXML spec, and produces inconsistent results when agents generate the XML content.

2. **Convert to Markdown or plain text, edit, and re-export:** Lose all tracked changes, comments, formatting, and structure in the round-trip. Unacceptable for legal/compliance use cases where revision history is part of the audit trail.

3. **Template-based generation (Jinja2 + docxtpl, etc.):** Pre-built templates populated with data. Works for simple, predictable outputs but cannot handle the dynamic, conversational, and iterative editing that agentic workflows require.

None of these solutions allowed an AI agent to intelligently read, understand, and make targeted edits to an existing complex Word document while preserving formatting, tracked changes, and document integrity.

---

## 4. Product Mechanics

Vespper exposes a DOCX MCP server that sits between an AI agent and Word documents. The core capability chain works as follows:

- **Ingestion:** The MCP server accepts a DOCX file and parses it into a structured, agent-friendly representation — stripping away XML verbosity and presenting document structure (sections, paragraphs, tables, styles, tracked changes) in a format that consumes far fewer tokens.
- **Agent interface:** The agent interacts with the document through clean MCP tool calls — read section, insert paragraph, accept/reject tracked changes, add comments — without ever seeing raw XML.
- **Output:** The MCP server reconstructs a valid, well-formed DOCX file from the agent's operations, including proper tracked changes markup so human reviewers see exactly what the agent modified.

The workflow targets the regulatory/compliance/legal agent use case specifically: an agent can take a contract template, fill in clause-level content, flag uncertain language with comments, and produce a tracked-changes document that a human lawyer reviews — exactly matching the existing review workflow rather than replacing it.

---

## 5. Key Wedge and Differentiation

The primary wedge is **MCP-native positioning**. By building specifically as an MCP server rather than a generic document API, Vespper aligns directly with how the enterprise agent ecosystem is being constructed. This is a product-distribution decision as much as a technical one.

Differentiation comes from three angles:

1. **Tracked changes as a first-class feature:** Vespper is apparently the only MCP that handles tracked changes — the single most important feature for any document that goes through human legal or compliance review. This is technically the hardest part of the OOXML spec to get right.

2. **Vertical focus on regulated industries:** Rather than building a generic document tool, Vespper has chosen the highest-value, highest-friction use cases (regulatory, compliance, legal) where the cost of getting document formatting wrong is existential for the workflow.

3. **Cost and performance framing:** The explicit messaging around token cost savings and performance improvements gives enterprise procurement teams a quantitative reason to adopt — especially relevant as enterprises begin auditing LLM API spend.

The risk is that this is a narrow infrastructure layer that Microsoft could deprecate by building native MCP support into Word itself. The defense is that Microsoft's enterprise document APIs have historically been slow to evolve and poorly suited to AI-native workflows.

---

## 6. Customer Profile

**Primary buyer:** Developer teams and technical product managers at companies building AI agents for regulated industries.

**Primary industries:** Legal tech startups, compliance automation vendors, insurance document processing, contract lifecycle management, financial services documentation.

**Secondary buyer:** Enterprise IT/AI teams inside law firms, banks, and compliance departments building internal agent tooling.

**Size profile:** Initially, venture-backed AI-native companies building vertical agent products (most likely M to 0M ARR companies that are growing fast and have budget for developer tools). Medium-term, enterprise procurement at financial institutions and law firms.

**Buyer signal:** Any team that has an existing agent product and is hearing "but can it output a real Word document with tracked changes?" from their customers.

---

## 7. Business Model and Pricing

Pricing structure is not disclosed publicly. Based on comparable developer infrastructure businesses, the most likely model is:

- **API usage-based pricing:** Metered on document operations (reads, writes, tracked change operations) or on document volume/size. Aligns with how teams budget for agent infrastructure.
- **Tiered SaaS:** A free or low-cost tier for individual developers/small teams, moving to per-seat or volume-based enterprise contracts.

The business model fits naturally into the API-first developer infrastructure playbook: land with individual developers via self-serve, convert to enterprise contracts as usage scales. High gross margins are achievable because the product is pure software infrastructure with minimal per-transaction cost.

Key metric to watch: whether Vespper charges on a per-operation basis (favoring high-volume use cases) or on a per-seat or per-document basis (favoring enterprise deals with predictable billing).

---

## 8. Competitive Landscape

**Direct competition is sparse today:**
- No well-known MCP specifically for DOCX editing with tracked changes exists at this scale.
- Generic document processing APIs (AWS Textract, Azure Document Intelligence) handle extraction but not agent-driven editing.
- python-docx and similar open-source libraries are the default — but require significant engineering to make agent-compatible.

**Indirect and emerging competition:**
- **Microsoft:** The most credible long-term threat. If Microsoft builds native MCP connectors for Word (a near-certainty within 2-3 years given their OpenAI partnership), it would commoditize the core use case. Vespper's defense must be speed of enterprise adoption and deep integration with existing agent workflows.
- **Generic MCP server marketplaces:** As the MCP ecosystem matures, other document tools (PDF, Google Docs) may build competing servers, diluting the moat.
- **Large document automation vendors (Conga, Ironclad, Docusign):** Have document infrastructure but are not MCP-native and are unlikely to move fast enough to capture the agent developer market.

The window is narrow — roughly 18 to 36 months before Microsoft or a well-funded startup closes this gap.

---

## 9. Expansion Path

Near-term (0-12 months): Deepen the DOCX capability set — richer tracked changes support, styles, tables, embedded objects, comment threading — and expand to additional agent frameworks beyond MCP (LangChain, CrewAI, AutoGen).

Medium-term (12-24 months): Expand the document format surface. XLSX (Excel) is the second most common enterprise document format with similar XML complexity and agent-compatibility issues. PDF generation (not just reading) is another adjacent problem.

Long-term: Become the standard document infrastructure layer for enterprise AI agents — the "Stripe for document I/O." If enterprise agent deployments scale as projected, every regulated industry will need a reliable, auditable, format-preserving document pipeline. Vespper could be the middleware that makes that possible across formats.

A potential acquisition path exists via the large document management and CLM (Contract Lifecycle Management) vendors who are racing to add AI capabilities and would benefit from a purpose-built agent integration layer.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR figures, customer names, or growth metrics are public. The launch and website suggest very early commercial stage (the website still says "COMING SOON" for the main product).
- **Token cost savings quantified:** The core value proposition (save on cost, improved performance) is asserted but not supported with benchmark data publicly.
- **Tracked changes technical depth:** It is unclear from public information whether the tracked changes feature handles complex revision scenarios (nested tracked changes, multi-author conflicts, accepting/rejecting specific revisions) or only simple cases.
- **Enterprise traction:** No named customers, case studies, or reference accounts are public. Given the F24 batch timing, it is likely pre-revenue or very early revenue.
- **Pivot history:** The YC launch URL references "24/7 AI on-call engineer" — a completely different product positioning — suggesting the company pivoted to the DOCX MCP concept during or after the YC batch. Understanding the pivot story and what they learned from the previous direction is critical.
- **Competitive timing:** The "COMING SOON" language on the website raises questions about product readiness and whether the MCP is in active production use.

---

## 11. Founder Interview Questions

1. Your YC launch was titled "24/7 AI on-call engineer" — a very different product. Walk me through the pivot to DOCX MCP: what specific signal or customer interaction triggered the change, and what did you learn from the prior product that you are applying here?

2. The "COMING SOON" text on your website suggests the product is not yet generally available. Where exactly is the product in its development lifecycle — what is the state of the MCP, and who are your first paying or design-partner customers?

3. Tracked changes in DOCX are notoriously complex — nested revision marks, multi-author conflicts, accepting/rejecting specific ranges. What level of tracked changes fidelity does your MCP currently support, and where have you hit hard technical limits?

4. You claim agents using your MCP see reduced token costs and improved performance. What are the actual numbers — how much smaller is your structured document representation versus raw XML, and what benchmark data do you have on output quality?

5. Microsoft is your most credible existential threat — they will almost certainly build native MCP connectors for Word. What is your plan to achieve sufficient enterprise entrenchment before that happens, and how long do you think you have?

6. The regulated industries you target (legal, compliance) have long enterprise sales cycles and strict vendor procurement requirements. How are you selling today — bottom-up developer adoption or top-down enterprise — and what does a typical deal look like?

7. Your team is two people. Dudu has Google/Viz.ai/SafeBreach engineering experience and Topaz has growth/product experience from Snyk and 99designs. Who is writing the DOCX parsing engine, and do you have the depth to handle the full complexity of the OOXML specification?

8. Beyond DOCX, what is your roadmap for other document formats (XLSX, PPTX, PDF)? Is the architecture designed to be format-agnostic from the start, or would each format require a separate engineering investment?

9. What does your pricing model look like, and what early signals do you have about willingness to pay — are developer teams paying per-operation, per-seat, or on some other model?

10. What would make this a billion-dollar company rather than a useful developer tool that gets acqui-hired or commoditized? What is the scenario where Vespper owns the entire document infrastructure layer for enterprise AI agents?
