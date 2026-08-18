# Investment Memo: Paper Instruments
**Batch:** P25 | **Stage:** Early | **Category:** LLM Post-Training / AI for Knowledge Work
**Team:** 3 | **Location:** San Francisco | **Website:** paperinstruments.com
**YC Partner:** Diana Hu
**Formerly:** The LLM Data Company

---

## 1. Industry Reality and Underlying Pain

Knowledge workers in high-stakes domains -- strategy consultants, investment bankers, lawyers, private equity analysts, equity researchers -- produce long-form analytical work that requires synthesis across large document sets, precise citations, complex calculations, and nuanced judgment. Current general-purpose LLMs are not reliable enough for this work. The failure modes are specific: they generate plausible-sounding numbers from language prediction rather than computing them from source data, they hallucinate citations, they struggle with long-horizon tasks that require maintaining coherent analytical state across hundreds of pages of research, and they cannot reliably navigate the file formats (Word, PowerPoint, Excel) that dominate knowledge work output.

The productivity opportunity is enormous. A senior analyst at a consulting firm or investment bank spends 60-70% of their time on information retrieval, synthesis, and document production that is, in principle, automatable. But the trust threshold for deploying AI on consequential work is very high, and general-purpose models do not clear it consistently. The bottleneck is not AI capability in general -- it is AI capability that is verifiable, auditable, and domain-specific enough to be trusted on high-stakes output.

---

## 2. Why This Problem Deserves a Company Now

Three things are happening simultaneously. First, post-training techniques (RLHF, reinforcement learning from verifiable outcomes, domain-specific fine-tuning) have matured to the point where small teams with moderate compute can produce models that outperform general-purpose frontier models on specific tasks. Paper Instruments demonstrated this with Kos-1, a state-of-the-art medical model, and later Kos-1 Experimental (scaling RL to a 1T parameter agentic prior). Second, agent harnesses -- the scaffolding that allows LLMs to use tools, maintain state, and produce durable artifacts -- have become sophisticated enough to support long-horizon knowledge work tasks. Third, the document formats that knowledge workers actually use (Word, PowerPoint, Excel) have remained largely agent-hostile: existing libraries for these formats are designed for human-written code, not for agent-generated edits that need to be safe, inspectable, and verifiable.

Paper Instruments is attacking all three problems simultaneously: building the post-trained models (Inkwell), the agent harness (Feather), and the document manipulation infrastructure (Paper Office).

---

## 3. What Customers Did Before

Knowledge workers in high-stakes domains have had essentially two options:

1. **General-purpose LLMs with prompt engineering:** Use ChatGPT, Claude, or Gemini for drafting and synthesis, with heavy human review and verification of every claim, calculation, and citation. This captures some productivity but the trust gap means humans cannot delegate confidently.
2. **Specialized tools by workflow:** A patchwork of tools -- Bloomberg Terminal for financial data, research databases for source retrieval, Excel for calculations, Word for drafting -- with humans as the integration layer between all of them.

What does not exist is a single system that can receive a research task, retrieve from authoritative sources, run calculations against actual data, maintain analytical coherence across a long document, and produce a verifiable output in the file formats the client expects. Paper Instruments is building this.

---

## 4. Product Mechanics

Paper Instruments is building a vertically integrated stack for knowledge work:

**Paper Office (available now, open-source):** Agent-first forks of python-docx, python-pptx, and openpyxl that make document edits safe, inspectable, and verifiable for AI agents:
- paper-docx: Whole-document traversal, structure-aware search, tracked edits, atomic refusals (the agent refuses to make an edit it cannot safely complete), narrow saves, verified redlines, cross-document composition
- paper-pptx: Inheritance-aware inspection, anchored formatting-preserving edits, relationship-safe slide composition, deterministic deck diffs
- paper-xlsx: Bounded package changes, reference-aware structural edits, atomic refusals, machine-readable workbook maps, LibreOffice-backed recalculation and certification

**Feather (coming soon):** Agent harness built specifically for knowledge work. Designed for high-stakes, long-horizon tasks in consulting, banking, law, private equity, and business operations.

**Inkwell (coming soon):** A series of models post-trained end-to-end in Feather for long-horizon knowledge work. These models are trained with Paper Office libraries in harness -- eliminating the gap between training environment and inference environment.

**Research output:** DiligenceBench (equity research agent evaluation across 143 public companies, 16 models, 5,428 rubric criteria with negative weights for active errors), collaboration with Perplexity on DRACO (frontier evaluations for deep research), Kos-1 (SOTA medical model), Kos-1 Experimental (env-free RL on a 1T parameter agentic prior), and methodology papers on rubric judge design and training/inference mismatch.

---

## 5. Key Wedge and Differentiation

The core insight is vertical integration of the training loop. By training Inkwell models with Paper Office libraries and the Feather harness in the loop, Paper Instruments eliminates the gap between how models are trained and how they are deployed. Most current models are trained on text and deployed in agentic contexts with tools -- the mismatch creates reliability problems that show up as hallucinations, incorrect tool calls, and inconsistent behavior. Paper Instruments is solving this at the training level, not at the prompt engineering level.

The DiligenceBench research is also strategically significant. Publishing a rigorous benchmark for equity research performance serves multiple purposes: it establishes credibility with the target customer (financial services professionals), it creates a standard against which Inkwell models can be publicly evaluated, and it generates inbound from researchers and practitioners who care about the problem. The benchmark design is sophisticated (5,428 rubric criteria, negative weights for active errors, GPT-5.5 as judge) and signals that the team understands evaluation rigor, not just model training.

