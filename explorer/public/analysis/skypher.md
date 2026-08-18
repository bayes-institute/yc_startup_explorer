# Investment Memo: Skypher
**Batch:** W20 | **Status:** Active | **Team:** 12 (previously claimed 30+) | **Location:** New York City / Paris
**Tagline:** AI Agent for Compliance Questionnaires Automation
**Founded:** 2019

---

## 1. Industry Reality and Underlying Pain

Security questionnaires -- also known as vendor security assessments, due diligence questionnaires (DDQs), information security questionnaires (ISQs), privacy assessments, and ESG questionnaires -- are a foundational but deeply inefficient part of enterprise vendor management. Every large organization that procures software or services is required (by their compliance program, insurance underwriters, or their own customers) to assess the security posture of their vendors. This assessment typically takes the form of a questionnaire sent to the vendor, ranging from 50 to 500+ questions covering security controls, data handling practices, certifications, incident response procedures, and regulatory compliance.

From the vendor's perspective (the side Skypher serves), this is one of the most maddening recurring costs in enterprise sales and customer success. A single large enterprise customer may send a DDQ with 300 questions. The vendor must have someone -- typically a security engineer, a GRC (Governance, Risk, Compliance) analyst, or when no one else is available, an AE or CSM -- fill it out accurately and in a format acceptable to the buyer. Every answer must be sourced from internal documentation, policies, audit reports, or security team knowledge. The same questions (with slight variations) are asked by every customer. A vendor with 50 enterprise customers may respond to 50 different questionnaires per year, each consuming 10-40 hours of skilled staff time.

This problem gets worse as security frameworks proliferate. SIG (Standardized Information Gathering), CAIQ (Consensus Assessments Initiative Questionnaire), SOC 2 evidence requests, ISO 27001 supplementary questionnaires, NIST CSF assessments, GDPR Article 28 processor questionnaires, and increasingly ESG due diligence requests all overlap in content but differ in structure, format, and platform. The buyer sends via their preferred platform (OneTrust, Archer, ProcessUnity, a bespoke Excel template, or a web portal) -- the vendor must answer in whatever format the buyer demands.

The cost is not just time -- it is sales cycle drag. A deal that would close in week 4 gets delayed to week 10 because the security review is stuck waiting for questionnaire responses.

---

## 2. Why This Problem Deserves a Company Now

Skypher was founded in 2019 -- before the current LLM wave -- which means it initially built with NLP and retrieval approaches before the current AI capabilities became available. This gives the company a meaningful advantage: it has 5-7 years of production data on question patterns, answer structures, and edge cases in security questionnaire response, which can now be used to fine-tune or RAG-augment modern LLMs.

The problem has grown substantially since 2019:

