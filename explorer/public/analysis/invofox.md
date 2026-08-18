# Invofox -- Investment Memo

**Batch:** YC S22
**Founded:** 2015
**Location:** Madrid, Spain
**Team Size:** 12
**Tagline:** Document processing AI for software companies

---

## 1. Industry Reality and Underlying Pain

Every software company that touches financial workflows -- accounting platforms, expense management tools, logistics SaaS, fintech lenders, procurement systems -- eventually hits the same wall: documents. Invoices, receipts, bills of lading, payslips, and contracts arrive in dozens of formats, from legacy PDFs to photos of crumpled paper, in dozens of languages and regional layouts. The data locked inside those documents must become structured records in a database.

The status quo solutions are all painful. Building in-house extraction with OCR libraries requires months of engineering, constant model maintenance as vendor document layouts change, and an ongoing edge-case management problem that never ends. Using generalist LLMs for extraction works well in demos and breaks in production because accuracy on real-world document diversity rarely exceeds 90% without a disciplined feedback loop. Outsourcing to human data entry teams is slow, expensive, and does not scale. Mature vendors like ABBYY, Kofax, or Hyperscience require enterprise procurement cycles, expensive professional services, and often deliver accuracy that still requires manual review queues.

The pain compounds with scale. A fintech processing 100,000 invoices per month that tolerates a 5% error rate has 5,000 wrong records each month, each requiring correction labor, customer complaints, or compliance risk. Software companies building document processing as a core feature for their own customers face a second-order problem: they are accountable not only for the accuracy but for the support burden when their customers invoices fail.

The market opportunity spans multiple verticals simultaneously. Accounts payable automation alone is a multi-billion dollar global market. Add logistics document processing, insurance claims, mortgage origination, and HR payroll documents and the addressable universe is enormous.

---

## 2. Why This Problem Deserves a Company Now

Three convergent forces make 2022-2025 the right window for a pure-play document AI API company.

First, multimodal model capabilities crossed a practical threshold around 2022-2023. Vision-language models can now parse document structure -- tables, line items, multi-column layouts, handwritten annotations -- with a reliability that makes high SLA commitments commercially viable. What required custom OCR pipelines plus rule engines in 2018 can now be done with smaller, cheaper, faster model stacks.

Second, software companies are under pressure to launch document-handling features without scaling engineering headcount. The build-vs-buy calculus has shifted decisively toward buy for anything that is not core differentiation. A fintech that processes invoices does not want to be in the document AI infrastructure business.

Third, compliance and data residency requirements around financial documents have become more demanding. GDPR in Europe, sector-specific regulations in financial services, and the increasing expectation of SOC 2 compliance from enterprise buyers means any vendor must have security credentials baked in -- raising the bar for self-built solutions and favoring specialized vendors who have already done that work.

Invofox has been building in this space since 2015. Its training data, model iteration cycles, and edge-case libraries have accumulated over nearly a decade. That data moat is genuinely hard to replicate quickly.

---

## 3. What Customers Did Before

Before a tool like Invofox, software companies in the document processing chain chose among several bad options:

- **Build in-house:** Engineering teams spent weeks integrating OCR libraries (Tesseract, Google Vision API, AWS Textract), building regex parsers for field extraction, and hand-crafting rules for each document type. Accuracy stalled at 80-85% on real-world data and required permanent maintenance engineering.
- **Human review layers:** Many companies hired data entry staff or used services like Scale AI to annotate and correct extracted documents. This introduced latency, cost, and scaling limits.
- **Legacy enterprise IDP vendors:** ABBYY, Kofax, and similar products required 6-12 month procurement and implementation cycles, large licensing fees, and still needed custom configuration for each document template.
- **Generalist LLMs (post-GPT-4):** Prompting GPT-4 or Claude to extract invoice fields works in prototypes but suffers from inconsistent output formatting, hallucination risk on numeric fields, no built-in accuracy guarantees, and no feedback mechanism to improve over time.

None of these options gave a software company the combination of high accuracy, developer-friendly API, predictable pricing, and compliance coverage that Invofox bundles together.

---

## 4. Product Mechanics

Invofox exposes a single REST API endpoint. A developer selects the document type they need (invoices, receipts, bills of lading, payslips, contracts, etc.), generates an API key, and POSTs documents to receive structured JSON in return. The integration is described as completable in an afternoon.

