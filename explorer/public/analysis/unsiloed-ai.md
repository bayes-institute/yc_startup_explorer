# Investment Memo: Unsiloed AI

**Batch:** F25 | **Stage:** Pre-seed / Early | **Team:** 2 | **Location:** San Francisco, CA
**Category:** AI Infrastructure / Document Parsing API | **Status:** Active

---

## 1. Industry Reality and Underlying Pain

Enterprise AI adoption is blocked at the data ingestion layer. The promise of RAG pipelines, autonomous agents, and intelligent document workflows collapses when the underlying parsing is inaccurate. The documents organizations actually care about — financial filings, insurance policies, engineering schematics, clinical trial reports, legal contracts — are inherently multimodal. They contain structured tables with merged cells, embedded charts, handwritten annotations, scanned pages with low DPI, multi-column layouts, and mathematical notation. Generic LLMs applied to these documents as a parsing layer produce hallucinated structure and dropped content. Traditional OCR engines (AWS Textract, Azure Document Intelligence) were designed for simpler layouts and fail on anything requiring spatial reasoning or context across a full page.

The consequence is concrete: Unsiloed's own data point — fewer than 10% of document AI projects reach production — aligns with enterprise AI deployment statistics. Teams spend six or more months stitching together LLM calls, fallback OCR, post-processing scripts, and manual QA pipelines, only to find the output still unreliable enough to block downstream automation. Enterprises either abandon the project or hire expensive ML engineering teams to maintain fragile custom solutions indefinitely.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in 2024-2025 to make this a fundable infrastructure layer.

First, the economic justification for document AI is now overwhelming. The combination of capable LLMs and enterprise willingness to pay for automation created massive demand for document-to-structured-data pipelines. But adoption created exposure to the parsing accuracy problem at scale.

Second, vision-language models matured enough to apply genuinely to document understanding. Prior to 2023, multimodal approaches to document parsing were largely theoretical. By 2025 they are practical. A team with the right kernel-level and model engineering skills can now build parsing infrastructure that was impossible three years ago.

Third, the market demonstrated that generic solutions are insufficient. LlamaIndex's LlamaParse, Unstructured, and Reducto are all real companies with real revenue, validating market demand — but Unsiloed's benchmark data shows they score 14 to 48 points below Unsiloed on the standard olmOCR-Bench evaluation. There is a clear performance gap to exploit while incumbents are distracted.

---

## 3. What Customers Did Before

Before Unsiloed AI, engineering teams assembling document AI pipelines had three options:

**Generic OCR APIs** (AWS Textract, Azure Document Intelligence, Google Document AI): Fast to integrate but optimized for simple forms and invoices. Textract scores 40.2 and Azure DI scores 48.7 on olmOCR-Bench — failing on roughly half of real-world complex documents.

**LLM-as-parser** (passing raw PDFs to GPT or Claude directly): Higher accuracy on clean documents, expensive per page, poor on scanned material, inconsistent on tables, and requiring substantial post-processing. GPT-5.5 scores 84.6 and Claude Opus 4.7 scores 81.9 on the benchmark.

**Dedicated document AI platforms** (LlamaParse at 73.5, Unstructured at 39.9, Reducto at 66.0): Purpose-built but still materially below Unsiloed's 88.0 on the same benchmark. These required weeks of integration and ongoing maintenance contracts.

In all cases, teams wrote custom chunking logic, handled table extraction failures manually, and maintained fallback pipelines. Cost was measured in engineering time, delayed production timelines, and degraded RAG quality affecting every downstream application.

---

## 4. Product Mechanics

Unsiloed AI operates as an API-first infrastructure layer. The core product is a parsing API that accepts multimodal documents and returns structured, LLM-ready output.

**Attention-guided heatmaps**: The model reads a page as a human reader would — identifying typed regions (tables, figures, signatures, handwriting, body text) and concentrating compute on high-value zones like numerical columns, merged cells, and section headers.

**Multi-page coherence**: Tables spanning pages are reunified; split rows rejoin; clause hierarchies are preserved across page breaks. This is technically difficult and where simpler systems systematically fail.

**Benchmark performance**: #1 rank on olmOCR-Bench (1,403 PDFs, 8,413 unit tests across 7 document categories) with an 88.0 deterministic pass-rate. Semantic correctness reaches 94.8 when LLM-as-judge evaluation strips out string-level false negatives (formatting variants that produce identical rendered output).

**Per-category strengths**: Leads or ties for first in ArXiv Math (90.5), Long/Tiny text (93.7), Multi-Column reading order (87.9), and Old Scans (52.9).

**Pricing model**: Simple per-page, usage-based pricing with Standard, Growth, and Enterprise tiers. No credit abstraction — straightforward page counts.

---

## 5. Key Wedge and Differentiation

The primary wedge is benchmark-verifiable accuracy at the infrastructure layer. In a market where every vendor claims best-in-class parsing, Unsiloed has done something defensible: open-sourced the benchmark harness and published reproducible per-vendor scores. This creates a credibility advantage with technically sophisticated buyers who run their own evaluations — exactly the buyer profile for infrastructure APIs.

The differentiation rests on model architecture, not prompt engineering. The attention-guided spatial understanding approach is a fundamentally different engineering bet than wrapping a general-purpose VLM. This is harder to replicate by incumbents who built their systems on top of commodity models.

The founding team reinforces this moat: Adnan Abbas (MIT, IIT Kharagpur) built multimodal models deployed at a Fortune 10 company and worked on autonomous navigation at Mercedes-Benz — tasks requiring similar spatial reasoning. Aman Mishra built ultra-low-latency trading infrastructure, indicating comfort with production systems where correctness is non-negotiable.

---

## 6. Customer Profile

