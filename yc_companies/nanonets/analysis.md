# Investment Memo: Nanonets
**AI Agents for Enterprise Data Processing (Intelligent Document Processing)**
*YC Winter 2017 | Founded 2017 | San Francisco | 102 employees*
*Notable funding: $10M (Feb 2022); Accel-backed round (Mar 2024)*

---

## 1. Industry Reality and Underlying Pain

Every large enterprise runs on documents. Invoices, purchase orders, bills of lading, clinical records, contracts, insurance claims -- the data that drives finance, operations, and compliance lives in unstructured form across millions of PDFs, scans, and images. The enterprise has always known this is a problem: AP automation, OCR, and RPA have been multi-billion-dollar markets for decades. But the solutions historically available were brittle: rule-based OCR that breaks on template variations, RPA bots that require manual maintenance as document formats change, and offshore data entry teams that introduce latency and error.

The specific pain point Nanonets addresses is the accuracy-reliability gap at the edge cases. Most automation platforms can handle clean, standard invoices reliably -- the problem is the 6-15% of documents that deviate from the expected format (vendor-specific layouts, handwritten annotations, multi-page consolidations, missing fields). These edge cases cause downstream failures in ERP systems like SAP, trigger costly exception handling workflows, and require human intervention that negates the ROI of automation. The financial stakes are high: a large enterprise processing 500,000 invoices per year with a 10% exception rate needs to manually handle 50,000 invoices -- at $10-30 per manual touch, that is $500K-$1.5M in annual exception handling cost for a single process.

---

## 2. Why This Problem Deserves a Company Now

Nanonets was founded in 2017 when deep learning was making OCR meaningfully better but was still not production-reliable for enterprise edge cases. The company has had nearly a decade to compound on that initial wedge. The current moment is significant because: (1) large language models have made semantic document understanding -- not just character recognition -- tractable for the first time; (2) enterprises are under pressure to demonstrate AI ROI, and document automation is one of the few areas where ROI is unambiguously measurable (processing time, error rate, headcount); and (3) the shift from pure OCR to agentic workflows is happening, requiring a new category of platform that combines extraction, rules, human review, and system-of-record delivery in a single product.

Nanonets' 9-year operating history gives it a dataset and customer base that a 2024 entrant cannot replicate. Its claim to rank #1 on the ComplexConstraints and IDP Leaderboard, ahead of GPT-5, Gemini, and Claude, is a direct assertion that purpose-built document AI outperforms general-purpose frontier models on this specific task -- a credible claim given the volume of training data accumulated from 10,000+ enterprise deployments.

---

## 3. What Customers Did Before

Before Nanonets, enterprises used some combination of: (1) manual data entry teams (often offshore), which are slow, expensive, and error-prone; (2) traditional OCR vendors like ABBYY or Kofax, which require template-by-template configuration and break on variations; (3) RPA tools like UiPath or Blue Prism, which automate human clicking but are fragile against UI and document format changes; and (4) custom ML models built by internal data science teams, which require ongoing maintenance and do not generalize across document types. The recurring frustration was that these solutions required months of implementation, demanded heavy IT involvement, and still delivered unacceptable exception rates on complex documents. ERP integrations (SAP, Salesforce, Oracle) were handled via manual data export/import rather than real-time API connections.

---

## 4. Product Mechanics

Nanonets' platform operates in three layers:

**Extraction Layer**: OCR-3 (their proprietary extraction model, positioned as the most accurate available) ingests documents -- invoices, POs, BoLs, clinical documents -- and extracts structured field data. The model is trained on their accumulated enterprise document corpus. Every extraction is traceable: users can see exactly what the agent read, what rule it applied, and why it made each decision. Uncertain extractions are flagged for human review rather than silently returning a wrong answer.

**Workflow Layer**: The platform allows users to encode SOPs (standard operating procedures) as agent workflows. Example: a France-based distributor with overdue invoices triggers an escalation to the AR lead after querying payment history from five systems. The agent stitches context across databases, documents, and rules to complete workflows that previously required human judgment. Business rules are tracked -- each rule is linked to the decisions it drove, enabling audit trails.

**Delivery Layer**: Clean structured data is delivered directly to systems of record -- SAP, Salesforce, and other ERPs -- via API integration. The platform claims 94% of complex document-heavy processes can be automated, with 6% reserved for human judgment. The promise is 95% reduction in processing time.

Human review is a feature, not a failure mode: when the agent is uncertain, it routes to a human who corrects it, and the correction is fed back as a learning signal.

---

## 5. Key Wedge and Differentiation

Nanonets' primary differentiation is transparency and traceability in an otherwise opaque AI decision stack. The common failure mode of AI document processing is silent errors -- the model returns a wrong field value with high confidence, the error propagates into the ERP, and is discovered weeks later during reconciliation. Nanonets explicitly architects against this by making every extraction auditable, every rule traceable, and every uncertain case flagged. This is a trust architecture that enterprise compliance, audit, and procurement teams require before deploying AI on financial documents.

The secondary differentiation is the context graph architecture: rather than processing each document in isolation, the agent builds a connected graph of documents, rules, and system data, enabling multi-system reasoning. This is meaningfully harder to replicate than simple field extraction.

The accumulated training corpus from 10,000+ enterprise deployments is a genuine data moat -- purpose-built document models trained on millions of real enterprise documents likely outperform general-purpose LLMs on precision-critical extraction tasks.