The core technical differentiator is the accuracy guarantee and feedback loop architecture. Every extraction is validated before it counts toward a bill. When a customer reports a mistake through the API, the document is automatically credited and the error feeds back into model improvement. This creates a compounding accuracy advantage: models improve specifically on the document types and regional formats of its paying customers, while customers pay zero for errors. The company claims stable use cases reach 99.2% accuracy with SLA-level commitments per field type.

The platform also supports:
- **Custom document types:** Companies with non-standard document formats can add new extraction models.
- **Multiple languages:** The product operates across US, EU, and LATAM markets with multi-language and multi-format support.
- **On-premise / VPC / air-gap deployment:** Available for enterprise clients who cannot send documents to a third-party cloud.
- **Data deletion on delivery:** Documents are deleted immediately after extraction, with no copies or backups retained (opt-in for Scale and Enterprise tiers).

Security posture includes SOC 2 Type II, GDPR compliance, and ISO 27001 certification -- the trifecta required by enterprise buyers in financial services. Known customers include Zertifika, Repositrak, Quipu, and AACE.

---

## 5. Key Wedge and Differentiation

Invofox primary wedge is trust built through accountability: they only charge for extractions they get right. This is a materially different commercial arrangement from all competitors. Legacy IDP vendors charge per page regardless of quality. Generalist API providers charge per token regardless of output correctness. Invofox aligns incentives -- the vendor wins only when the customer wins.

This pricing structure also functions as a competitive moat. Offering outcome-based pricing requires confidence in accuracy. That confidence requires a large, well-curated training dataset and a battle-tested feedback loop. Both take years to build. A startup entering this market in 2025 would need 2-4 years to reach comparable accuracy on the long tail of document formats, by which point Invofox has another generation of customer feedback embedded in its models.

Secondary differentiators include:
- **Nine years of domain-specific training data** (founded 2015) covering edge cases that newer entrants have not seen.
- **Multi-region production deployments** across three different regulatory environments (US, EU, LATAM), each with its own document conventions and compliance requirements.
- **Developer-first integration** that is actually fast rather than the months-long implementation typical of enterprise IDP tools.
- **On-prem deployment option** that opens the door to regulated financial institutions categorically prohibited from sending documents to shared cloud infrastructure.

---

## 6. Customer Profile

Primary buyers are engineering teams and product managers at software companies that need to offer document processing as a feature or handle documents as part of their core workflow. Specific segments include:

- **Fintech companies:** Invoice financing platforms, accounts payable automation tools, expense management apps, corporate card companies, and lending platforms requiring income verification via payslips.
- **Accounting and ERP software:** Companies like Quipu (a named customer) that need to import invoice data from customers.
- **Logistics and supply chain platforms:** Companies processing bills of lading, customs documents, and shipping receipts.
- **Marketplaces:** Multi-vendor platforms that need to ingest and normalize supplier invoices.

The buyer is typically a software engineer or technical product manager who evaluates the API in a free tier (500 pages, no credit card), then escalates to a contract for production usage. Enterprise buyers involving procurement and legal teams are the on-prem / VPC / air-gap segment. The YC Group Partner is Tom Blomfield (founder of Monzo), giving the company a strong fintech investor network.

---

## 7. Business Model and Pricing

Invofox operates a usage-based pricing model with a unique correctness guarantee:

- **Free tier:** 500 pages, no credit card required -- designed for developer evaluation.
- **Pay-per-correct-page:** Production billing applies only to pages where the extraction is confirmed correct. Any extraction that receives an error report through the API is automatically credited.
- **Scale tier:** Includes opt-in data deletion immediately after delivery; pricing not publicly disclosed but likely per-page volume pricing.
- **Enterprise tier:** On-prem, VPC, or air-gap deployment; custom contract with SLA commitments per field type, dedicated onboarding, and volume pricing.

Revenue is sticky because document processing is deeply embedded in customer workflows. Once a software company codebase has integrated the Invofox API and downstream processes are built around the JSON schema it returns, switching costs are high. The accuracy-based feedback loop means models improve specifically on each customer document types over time, further increasing switching costs.

---

## 8. Competitive Landscape

**Direct competitors:**

