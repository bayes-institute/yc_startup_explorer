# Extend (extend.ai) — VC Analyst Investment Memo

**YC Batch:** W23
**Headquarters:** New York City, NY
**Category:** Document Processing Infrastructure / AI Developer Tools / B2B
**Team:** 25
**Website:** https://www.extend.ai/
**Funding:** $17M Series A (June 2025)
**YC Partner:** Brad Flora
**Data Confidence:** High — website accessible, Series A announced, customer testimonials available

---

## The Industry Reality and Underlying Pain

Documents are the load-bearing walls of enterprise operations. Contracts, loan applications, insurance claims, medical records, financial statements, invoices, regulatory filings — the critical decisions of every large organization flow through documents before they flow through software. For decades, the infrastructure to read these documents programmatically was good enough for narrow structured cases: pull an invoice total from a standard PDF, extract a date field from a form with a fixed layout. It was never adequate for the hard stuff.

The hard stuff is the vast majority of real documents in production. A legal contract with nested tables and margin annotations. A financial statement scanned from paper with variable column widths. An insurance policy where the critical exclusion clause is three footnotes deep. A loan application package with 40 different document types from 40 different institutions, each formatted differently. Standard OCR libraries like Tesseract or AWS Textract were built to extract text accurately, not to preserve the structural relationships that make text meaningful. A number extracted from the wrong column of a table is worse than no extraction at all.

The emergence of AI agents in enterprise workflows has raised the stakes from inconvenience to operational risk. In 2020, a poorly parsed invoice meant a human had to re-key a number. In 2025, a poorly parsed invoice in an automated accounts payable pipeline means a wrong payment executed without human review. As AI takes over more decision-making from document inputs, the accuracy and reliability of document processing becomes production-critical infrastructure — the equivalent of the database layer for structured data, now needed for unstructured data.

The compounding problem is that enterprises deploy AI agents faster than they solve the document parsing layer underneath. The result is a category of quietly failing AI initiatives: agents that work beautifully in demos on clean test documents and degrade badly in production against real-world document chaos.

---

## Why This Problem Deserves a Company, and Why Now

Three technical shifts have converged to make this moment the right one for purpose-built document infrastructure.

First, specialized vision models have arrived. For years the approach to document parsing was to apply general-purpose OCR and then use a language model to reason about the extracted text. The problem is that the model never saw the original layout — tables rendered as comma-separated text, spatial relationships lost, reading order scrambled. Specialized vision models trained specifically on document layouts can now understand the structural meaning of a document, not just its textual content. This is a qualitatively different capability.

Second, the cost of AI pipeline failures has risen sharply. When AI agents were experimental, a parsing error was a learning opportunity. When AI agents are handling real transactions, real compliance filings, and real customer interactions, a parsing error is a liability event. This shifts document processing from a performance improvement to a must-have reliability guarantee — a very different purchasing motion.

Third, the AI application layer is maturing and specializing. The era of using a general LLM for everything is giving way to specialized infrastructure for each layer of the AI stack. Just as the web application era produced specialized infrastructure for databases, queues, caches, and search, the AI era is producing specialized infrastructure for embeddings, vector storage, model serving, and document processing. Extend is positioned to own that layer.

The Series A raise of $17M in June 2025, with 25 employees and processing millions of pages per day, confirms that market pull is real and growing rapidly.

## What Customers Did Before

Enterprise teams faced with hard document parsing challenges had five paths before Extend, all of which were inadequate:

1. **Standard OCR (Tesseract, AWS Textract, Google Document AI).** These tools extract text with reasonable accuracy on clean structured documents. On complex layouts — mixed columns, embedded tables, handwritten annotations, scanned images, non-standard reading orders — error rates climb to levels requiring human review of a large fraction of outputs. Not a production solution for high-volume pipelines.

2. **Custom in-house ML models.** Large enterprises with ML teams sometimes built document-specific extraction models trained on their own document types. The cost is enormous: months of labeled data collection, model training, infrastructure, and maintenance. When document formats change, the model breaks. When a new document type appears, the process starts over.

3. **General-purpose LLM APIs with custom prompting.** The most common approach for engineering teams in 2023-2024: paste document text into a prompt, ask the model to extract fields. This works on simple documents. On complex ones, accuracy is unpredictable, hallucination risk is significant, there is no validation layer, no schema management, no version control, no cost optimization, no orchestration for multi-step pipelines.

4. **Enterprise document processing vendors (ABBYY, Kofax, OpenText).** These legacy platforms were built before LLMs existed, optimized for rigid pre-defined templates, and priced for large enterprise IT procurement cycles. They are expensive, slow to adapt to new document types, and require professional services to configure.

