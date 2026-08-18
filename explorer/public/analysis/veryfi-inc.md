# Investment Memo: Veryfi, Inc.

**Batch:** W17 | **Stage:** Growth | **Sector:** AI / Computer Vision / Document Processing / API | **Location:** San Francisco, CA | **Team Size:** 70

---

## 1. Company Overview

Veryfi is an enterprise-grade document AI platform that extracts structured data from unstructured documents -- receipts, invoices, bank checks, bank statements, tax forms, ID cards, insurance cards, and more -- via APIs, mobile SDKs, and AI agents. The company offers 30+ document type APIs, mobile capture SDKs (iOS and Android), a browser SDK, fraud detection capabilities, and a no-code workflow automation tool. Veryfi serves 1,000+ organizations across accounting, banking, fintech, healthcare, supply chain, construction, real estate, and CPG. The platform is SOC 2 Type II certified and compliant with GDPR, HIPAA, CCPA, and ITAR, supports 91+ currencies and 38+ languages, and achieves 99%+ extraction accuracy across supported document types.

---

## 2. Problem and Market Opportunity

Unstructured documents are the dominant format for business data exchange. Invoices, receipts, contracts, tax forms, and identity documents contain the majority of operational and financial information that enterprises need to process, but extracting that data accurately at scale has historically required expensive human operators, unreliable OCR technology, or brittle rule-based systems.

The cost of manual document processing is substantial: accounts payable teams spend 3-5 minutes per invoice on data entry; expense reports require manual receipt matching; insurance claims require document extraction and verification; KYC onboarding requires identity document processing. Across industries, manual document processing consumes billions of labor hours annually.

The intelligent document processing market was valued at approximately $6-8 billion globally in 2024 and is growing at 25-30% annually. Subsegments that Veryfi addresses directly include:
- Accounts payable automation (ABBYY, Hypatos, Rossum competitors)
- Expense management (Expensify, Concur, Brex ecosystem partners)
- KYC / identity verification (Jumio, Socure ecosystem)
- Banking document processing (loan underwriting, check processing)
- Healthcare claims and patient intake (HIPAA-compliant segment)

---

## 3. Solution and Product

Veryfi's platform architecture is organized into three layers:

**Collect:** Mobile and browser SDKs that turn any phone or browser into an intelligent scanner. Handles difficult real-world conditions -- bad lighting, off-angle capture, messy backgrounds -- offline and online. White-label capable for OEM deployment within partner products.

**Extract:** 30+ document-specific APIs achieving 99%+ accuracy on supported types. Average API response time of approximately 3 seconds per page. Supports 110+ data fields, 91+ currencies, 38 languages. Document types include invoices, receipts, bank checks, bank statements, W2s, W9s, hotel folios, driver licenses, insurance cards, passports, and more.

**Extend:** AI agents and advanced capabilities including fraud detection (identifying altered documents, duplicate submissions, suspicious activities), document classification, PDF splitting, product intelligence, and a "Chat With Your Data" conversational interface.