Current customers span startups and NASDAQ-listed enterprises, indicating the product works across organizational maturity levels. The primary buyer persona is:

- **AI engineering teams** at vertical AI companies building document-heavy products (insurance tech, legal tech, financial analytics, health tech, logistics)
- **Enterprise ML/data teams** deploying RAG pipelines where document quality is a known bottleneck
- **Horizontal software platforms** needing document ingestion as a capability (CRM, ERP, workflow automation)

The geography is US-first, but the global enterprise document AI market is not geographically constrained. Companies with complex regulatory filings and reporting requirements represent a natural enterprise upsell path.

---

## 7. Business Model and Pricing

**Model**: Usage-based, per-page pricing across three tiers (Standard, Growth, Enterprise). Actual prices for Standard and Growth tiers are not publicly disclosed; Enterprise is custom.

**Strengths of this model**: Revenue scales directly with customer usage and document volume, creating strong net revenue retention as customers grow. Per-page metering is understandable to buyers and avoids the credit-confusion problem that plagues competitors.

**Risks**: Per-page pricing can compress margins as volumes scale if inference costs do not fall commensurately. Enterprise customers negotiate aggressively on per-page rates at high volume. The model does not inherently create switching costs beyond integration depth.

The API-first approach means the company can scale without proportionally scaling headcount, which is the correct margin structure for infrastructure.

---

## 8. Competitive Landscape

| Vendor | olmOCR-Bench Score | Notes |
|---|---|---|
| Unsiloed AI | **88.0** | #1 overall |
| Nanonets OCR-3 | 87.4 | Closest competitor; strong table extraction |
| GPT-5.5 (OpenAI) | 84.6 | General VLM; expensive per page |
| Datalab Marker | 83.2 | Open-source origin |
| LlamaParse (Agentic) | 73.5 | LlamaIndex's premium tier |
| Landing AI | 69.5 | Industrial/manufacturing focus |
| Reducto (Agentic) | 66.0 | Purpose-built parsing startup |
| Azure Document Intelligence | 48.7 | Enterprise OCR legacy |
| AWS Textract | 40.2 | Legacy OCR |
| Unstructured | 39.9 | Open-source origin |

The most credible near-term threat is Nanonets OCR-3 at 87.4 — a 0.6-point gap. Nanonets is well-funded with established enterprise sales infrastructure. If they close this gap, the benchmark differentiation story weakens materially.

OpenAI and Anthropic releasing better VLMs is a structural threat, but they are not purpose-built for document parsing and their inference cost per page is substantially higher than a specialized model.

---

## 9. Expansion Path

**Near-term**: Deepen vertical integration in one or two document-heavy industries (financial services, insurance, legal) where parsing accuracy directly affects decisions worth millions of dollars.

**Medium-term**: Extend from parsing to structured extraction (named entity recognition, key-value pairs, relationship mapping) — moving up the value stack from raw text to schema-matched structured data. This increases ACV and switching costs significantly.

**Longer-term**: Become the document understanding substrate for agentic workflows. As AI agents read and reason over documents autonomously, the parsing layer becomes critical infrastructure analogous to a database engine.

**International**: The EU regulatory environment generates enormous document volumes. A GDPR-compliant EU deployment opens a large adjacent addressable market.

---

## 10. What Is Missing from Public Data

- **Revenue figures**: No ARR, MRR, or customer count is disclosed. Document volume metrics are not revenue indicators.
- **Tier pricing**: Standard and Growth tier prices are not publicly listed.
- **Churn and retention**: No data on whether customers are one-time evaluators or production-embedded.
- **Benchmark independence**: Unsiloed ran the olmOCR-Bench evaluation themselves; third-party reproduction would significantly strengthen credibility.
- **Nanonets gap sustainability**: The 0.6-point lead is narrow; no public information on training data scale or architectural differences driving the advantage.
- **Enterprise contract existence**: Unknown whether any signed enterprise contracts exist or whether revenue is purely self-serve.
- **Gross margin**: Inference cost per page is not disclosed; margin structure at scale is unknown.

---

## 11. Founder Interview Questions

1. The olmOCR-Bench score shows a 0.6-point lead over Nanonets OCR-3. How confident are you in widening that gap, and what architectural investments are you making to stay ahead as both companies continue R&D?

2. What percentage of current revenue comes from self-serve usage versus negotiated enterprise contracts, and what is the typical ACV and sales cycle for an enterprise deal?

3. When customer documents fail your parsing — particularly scanned or degraded documents where you score 52.9 on Old Scans — what is the fallback mechanism, and how do you set accuracy expectations with customers building production pipelines?

4. The olmOCR-Bench covers academic document workloads heavily. What categories of real-world enterprise documents (insurance claim forms, handwritten annotations, non-English scripts, proprietary chart formats) does the benchmark underrepresent, and how do you perform on those in practice?

5. With a two-person founding team, how are you managing model training, API infrastructure, sales, and customer support simultaneously? What are your first two hires with YC funding?

6. You mention parsing for NASDAQ-listed enterprises. What was the sales cycle length, and who was the economic buyer — an ML engineer, a VP of Engineering, or a business-side executive?

7. What is your current cost per page at inference time, and at what volume does the per-page pricing model generate the gross margins needed to support venture-scale growth?

8. How does the attention-guided model handle documents in non-Latin scripts, right-to-left layouts, or mixed-language documents common in global enterprise deployments?

9. What is the primary reason a customer currently using LlamaParse or Reducto would switch to Unsiloed AI — is it purely benchmark accuracy, or are there integration, support, or workflow reasons?

10. How do you think about OpenAI, Google, and Anthropic releasing increasingly capable native document understanding features — are they a threat to your infrastructure layer, a supplier you rely on, or a benchmark you are confident you will continue to beat?