- Supply chain security requirements increased dramatically after SolarWinds (2020) and Log4Shell (2021), raising the volume of security assessments per vendor
- Privacy regulation expansion (GDPR enforcement, CCPA, state-level US privacy laws, India's DPDP) added new questionnaire categories
- Cyber insurance underwriting now requires detailed vendor questionnaire responses, adding a new buyer type beyond just enterprise customers
- ESG due diligence is being added to DDQ workflows by large asset managers and procurement teams

The combination of LLMs (for accurate natural language generation of answers from source documents) and modern AI agents (for navigating complex web portals like OneTrust) makes the full-stack automation that Skypher offers newly viable at the accuracy level (96% claimed) that enterprise compliance teams require.

---

## 3. What Customers Did Before

Before Skypher, the standard process was:

- Manual: A designated person (security engineer, GRC analyst, or reluctant AE) reads each question, searches internal documentation (Google Drive, Confluence, SharePoint), drafts an answer, routes it to security leadership for approval, and submits
- Spreadsheet-based knowledge base: Some mature companies maintain a "security questionnaire bank" -- a spreadsheet of common questions and pre-approved answers. This helps for standard questions but requires constant maintenance and fails for novel or platform-specific formats
- Outsourced: Some companies hire third-party trust and assurance firms to complete questionnaires on their behalf, which is expensive and creates a dependency
- Ignored or deprioritized: Smaller companies often simply do not respond promptly, which costs them deals

The key friction points: retrieving the right source documentation, ensuring the answer accurately reflects current controls, maintaining consistency across multiple questionnaires, and navigating the varying portal interfaces that different buyers use.

---

## 4. Product Mechanics

Skypher operates on two fronts:

Reactive -- Questionnaire Automation Tool: When a vendor receives a security questionnaire (via Excel, PDF, OneTrust portal, Archer, or other platform), Skypher ingests it, maps each question to the vendor's internal knowledge base (security policies, audit reports, certifications, prior questionnaire responses), generates a draft response for each question, and presents it for review and approval before submission. The AI agent can navigate web portals (OneTrust, Archer) natively -- logging in, parsing the form interface, and submitting responses -- not just generating text.

Proactive -- Custom Trust Center: A public-facing or gated hub where the vendor publishes their security posture, certifications, and pre-answered FAQs. Buyers can access standard information without sending a formal questionnaire, reducing the total volume of inbound requests. This is similar to the model pioneered by Vanta's Trust Center product.

The 96% accuracy claim implies source-linked responses -- each generated answer is traceable to a specific internal document, allowing the security team to verify the basis and providing an audit trail. This is important for compliance: a response that cannot be traced to a policy or control is a liability.

---

## 5. Key Wedge and Differentiation

Skypher's initial wedge in 2019 was pure questionnaire response automation -- a focused, high-pain workflow that did not require convincing customers to change their overall security program. The response automation use case has a clear ROI calculation (hours saved multiplied by hourly cost of security engineer) that made it self-selling.

Differentiation today:

- Six years of production data: Questions, answers, and source document mappings from 200+ customers across multiple frameworks. This corpus is a training and benchmarking asset that new entrants cannot easily replicate.
- Portal-native AI agents: The ability to navigate OneTrust and Archer portals as a browser agent -- not just generate Word document responses -- is a meaningful capability.
- Audit-ready source linking: Enterprise compliance teams require traceability. An AI-generated answer without a source citation is not usable for an audit-defensible response.
- Market positioning: Claiming "market leader in security questionnaire response automation" with named Fortune 500 customers (Adobe, McKinsey, TeamViewer) provides social proof that accelerates sales in a trust-sensitive category.

---

## 6. Customer Profile

Current customers include:

- Fortune 500 enterprises with large security teams: Adobe, McKinsey and Company, TeamViewer, CMA CGM -- organizations that receive dozens to hundreds of DDQs per year
- High-growth tech companies: Deel, Retool, TCN -- companies scaling enterprise sales fast and needing to respond to customer security reviews without proportional headcount growth in their security/compliance functions

The buying profile: Security, GRC, or Legal teams own the purchase. The trigger is typically a deal that was delayed or lost because a questionnaire response took too long, or a new CSO/VP of Security who sees the volume of manual effort being spent on questionnaire responses.

---

## 7. Business Model and Pricing

Pricing not publicly disclosed. The category standard is annual SaaS subscription, likely structured as:

- Base platform fee for knowledge base management and AI generation engine
- Per-user or per-seat pricing for security and compliance team members accessing the tool
- Volume-based tiers for companies with high questionnaire volumes (number of questionnaires processed per year)
- Enterprise add-ons for portal integrations (OneTrust, Archer) and Trust Center hosting

Comparable public pricing from competitors (Vanta Questionnaires, Conveyor, Responsive) ranges from approximately 15,000-60,000+ USD per year for mid-market to enterprise. Given Skypher's Fortune 500 customer base, average contract values likely exceed 30,000 USD annually with enterprise deals in the 60,000-150,000 USD range.

---

## 8. Competitive Landscape

The security questionnaire automation space has become increasingly crowded since 2022:

- Vanta: Started with continuous compliance (SOC 2 automation) and added questionnaire response as a product line. Large customer base, strong brand in the SMB-to-mid-market compliance space.
- Drata: Similar to Vanta -- compliance automation platform with questionnaire response capabilities. Competing aggressively.
- Conveyor: Purpose-built for security questionnaire response and Trust Centers. Strong product focus, venture-backed, growing.
- Responsive (formerly RFPIO): RFP response automation platform that extended into DDQ/security questionnaire workflows. Large enterprise base.
- Prevalent, Archer (RSA), OneTrust: Buyer-side vendor risk management platforms that increasingly include questionnaire distribution tools.

The critical question is whether Skypher's 6-year head start and 200+ customer base is a durable moat or whether the product can be replicated quickly. In the current LLM environment, the underlying AI capability is commoditizing fast -- differentiation must come from data, integrations, and customer relationships.

---

## 9. Expansion Path

1. ESG questionnaires: ESG due diligence is becoming mandatory for large enterprise suppliers. The question-and-answer automation approach translates directly, and Skypher's existing enterprise relationships are the right channel.
2. RFP response automation: Expanding from DDQs to full RFP response (a larger market). The knowledge base and AI generation capabilities are transferable.
3. Buyer-side vendor risk management: Rather than just helping vendors respond, building tools for the buyer to analyze and score the responses they receive -- a platform play that monetizes both sides of the questionnaire transaction.
4. Compliance program automation: Using the questionnaire response knowledge base as the foundation for broader GRC automation -- policy management, control mapping, audit evidence collection.
5. Geographic expansion: The company's Paris office and European founding team position it to serve DACH, French, and broader EU markets where GDPR and DORA (Digital Operational Resilience Act) compliance requirements are intensifying.

---

## 10. What Is Missing from Public Data

- Team size discrepancy: The company description mentions "30+ people" but the YC profile lists 12. This may reflect a restructuring, layoffs, or inaccurate historical data. Current headcount is unclear and important for understanding burn rate and organizational capacity.
- Revenue trajectory: Founded in 2019 with 200+ customers -- what is the current ARR, and is it growing? A 2019-founded company with Fortune 500 customers that has not raised a disclosed venture round beyond YC is an unusual profile that warrants explanation.
- Churn and expansion data: Are the 200+ customers growing their usage, or is Skypher facing pressure from Vanta and Drata who bundle questionnaire automation into broader compliance platforms?
- Product differentiation vs. Vanta: Vanta has massive distribution through its compliance automation platform. If a prospect already has Vanta, what specifically does Skypher offer that Vanta's questionnaire module does not?
- The trust center product: How many customers have adopted the Trust Center product, and is it generating meaningful inbound questionnaire deflection?

---

## 11. Founder Interview Questions

1. You were founded in 2019 and claim 200+ customers including Adobe and McKinsey. What is your current ARR, and how has growth trended over the past 24 months as the competitive landscape (Vanta, Drata, Conveyor) has intensified?

2. The YC profile lists the team at 12, but historical descriptions referenced 30+ people. What happened to the team size, and what does the current organizational structure look like across your New York and Paris offices?

3. Vanta and Drata are offering questionnaire response automation as part of a broader compliance automation platform. When a prospect already has Vanta, what is your specific competitive argument, and what is your win rate against Vanta in competitive deals?

4. You claim 96% accuracy with source-linked, audit-ready responses. How is this accuracy measured -- against what benchmark or ground truth -- and what happens in the 4% of cases where the AI generates an inaccurate answer that gets submitted to a buyer?

5. Your portal navigation agents work with OneTrust and Archer. What is the technical approach -- browser automation, API integration, or visual AI -- and how do you handle portal UI changes that break the agent workflow?

6. The company has been operating since 2019. What financing structure supports the business today -- is the company profitable or near-profitable on its current customer base, or is it raising new capital, and if so, what is the use of funds?

7. McKinsey and Adobe are named customers. Are these enterprise agreements with multiple teams across the organization, or departmental pilots with individual teams? What does expansion within a large customer look like?

8. ESG questionnaires are growing as a category. Have you already deployed ESG questionnaire automation with any customers, and how does ESG-specific content (supply chain carbon data, DEI metrics, governance documentation) differ technically from security questionnaire content?

9. What is the biggest technical challenge in achieving consistent accuracy across the wide variety of questionnaire formats and portal interfaces you encounter, and how are you solving it?

10. Looking at the next 3 years, do you see Skypher as remaining a focused best-of-breed questionnaire automation tool, or expanding into a broader GRC platform -- and what does that strategic choice mean for who you compete with and who your buyer is?