- **AWS Textract / Google Document AI / Azure Form Recognizer:** Hyperscaler document extraction APIs. No accuracy guarantees; pay-per-page regardless of quality. Strong breadth but weaker on specialized financial documents.
- **ABBYY / Kofax / Hyperscience:** Legacy IDP platforms. Accurate on supported types but require long implementation cycles and are not designed for software companies building APIs on top of them.
- **Rossum / Infrrd / Impira:** Newer AI-native document processing companies. Rossum focuses on AP automation with an enterprise GTM.
- **Klippa / Mindee:** API-first players closest to Invofox on the developer-first angle. Mindee (Paris) is arguably the closest comparable: API-first, invoice/receipt focused, free tier available.
- **LLM-direct approaches:** Using GPT-4V or Claude 3 for document extraction via prompt engineering. Lower accuracy on complex document types but near-zero integration cost for existing AI API customers.

Invofox best defense is its accuracy SLA commitments and on-prem option -- advantages no cloud-only, best-effort extraction competitor can match for regulated buyers.

---

## 9. Expansion Path

1. **Vertical depth:** Moving beyond extraction into document intelligence -- anomaly detection in invoices, document authenticity validation, workflow triggering based on extracted data. This transforms Invofox from a data extraction tool into a document intelligence platform.

2. **Geographic expansion:** Country-level compliance and format expertise (Brazilian Nota Fiscal, German e-invoicing under ZUGFeRD/XRechnung, Mexican CFDI) can unlock specific high-value markets.

3. **Document type expansion:** Healthcare (clinical records, insurance claims), legal (contracts, court filings), and HR (employment verification, background checks) -- each new vertical is a new ICP.

4. **Enterprise platform:** A no-code document workflow builder on top of the API, opening a second buyer persona (operations managers, AP managers) alongside the current developer persona.

5. **Agent-native interface:** As AI agents become more prevalent in financial workflows, an MCP connector or similar agent-accessible interface would position Invofox in the agentic finance stack.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No ARR figures, customer count beyond "150+ teams," or growth trajectory are disclosed. Understanding the revenue inflection around AI adoption (2022-2024) is critical given the 2015 founding date.
- **Pricing specifics:** Scale and Enterprise tier pricing is not public. ACV for enterprise contracts is unknown.
- **Churn and net revenue retention:** Whether the accuracy-guarantee model creates a loyal, expanding customer base or primarily attracts small-volume users is unknown.
- **Model architecture:** Whether underlying models are proprietary, fine-tuned from foundation models, or wrappers is not disclosed. This matters for margin structure and competitive durability.
- **Sales motion:** The website emphasizes developer self-serve, but landing enterprise contracts requires an enterprise sales motion. Whether the company has that capability built out is unclear.
- **LATAM market traction:** The depth of LATAM traction versus US and EU is not disclosed.

---

## 11. Founder Interview Questions

1. You were founded in 2015 -- nearly seven years before the YC batch. What was the company building before the AI document extraction use case, and what triggered the pivot or focus shift that led you to YC?

2. Your pricing model -- pay only for correct extractions -- is a strong differentiator but creates real business risk if accuracy degrades on new document types. How do you operationally manage the boundary between what you contractually guarantee versus what you accept as an edge case?

3. What is the biggest accuracy failure mode you face in production today, and what does your remediation pipeline look like when a customer reports a systematic error across hundreds of documents?

4. You claim 99.2% accuracy on stable use cases. How do you define a "stable use case," and what percentage of your current customer base is on document types that meet that threshold versus those still in the learning phase?

5. The on-prem and VPC deployment options are significant differentiators for regulated customers. Have you closed any enterprise contracts that require on-prem, and what does the implementation and support cost look like relative to cloud-based customers?

6. Tom Blomfield (Monzo) is your YC group partner. Have those fintech connections translated into enterprise customer introductions, and which financial services verticals have shown the strongest conversion rates?

7. How does your accuracy SLA hold up when an underlying foundation model is deprecated or updated by a provider, potentially shifting accuracy distributions across document types?

8. Generalist LLMs (GPT-4V, Claude 3) are increasingly capable at document extraction. At what point does a developer just prompt an LLM directly rather than integrating your API, and how do you think about that threat in your mid-market positioning?

9. What is your current net revenue retention rate, and have you seen customers expand usage meaningfully after initial integration -- for example, adding new document types or increasing volume significantly?

10. What is the range of ACV across your current book of business, and what does your ideal enterprise contract look like in terms of document volume, fields extracted, and contract structure?