5. **Ignoring the problem.** Many AI initiatives simply use whatever text extraction is available and tolerate the accuracy loss. This creates silent errors that compound over time in automated pipelines.

---

## Product Mechanics

Extend is best described as a document processing cloud: a batteries-included infrastructure layer handling every step from raw document input to structured validated output.

The core capability is a family of specialized vision models that read documents as documents — preserving layout, table structure, reading order, and field relationships that general models destroy. These models power the extraction API customers integrate into their AI pipelines.

**Composer** is an optimization agent that takes examples — a handful of real documents with desired outputs — and automatically refines the extraction schema and prompts to maximize accuracy. This eliminates weeks or months of manual prompt engineering.

**Multi-pass review agent** runs after extraction and flags outputs with uncertainty scores above a threshold. Errors are caught before reaching production, not discovered by downstream failures.

**Processing modes** allow customers to tune the cost-accuracy-latency tradeoff: low-latency mode for real-time use cases, cost-optimized mode for bulk jobs, maximum-accuracy mode for high-stakes precision requirements.

**Orchestration layer** handles multi-step pipelines — parse, split, extract, validate, route — with versioning and durability. Complex document workflows can be built without custom infrastructure.

**Studio interface** allows domain experts (underwriters, compliance officers, claims adjusters) to iterate on schemas, run evaluations, and catch regressions without writing code. This is a critical unlock for enterprises where the people who understand the documents are not the people who write the code.

**RealDoc-Bench** is Extend's internally developed benchmark, testing on 581 production documents and 1,359 prompts, measuring field-level answer accuracy across real-world complex layouts. This creates credibility and is the standard against which Extend demonstrates superiority over competitors.

## Key Wedge: The Accuracy-Reliability Stack

Extend's most durable advantage is not a single feature but a stack of capabilities that create compounding reliability: specialized models + automatic optimization + pre-production validation + multi-modal processing mode selection + production orchestration + human-in-the-loop studio tooling.

Each competitor can credibly claim one or two of these capabilities. Nobody has assembled the full stack into a coherent developer-facing product. The customer quote — "Extend outperformed every solution we tested — other vendors, open source, and even foundation models. It now powers key document workflows across 30,000 customers" — suggests that accuracy superiority on hard documents is already translating into enterprise displacement of alternatives.

The RealDoc-Bench benchmark is a category-defining move if they can make it the industry standard for evaluating document processing. Whoever defines the benchmark shapes the conversation — the same playbook used by SWE-bench for software engineering agents and MMLU for general capability.

---

## Customer Profile

**Primary buyer:** Engineering teams at companies with AI pipelines that depend on document inputs. The decision-maker is typically a founding CTO or VP Engineering at a Series B-D AI-first company, or a platform engineering lead at a large enterprise running an AI initiative.

**Primary user:** ML engineers and AI platform engineers building and maintaining document processing pipelines. Secondary users are domain experts (underwriters, compliance analysts, claims processors) using the Studio interface.

**Highest-value verticals:**
- **Fintech/lending:** Loan applications, financial statements, tax documents, bank statements. The 30,000-customer financial platform testimonial anchors this vertical.
- **Insurance:** Claims documents, medical records, policy documents, damage reports.
- **Healthcare:** Clinical notes, lab reports, prior authorization forms, discharge summaries.
- **Legal:** Contracts, regulatory filings, due diligence documents.
- **Logistics/supply chain:** Invoices, bills of lading, customs documents.

---

## Business Model and Pricing

Extend operates as a usage-based API business with enterprise contracts for larger accounts.

**Usage-based tier:** Priced per page processed, with volume discounts. Multiple processing modes at different price-per-page points allow customers to optimize cost for different document types.

**Enterprise contracts:** For large organizations processing millions of pages monthly, annual contracts with committed volume, SLAs, dedicated infrastructure, and enterprise security features (SOC 2, data residency requirements).

**Gross margin profile:** High — once the model infrastructure and optimization pipeline is built, marginal cost per page is primarily compute, which declines over time as models improve. Software gross margins of 70-80% are achievable at scale.

---

## Competitive Landscape

