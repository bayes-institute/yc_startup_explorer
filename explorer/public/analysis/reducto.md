# Investment Memo: Reducto

**Batch:** W24 (Winter 2024)
**Category:** AI Document Processing / Enterprise Infrastructure
**Stage:** Series B
**Location:** San Francisco, CA
**Team Size:** 30
**Website:** reducto.ai
**Funding:** Seed (Oct 2024) + $24.5M Series A led by Benchmark (Apr 2025) + Series B (Oct 2025)
**YC Group Partner:** Diana Hu
**Notable Customers:** Harvey, Scale AI, Vanta, Anterior, Benchmark, Doe, Gumloop, Stack AI, August, LEA, Elysian

---

## 1. Industry Reality and Underlying Pain

Documents are the dominant medium of enterprise information, and they are almost entirely inaccessible to AI systems without a high-quality parsing layer. Financial statements, legal contracts, medical records, insurance policies, regulatory filings, research papers, and supply chain documents contain the most valuable data in any enterprise -- but they arrive as PDFs, scanned images, and mixed-format files with tables, charts, handwriting, and non-standard layouts that naive OCR and text extraction tools cannot handle reliably. The failure modes are well-understood: bounding box errors, table structure corruption, missed figures, garbled multi-column layouts, and hallucinated content from low-quality extraction. For AI workflows and agents that depend on document data as an input, garbage-in-garbage-out is the core problem. A legal AI that misreads a contract clause, a medical AI that misparses a lab result, or a financial AI that corrupts a table structure is not merely inaccurate -- it is a liability. The enterprise AI opportunity, across virtually every vertical, runs through document parsing, and the parsing problem is still largely unsolved at production quality.

---

## 2. Why This Problem Deserves a Company Now

Two forces converged to make this the right moment. First, the emergence of agentic AI workflows in 2023-2024 created acute demand for reliable document input layers. When AI systems are making autonomous decisions based on document content, the tolerance for parsing errors drops to near-zero. A chatbot that occasionally misreads a document is annoying; an agent that acts on a misread clause has real financial or legal consequences. Second, the compute and model capacity to build a genuinely superior parsing system -- one that understands layout semantics, not just character sequences -- became available. The combination of vision-language models, custom in-house models, and frontier model capabilities allows Reducto to build a parsing system that reads documents the way a human would. The 5 billion pages processed figure suggests they have achieved scale that validates the market timing.

---

## 3. What Customers Did Before

Before Reducto, enterprises and AI teams used a fragmented set of inadequate tools. Legacy OCR (Textract, ABBYY, Tesseract) extracted characters but had no understanding of document structure. Adobe PDF parsing APIs handled well-formed PDFs but failed on scanned documents and complex layouts. First-generation AI document tools (Unstructured, LlamaParse, Azure Document Intelligence) improved on legacy OCR but still produced unreliable structured output for complex documents. Most AI teams building document workflows spent significant engineering time on parsing preprocessing -- cleaning, normalizing, and correcting extraction errors before the data could be used by their AI systems. For high-stakes verticals (legal, medical, financial), teams built custom parsing pipelines with significant manual review overhead.

---

## 4. Product Mechanics

Reducto is an API-first platform for document parsing and extraction that combines custom in-house models with frontier vision-language models to produce structured, reliable output from any document type. The platform capabilities span: (1) high-fidelity parsing of PDFs, scanned images, and mixed-format documents, preserving table structure, figure captions, and layout semantics; (2) configurable structured extraction -- returning data in specified JSON schemas, not just raw text; (3) agentic document workflows -- not just parsing but multi-step document understanding tasks (compare two contracts, extract and normalize data across a batch, identify anomalies); (4) enterprise deployment options including cloud and fully air-gapped environments for data-sensitive customers; (5) MCP (Model Context Protocol) support for integration with AI agent frameworks; (6) SOC II and HIPAA compliance with zero data retention. The developer-first API model (make your first API call in minutes, Standard tier for immediate access) drives bottoms-up adoption from AI teams who then become advocates for enterprise procurement.

---

## 5. Key Wedge and Differentiation

The wedge was AI teams -- specifically, the engineering teams at AI-first companies (Harvey, Scale AI, Vanta) who needed a parsing layer they could trust in production. By winning the most demanding AI builders as customers first, Reducto established quality benchmarks and case studies that are compelling to enterprise buyers. The differentiation is accuracy on complex documents: the claim that Reducto reads documents the way a human would reflects a genuine technical achievement in preserving layout semantics, table structure, and cross-reference relationships that simpler extraction tools destroy. The secondary differentiation is the enterprise deployment model: air-gapped deployment for data-sensitive industries eliminates competitors who only offer cloud SaaS. The 5 billion pages processed creates a data flywheel -- the volume of parsing jobs generates training signal that improves model accuracy, creating compounding advantage over newer entrants.

---

## 6. Customer Profile