---

## 6. Customer Profile

Nanonets targets global enterprises with high-volume, document-heavy back-office processes. Vertical focus areas include: accounts payable and accounts receivable, healthcare and clinical document processing, logistics and supply chain (BoLs, shipping documents), and insurance claims. The customer testimonial -- E2E order processing went from manual to 93% touchless, saving over 10,000 hours of data entry every single year -- is consistent with a large enterprise with a dedicated operations team. The 102-person team size and SAP/Salesforce integrations confirm an enterprise-grade product and sales motion.

---

## 7. Business Model and Pricing

Nanonets operates on a SaaS model with pricing typically tied to document volume or workflow complexity. Specific pricing is not published publicly (consistent with enterprise sales-led motion). Revenue streams likely include: (1) platform subscription (per-seat or per-workflow), (2) document processing fees (per-document or per-extraction), and (3) implementation and professional services for enterprise onboarding. The Accel-backed round in 2024 and the 2022 $10M round suggest they are at a scale requiring institutional capital to fund enterprise sales and engineering, pointing to ARR in the multi-million dollar range.

---

## 8. Competitive Landscape

- **Hyperscaler AI services (AWS Textract, Google Document AI, Azure Form Recognizer)**: Broad document AI APIs with high reliability on standard documents but limited workflow and rules capability.
- **ABBYY / Kofax / OpenText**: Legacy IDP vendors with large installed bases but aging architectures and slow innovation cycles.
- **UiPath Document Understanding**: Strong integration with UiPath RPA deployments but requires existing UiPath licensing and infrastructure.
- **Rossum**: Direct IDP competitor, also YC-backed (S19), focused on invoice processing with a similar AI + human review model.
- **Reducto / Unstructured.io / LlamaIndex**: Developer-focused document parsing tools that compete at the extraction API layer but lack the full workflow and ERP delivery layer.
- **Instabase**: Broader document AI platform targeting financial services.

Nanonets' claim to rank above GPT-5 and Gemini on the IDP leaderboard, if substantiated, is a meaningful credibility signal in competitive evaluations.

---

## 9. Expansion Path

Nanonets is making the architectural shift from document extraction tool to agentic workflow platform -- as evidenced by the Turn Your SOPs into Agents positioning. This is the right expansion: as LLMs become commoditized, value migrates from the extraction model to the workflow orchestration, rules engine, and ERP integration layer. Expansion paths include: (1) new document categories and vertical depth (clinical trials, legal contracts, regulatory filings); (2) expanding the system-of-record integration library beyond SAP and Salesforce; (3) multi-agent orchestration for processes that span multiple document types and workflow stages; and (4) analytics and reporting on document processing patterns as a business intelligence layer.

---

## 10. What Is Missing from Public Data

- Current ARR and growth rate are not disclosed; the Accel round size is not specified in the TechCrunch article beyond confirming Accel India led.
- The IDP Leaderboard ranking claim (#1 ahead of GPT-5, Gemini, Claude) needs source verification -- this is a marketing claim that requires third-party validation to hold weight in a due diligence process.
- 10,000+ enterprise customers is a large number -- clarity on what counts as a customer (paying contract vs. trial vs. freemium tier) is necessary.
- Gross margin structure is not disclosed; document processing at scale has meaningful compute costs that compress margins on large-volume, price-sensitive enterprise contracts.
- Net revenue retention (expansion vs. churn within the existing base) would be the key signal of product-market fit strength.
- Competitive displacement rate: how many deals are won against ABBYY/Kofax replacements vs. greenfield automation vs. hyperscaler API displacement?

---

## 11. Founder Interview Questions

1. What is the current ARR, net revenue retention, and year-over-year growth rate -- and how has the growth trajectory changed since the Accel round in 2024?
2. The IDP leaderboard ranking above GPT-5, Gemini, and Claude is a striking claim -- what specific benchmark is this, who runs it, and can you share the methodology and dataset characteristics?
3. You are making the transition from document extraction tool to agentic SOP workflow platform -- how much of your revenue today comes from customers using full workflow automation versus point-solution document extraction, and how is that ratio changing?
4. With 10,000+ enterprise customers, what does the distribution look like -- what percentage are paying contracts above $50K ARR, and what is the median contract value?
5. Your gross margin at scale: what is the compute cost as a percentage of revenue for a typical large enterprise customer processing 500,000+ documents per year, and how does that change as document complexity increases?
6. The context graph architecture -- connecting data across five different systems to answer a single AR query -- is technically impressive. What is the implementation timeline for a new enterprise customer to have their context graphs operational, and who owns that implementation work?
7. How do you handle the liability exposure if Nanonets extracts a wrong field value from a financial document and it propagates into a customer's SAP system, causing an incorrect payment or regulatory filing?
8. What is the churn rate in your customer base, and what are the primary reasons customers leave -- is it accuracy issues on specific document types, pricing, competitive displacement, or something else?
9. The 6% left for human judgment positioning implies you are comfortable drawing a line at 94% automation. How does that ratio vary by document category, and in which categories is it lowest?
10. Given that GPT-5 and other frontier models are improving rapidly on structured extraction tasks, what is your 3-year thesis for why a purpose-built IDP vendor maintains a durable accuracy advantage over a customer simply calling the OpenAI API with a good prompt?