| Competitor | Type | Gap vs. Extend |
|---|---|---|
| AWS Textract / Google Document AI | Cloud OCR | Commodity text extraction, no intelligence layer, no production tooling |
| Azure Document Intelligence | Cloud OCR | Microsoft ecosystem lock-in, general-purpose, less accurate on hard layouts |
| Unstructured.io | Open-source extraction | No validation, no optimization agent, requires self-hosting |
| LlamaIndex / LangChain parsers | LLM framework utilities | Building blocks, not a production system |
| Reducto | Direct competitor | Smaller team, narrower feature set, less benchmark credibility |
| Sensible | Direct competitor | More template-based, less vision-model native |
| Docugami | Direct competitor | Enterprise-focused, narrower document type coverage |
| Foundation model APIs (OpenAI, Anthropic) | General LLMs | No document specialization, no production tooling, hallucination risk on complex layouts |
| ABBYY / Kofax | Legacy enterprise | Pre-LLM technology, rigid templates, expensive and slow |

The most important competitive risk is that foundation model providers build document processing as a native API capability. Extend's defense: (1) specialized models that outperform general models on complex layouts, (2) the production tooling layer (Composer, validation, orchestration, Studio) which general APIs do not provide, and (3) the RealDoc-Bench benchmark which creates trust that general-model approaches cannot match.

---

## What Is Missing from Public Data

- **ARR and growth rate** — processing millions of pages per day suggests meaningful scale, but revenue is unknown.
- **Pricing structure** — no public pricing; important for understanding unit economics and enterprise deal size.
- **Eli Badgio's background** — the co-founder bio is minimal. Understanding his role and expertise would clarify team completeness.
- **Specific customer names** — the 30,000-customer financial platform reference is compelling but anonymous.
- **Model architecture details** — whether Extend's specialized vision models are fine-tuned from foundation models or purpose-trained from scratch affects both performance ceiling and cost structure.
- **Churn and net dollar retention** — for a usage-based business, expansion revenue is the key health metric.

---

## Expansion Path

**Phase 1 (current):** Establish leadership in fintech, insurance, and healthcare document processing. Win the developer API market with accuracy superiority and production tooling.

**Phase 2:** Expand into the enterprise platform market — large corporations building internal AI agents across departments, all of which involve documents. Extend's Studio interface enables non-engineering teams to configure and maintain their own pipelines.

**Phase 3:** The document processing cloud becomes the data layer for enterprise AI broadly. Every enterprise AI initiative that touches documents runs on Extend. This is the database-equivalent positioning: not the AI itself, but the essential infrastructure underneath it.

**Product expansion:** Natural extensions include document classification, automated workflow routing, document-level validation against external data sources, and document generation (closing the loop from extraction to authoring).

**Geographic expansion:** Current focus appears US-centric. The enterprise document processing opportunity is global — UK, EU financial services, Asia-Pacific fintech and insurance markets all have massive document processing needs.

## Ten Founder Interview Questions

1. You have raised a $17M Series A and are processing millions of pages per day. What does ARR look like today, and what is the year-over-year growth rate? Is growth accelerating or stabilizing as the market becomes more competitive?

2. The customer testimonial mentions powering document workflows for 30,000 customers of a single financial platform. Is most of your volume concentrated in a small number of large platform customers, or distributed across many direct enterprise customers? How does this concentration affect go-to-market strategy and revenue risk?

3. Foundation model providers — particularly Anthropic and Google — are aggressively improving their multimodal document reading capabilities. At what point does their native capability become good enough that customers stop paying for a specialized layer, and what specifically in your product survives that threat?

4. RealDoc-Bench is your internal benchmark. How are you working to make it an industry standard rather than a marketing claim? Are third parties independently validating results, and are competitors publishing scores against it?

5. Composer (the optimization agent) automatically improves extraction schemas from customer examples. How do you handle the IP and privacy implications of using customer documents and desired outputs to improve your models? Is there risk that one customer's proprietary document formats train capabilities that benefit competitors?

6. What is the typical sales cycle and deal size for a new enterprise customer? Is the buying motion driven by an engineering team trying a self-serve API, or by a top-down enterprise procurement process?

7. For a team of 25 people at the Series A stage, what is the headcount allocation between research (model quality), product/engineering (tooling and infrastructure), and go-to-market? Where is the next $5M of the $17M being deployed?

8. Kushal, you previously cofounded Stir (creator fintech, hundreds of millions in payment volume). What specifically did you learn about building production financial infrastructure that informs how you have built Extend's reliability and error-handling guarantees?

9. The Studio interface targets domain experts who are not engineers. What percentage of your current customers have non-engineers actively using Studio, and what does the adoption pattern look like after onboarding?

10. If a major cloud provider decided to build a direct competitor to Extend with unlimited resources, what specifically would take them 12-24 months to replicate, and what is your plan to stay ahead during that window?