Reducto has demonstrated success across two customer archetypes. The first is AI-first companies building document-heavy products: Harvey (legal AI), Vanta (compliance automation), Anterior (prior authorization), Doe (AI agent command center), Gumloop (AI workflow builder), Stack AI (enterprise AI workflows). These buyers are technical, fast-moving, and adopt via bottoms-up API trials before expanding to enterprise contracts. The second is incumbent enterprises deploying AI: Scale AI (public sector document processing), Benchmark (investment platform), LEA (registered investment advisors), Elysian (insurance claims). These buyers require compliance certifications (SOC II, HIPAA) and come through enterprise sales cycles. The diversity of customer types -- from seed-stage AI startups to large financial institutions -- is a strong signal of broad applicability.

---

## 7. Business Model and Pricing

Reducto operates a tiered SaaS model with a developer-accessible entry point. Publicly disclosed tiers include Standard (pay-as-you-go, immediate API access), Growth, and Enterprise. The pay-as-you-go model for Standard tier suggests volume-based pricing -- likely per page or per API call. Enterprise tier is contact-based, reflecting negotiated contracts for large volumes and custom deployment requirements. The air-gapped deployment option likely commands a significant premium. Given the $24.5M Series A led by Benchmark in April 2025 and a Series B in October 2025, the company has demonstrated the revenue trajectory needed to support two institutional rounds in under 12 months -- suggesting ARR growth meaningfully above the W24 cohort average. At 30 team members, the company has been aggressively investing in product and go-to-market.

---

## 8. Competitive Landscape

The document AI space has attracted heavy investment. Competitors include: Unstructured (open-source, API available), LlamaParse (LlamaIndex parsing layer), Azure Document Intelligence (Microsoft managed service), Amazon Textract, Google Document AI, Mathpix (STEM document specialization), and various built-in parsers in LlamaIndex and LangChain. Enterprise-focused competitors include ABBYY (legacy OCR with enterprise contracts) and newer entrants like Aryn, Docugami, and Instabase. The clear differentiators for Reducto are: accuracy on complex documents validated by demanding AI-first customers, air-gapped deployment capability, and the breadth of agentic document workflows beyond simple parsing. The risk is that frontier model providers (Anthropic, Google, OpenAI) improve native document understanding to the point where a specialized parsing layer is no longer necessary -- but the complexity of production enterprise document workflows suggests this is not imminent.

---

## 9. Expansion Path

Reducto expansion path is from parsing API to full agentic document platform -- a journey they appear to already be executing. The near-term expansion is adding more agentic workflow capabilities on top of the parsing foundation: comparison agents, extraction agents, classification agents, and anomaly detection agents that go beyond raw parsing. The medium-term expansion is vertical-specific solutions: pre-built document workflow agents for legal (contract review), healthcare (prior auth, clinical documents), financial services (filings, statements), and insurance (claims, policies). The long-term opportunity is becoming the document intelligence layer that every enterprise AI system depends on -- the Stripe of document processing. The MCP protocol support positions Reducto to be callable from any AI agent framework, embedding them as infrastructure in the agentic AI stack.

---

## 10. What Is Missing from Public Data

Key unknowns: (1) current ARR and growth rate -- two institutional rounds in 2025 suggest strong metrics but specifics are undisclosed; (2) gross margins -- the combination of custom in-house models and frontier model API calls creates a cost structure that is critical to understand; (3) net revenue retention -- whether AI-first startup customers are expanding usage as their platforms scale; (4) the specific technical architecture of the in-house models versus frontier model usage (what percentage of tasks run on each, and what the cost trade-offs are); (5) whether air-gapped deployment is revenue-generating today or pipeline; (6) Series B size and lead investor, which would signal the growth stage valuation and investor confidence; (7) churn dynamics -- whether the developer-first adoption motion creates sticky enterprise relationships or high turnover.

---

## 11. Founder Interview Questions

1. You have processed 5 billion pages -- what is the single hardest document type or layout challenge that your current system still fails on, and what is the plan to solve it?
2. Frontier models (Claude, GPT-4o, Gemini) are getting better at native document understanding -- what is your honest assessment of the timeline before a frontier model natively matches your parsing accuracy, and what does your business look like if that happens?
3. You raised a Series A led by Benchmark in April 2025 and a Series B in October 2025 -- what was the ARR growth between those two rounds, and what metric triggered the decision to raise Series B so quickly after Series A?
4. Harvey, Scale AI, and Vanta are marquee customers -- are these primarily volume-based API relationships, or enterprise contracts with committed spend, and how does the contract structure differ between AI-first startup customers and traditional enterprise customers?
5. The air-gapped deployment capability is a significant differentiator for regulated industries -- how many of your current customers require air-gapped deployment, and what premium do you charge?
6. Your gross margins are critical to understanding the business -- approximately what percentage of your cost of revenue is frontier model API calls versus infrastructure versus in-house model compute?
7. What is the net revenue retention rate across your customer base, and how does it differ between your AI-first startup segment and your enterprise segment?
8. You are expanding from parsing to agentic document workflows -- how do you avoid scope creep into AI agent platform territory and maintain a clear boundary with customers who build their own agents on top of your parsing layer?
9. What is Raunak CTO vision for the in-house model strategy -- are you building proprietary document understanding models as a core long-term differentiator, or is the in-house model component a cost optimization layer?
10. With 30 people at Series B stage, how is the team structured between engineering, sales, and customer success, and what is the primary hiring focus for the next 12 months?