The results across 16 models show that domain-specific tooling (the H3 Finance harness) lifts performance for every model tested. The DiligenceBench data shows a median lift of +2.9 rubric points from domain-specific tooling, with the weakest models benefiting most. This empirically supports the thesis that purpose-built infrastructure for knowledge work matters independent of base model capability.

The open-source Paper Office libraries are a community distribution mechanism: practitioners who use paper-docx and paper-pptx to solve document manipulation problems become aware of and interested in Feather and Inkwell when those ship.

---

## 6. Customer Profile

**Primary target:** High-stakes knowledge workers in strategy consulting (analysts and associates at major and boutique consulting firms), investment banking (analysts doing deal diligence and pitch book production), private equity (deal sourcing, portfolio monitoring, exit analysis), equity research (buy-side and sell-side analysts), and corporate legal (contract review, regulatory analysis).

**Secondary target:** Enterprise teams in financial services, healthcare, and professional services who need AI assistance on document-intensive work but cannot use general-purpose AI due to accuracy and auditability requirements.

**Research and developer community:** The DiligenceBench publication and Paper Office open-source libraries attract ML researchers and practitioners building similar systems, creating a bottom-up community distribution channel that compounds over time.

---

## 7. Business Model and Pricing

**Current state:** Revenue model is not publicly disclosed. The company appears to be in research and development mode, with Paper Office as the first open-source distribution mechanism.

**Likely model:** API access to Inkwell models (usage-based, per-token pricing competing with or complementing frontier providers), plus enterprise contracts for Feather deployments at consulting firms, banks, or PE firms. The Kos-1 medical model suggests prior experience with domain-specific model licensing or API revenue.

**Strategic consideration:** The company previously operated as The LLM Data Company with a workspace for evaluations product. The pivot to post-training and the Paper Instruments brand suggests a deliberate repositioning toward model training and domain-specific AI. This pivot history is worth understanding -- it indicates the team is willing to change direction based on evidence, which is generally positive, but also raises questions about what they learned and what they left behind.

---

## 8. Competitive Landscape

| Competitor | Approach | Paper Instruments Difference |
|---|---|---|
| OpenAI / Anthropic / Google | General-purpose frontier models | Not domain-optimized; training/inference mismatch for knowledge work |
| Harvey (legal AI) | Domain-specific AI for law | Single-vertical; no document manipulation primitives; no open research |
| Glean / Guru | Enterprise knowledge retrieval | Not a model company; no post-training layer; no document generation |
| Scale AI | Training data and evaluation services | Not a model deployer; no product for end users |
| Elicit / Consensus | Research AI for academia | Different domain and document types |

The most challenging competitive dynamic is that frontier model providers are actively fine-tuning their models for professional domains and may release models that are competitive with Inkwell without the need for a separate provider relationship. The counter-argument is specialization: Paper Instruments trains on knowledge work tasks with specific tooling in harness, creating a tighter and more reliable performance distribution on the narrow set of tasks that matter for their customers.

---

## 9. Expansion Path

**Near-term:** Ship Feather and Inkwell. Establish first paid customer deployments in financial services or consulting. Publish additional benchmark results establishing Inkwell performance on DiligenceBench relative to general-purpose models.

**Medium-term:** Expand the Inkwell model series to additional knowledge work verticals (legal, consulting, corporate development). Build out the Feather harness into a full-featured research environment that a senior analyst would use as their primary tool.

**Long-term:** Become the model layer and agent infrastructure that professional services firms use for AI-assisted knowledge work -- the domain equivalent of what Anthropic is to general-purpose AI. The Paper Office open-source project creates a community and a data flywheel that reinforces the model training advantage over time.

---

## 10. What Is Missing from Public Data

- Revenue model and any existing commercial traction are not disclosed.
- The transition from The LLM Data Company to Paper Instruments is not fully explained -- what did the prior product do, what traction did it have, and why did they pivot?
- Compute budget and training costs for Inkwell are unknown -- post-training frontier-scale models requires significant compute investment that may not be covered by YC funding alone.
- Feather and Inkwell are described as coming soon with no timeline for general availability.
- The relationship with Perplexity (DRACO collaboration) is not fully explained -- is this a commercial partnership, a research collaboration, or a signal of potential strategic alignment?

---

## 11. Founder Interview Questions

1. You pivoted from The LLM Data Company (evals workspace) to Paper Instruments (post-training plus agent harness plus document tooling). What did you learn from the first product that drove the pivot, and what customers or revenue, if any, did you carry over?
2. Post-training frontier models requires meaningful compute. What is your current compute setup, what does it cost per training run, and how are you funding it -- out of YC funding, grants, or something else?
3. Feather and Inkwell are described as coming soon. What is the specific timeline for each, and what is the gating factor -- compute, data, engineering resources, or something else?
4. DiligenceBench is impressive research. Have you had inbound from financial services firms or banks as a result of publishing it, and have any of those converted to paying customers or design partners?
5. The Kos-1 medical model suggests prior experience training domain-specific models at scale. Did Kos-1 generate any revenue or commercial relationships, and what happened to it?
6. You are post-training models for knowledge work. What is the specific training data strategy -- are you licensing proprietary professional documents, synthesizing training data, or using a different approach?
7. Paper Office is open-source. What is the current adoption level -- downloads, GitHub stars, active users -- and are any of those users becoming early Feather or Inkwell customers?
8. Who is the primary buyer persona for Feather deployments at a consulting firm or bank -- an individual analyst purchasing independently, a team lead, or a technology and AI procurement team?
9. How do you think about the risk that Anthropic or OpenAI release a knowledge-work-optimized model that performs as well as Inkwell on DiligenceBench, eliminating your model differentiation?
10. Diana Hu is your YC group partner. Has she opened specific connections in the financial services or consulting sector that are on the path to becoming customers?