The platform also offers a no-code workflow automation tool for users who prefer drag-and-drop over API integration. Multi-SDK support covers 12 programming languages (Python, Node.js, Swift, Kotlin, Go, Ruby, Rust, C#, Dart, Java, PHP, JavaScript) with sample projects, automated tests, and Postman collections reducing integration friction substantially. The fraud detection capability claims 90% invoice fraud reduction -- a meaningful differentiator that extends the platform beyond simple OCR into the trust and verification layer for financial document workflows.

---

## 4. Business Model and Monetization

Veryfi operates on an API usage-based pricing model with tiered plans, likely including:

- Free tier for developer evaluation (standard API-first go-to-market)
- Paid plans based on API call volume and document types accessed
- Enterprise agreements with volume discounts, dedicated infrastructure, and custom model training
- White-label SDK licensing for partners embedding Veryfi in their own products
- Platinum Support plans with custom model training on client-specific document types (using Nvidia DGX H100 infrastructure in Santa Clara)

The multi-tenant API model generates predictable, recurring revenue that scales with customer data volumes. As customers grow their transaction volumes, Veryfi's revenue grows proportionally without additional sales effort. White-label partnerships multiply distribution without proportional CAC -- a structurally attractive go-to-market channel.

---

## 5. Traction and Validation

**Scale indicators:**
- 1,000+ organizations using Veryfi APIs (stated on website)
- 70-person team: substantial operational scale for a company founded in 2017
- 13 open job postings: aggressive hiring across the organization
- 4.8-star ratings on both G2 and Capterra: strong customer satisfaction across independent review platforms

**Product depth:**
- 30+ document type APIs, each with specialized extraction logic built over years
- SOC 2 Type II, GDPR, HIPAA, CCPA, ITAR compliance -- notably ITAR (International Traffic in Arms Regulations) suggests government and defense-adjacent customers
- Own Nvidia DGX H100 machines in Santa Clara for custom model training
- 9 years of consistent operation since founding (2017)

**Customer segments:**
- Accounting firms: case study showing 20+ hours per week saved
- Fintech and banking: bill pay automation, check processing
- Healthcare: HIPAA-compliant patient intake, prescription tracking
- CPG brands: loyalty program receipt validation, consumer data
- Real estate, construction, hospitality

The breadth of validated customer segments across industries is a strong signal of product-market fit at the platform level rather than a single-use-case point solution.

---

## 6. Team Assessment

**Dmitry Birulia (Co-founder):** Led three engineering teams at Coupons, Inc. (now Quotient Technologies, NYSE: QUOT), experiencing the company growth from startup to IPO. Master in Computer Science. Deep engineering leadership background with scaled systems experience.

**Ernest Semerda (Co-founder):** Led international engineering at Coupons, Inc., co-founded Medlert (now VectorCare), a logistics and communication platform powering Kaiser, Sutter, and Emery healthcare systems.

Both founders share a professional background at the same company (Coupons, Inc.), giving them a tested working relationship and shared experience scaling engineering teams through a $2 billion IPO journey. The Coupons, Inc. background -- processing massive volumes of digital coupon and receipt data -- is directly applicable to Veryfi document processing thesis.

At 9 years old with a 70-person team, the founders have demonstrated consistent execution and organizational scaling. This is no longer a bet on potential; it is an evaluation of a mature business.

---

## 7. Competitive Landscape

**ABBYY:** Legacy OCR vendor with strong enterprise relationships. FlexiCapture is a direct competitor in invoice and document extraction. Slower to adapt to API-first and mobile-first architectures. Veryfi is structurally faster to deploy and more developer-friendly.

**Hypatos / Rossum:** Modern ML-based document processing platforms strong in accounts payable automation. More focused on workflow automation than API-first developer tools.

**Mindee:** Developer-focused OCR API company with similar API-first positioning. Less breadth in document types and less compliance infrastructure.

**AWS Textract / Google Document AI / Azure Form Recognizer:** Cloud hyperscaler OCR services with broader developer reach but less specialization, lower accuracy on specific document types, and no fraud detection. Generic accuracy vs. Veryfi claimed 99%+ on specific types.

**Expensify / Concur:** Consumer and enterprise expense management applications. Compete at the application layer; Veryfi operates at the infrastructure/API layer and powers competitors products.

The key competitive advantage is the combination of vertical depth (30+ document types with specialized models), compliance infrastructure (SOC 2, HIPAA, ITAR), fraud detection, mobile SDK quality, and developer experience. Hyperscalers provide breadth; Veryfi provides depth and specialization.

---

## 8. Risks and Mitigants

**Hyperscaler competition:** AWS, Google, and Azure are all investing in document AI. They have distribution advantages and near-zero marginal cost of adding document extraction to existing cloud relationships.
*Mitigant:* Vertical specialization, fraud detection, compliance certifications (ITAR, HIPAA), and mobile SDK quality are difficult for generic platforms to match. Custom model training on client-specific document types provides a moat through switching cost.

**LLM commoditization:** Rapid advancement in general-purpose multimodal models (GPT-4o, Gemini Vision) may reduce the accuracy gap between specialized document AI and general models.
*Mitigant:* General models do not achieve 99%+ accuracy on specialized document types with unusual formats. Fraud detection and the compliance layer are not provided by general models. Own hardware (Nvidia DGX H100) enables proprietary model refinement.

**Pricing pressure:** As document AI becomes more commodity-like, pricing pressure from hyperscalers and lower-cost alternatives may compress margins.
*Mitigant:* Broad document type coverage, SDK ecosystem, and fraud detection create upsell opportunities that offset per-API price compression. Enterprise agreements with custom model training are defensible at premium pricing.

**Revenue concentration:** If a small number of high-volume API customers represent a disproportionate share of revenue, churn risk is elevated.
*Mitigant:* 1,000+ organizations and broad use case distribution suggest reasonable diversification, but customer revenue concentration should be verified in diligence.

---

## 9. Investment Thesis

Veryfi has built a defensible, multi-product document AI platform over nine years of focused execution. The company occupies a structurally important position between general-purpose cloud OCR (which lacks specialization and compliance depth) and legacy enterprise document processing vendors (which lack API-first developer experience and modern AI capabilities).

At 70 employees, 1,000+ customers, and 4.8-star ratings on both G2 and Capterra, this is a mature business with proven product-market fit across multiple industry verticals. The co-founders bring directly relevant engineering leadership experience from a company that processed massive volumes of document and coupon data through a successful IPO.

The investment case depends heavily on revenue, growth rate, and margin profile -- all of which require diligence. A W17 company with a 70-person team could be anywhere from $10M to $50M+ ARR depending on pricing and volume. The key questions are whether growth has remained strong and whether the margin structure supports the path to profitability or a liquidity event.

If the company is growing 25%+ annually with healthy gross margins (70%+), this represents a compelling later-stage growth investment in a durable infrastructure market.

---

## 10. Key Metrics to Track

- ARR and YoY growth rate
- Number of active API customers and customer distribution by revenue (top 10 concentration)
- API call volume per month and growth rate
- Gross margin (compute costs vs. API revenue at scale)
- Revenue per customer and expansion revenue over time
- Churn rate and average customer lifetime
- White-label partnership revenue as a percentage of total
- Net revenue retention across the customer base
- Sales cycle length for enterprise vs. self-serve onboarding
- Fraud detection revenue as a percentage of total (premium upsell metric)

---

## 11. Verdict and Recommendation

**Recommendation: High Interest -- Revenue and Growth Rate Are the Deciding Variables**

Veryfi has built a real, scaled, multi-product document AI business with strong customer validation and a mature technical stack. The compliance depth, fraud detection capabilities, mobile SDK quality, and developer-first architecture create a defensible position against both hyperscalers and legacy vendors. The co-founders have demonstrated 9 years of consistent execution.

At this stage, the investment decision turns on financials: ARR, growth rate, gross margin, and net revenue retention. If the business is growing at 25%+ with 70%+ gross margins and strong NRR, this is a compelling growth investment. Priority diligence should focus on the financial profile before advancing to a term sheet conversation.

---

## 10 Founder Questions

1. What is current ARR and the growth rate year-over-year and quarter-over-quarter for the past 2 years?

2. What is the gross margin profile -- specifically, compute costs (cloud infrastructure, model inference) as a percentage of API revenue? How does this change at higher volumes?

3. What does the revenue concentration look like -- what percentage of ARR comes from the top 10 customers, and what is the average and median contract value?

4. What is the net revenue retention rate, and what primarily drives expansion -- new document types, higher volumes, or new use cases within existing customers?

5. How are you thinking about the competitive threat from GPT-4o, Gemini Vision, and similar multimodal models that are becoming increasingly capable at document extraction tasks?

6. What is the white-label and OEM partnership revenue today, and what does the pipeline look like? Who are the most significant partners?

7. You have Nvidia DGX H100 machines on-premises. What does that infrastructure cost annually, and how does it factor into the margin structure and competitive positioning?

8. What ITAR-compliant document processing use cases are you serving, and how significant is that segment as a percentage of revenue?

9. What does the path to exit look like -- are you building toward IPO, strategic acquisition, or continued independent growth? Who are the most logical strategic acquirers?

10. The company is 9 years old and raised in W17. What rounds of funding have occurred since YC, what is the current cap table structure, and what does the next capital event look like?
