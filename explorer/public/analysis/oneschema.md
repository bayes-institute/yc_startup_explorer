# Investment Memo: OneSchema

**Batch:** S21 | **Stage:** Seed / Series A | **Category:** AI Data Operations / Agentic ETL  
**Location:** San Francisco, CA | **Website:** https://www.oneschema.co  
**Team Size:** 20 | **Funding:** $6.3M seed (General Catalyst, Sequoia, YC)

---

## 1. Industry Reality and Underlying Pain

Every company that takes data from external clients, partners, or acquired systems faces the same grinding problem: the data arrives in unpredictable formats. A CSV might have 47 columns where the system expects 12. It might use Account No. where the schema says account_id. Dates appear in four different formats across four files. Amounts are in local currencies, but the system expects USD. Mandatory fields are missing. Duplicate rows exist.

This is not a niche problem. It is the invisible cost center inside virtually every professional services firm, financial institution, insurance company, logistics operator, consulting practice, and enterprise software vendor that handles client data as part of its value delivery. The people doing this work are typically operations analysts or data engineers, and hours of their week are consumed by data wrangling that is simultaneously too complex for simple automation and too repetitive to be worth human attention at scale.

The economic waste is substantial: a consulting firm with 50 analysts spending 10% of their time on data normalization is burning $500K+ per year on work that produces no insight. And the speed cost is worse: client project timelines are extended by days or weeks because the data prep step blocks everything downstream.

---

## 2. Why This Problem Deserves a Company Now

OneSchema’s founding moment (S21) was well-timed for a specific initial product: the embeddable CSV importer. This solved a narrow but painful problem for SaaS companies, letting customers upload their own data files without the product team having to build and maintain a custom importer.

The pivot to AI agents for data operations reflects a more important timing argument:

- **LLMs can now read and reason over messy data.** A model can look at a column labeled Acct# and infer it maps to account_id with high confidence. It can detect date format inconsistencies, flag anomalous values, and propose transformation rules that previously required either deterministic rules (brittle) or human judgment (expensive).
- **Enterprise AI adoption created a pull market.** Data operations teams are under pressure to demonstrate efficiency gains from AI. OneSchema sells directly into that mandate.
- **Regulated industries have massive, entrenched data prep problems.** Financial services, insurance, and healthcare generate enormous volumes of structured but non-standard data from external sources. These industries have the budget, the pain, and the regulatory need for auditable, reliable data standardization.

---

## 3. What Customers Did Before

Data operations teams used a combination of approaches:

1. **Manual Excel/Google Sheets transformation.** Analysts built VLOOKUP formulas, manually renamed columns, and eyeballed data quality. Slow, error-prone, and creates tribal knowledge that leaves when analysts do.
2. **Custom Python/SQL scripts.** Data engineers built one-off ETL scripts for each client or data source. These require maintenance, break when formats change, and take engineer time better spent elsewhere.
3. **Traditional ETL/ELT tools (Talend, Informatica, MuleSoft).** Powerful for structured, high-volume data pipelines from known sources. Poorly suited for ad-hoc, semi-structured, format-variable client data.
4. **Offshore data cleaning teams.** Some organizations hired low-cost offshore staff to manually normalize files. Works at modest scale but does not improve with volume and introduces data governance risks.

All approaches share a fundamental flaw: they require human judgment or deterministic rules for each new data source, meaning cost scales with volume rather than improving.

---

## 4. Product Mechanics

OneSchema’s current product, AI agents for data operations, automates the full lifecycle of external data intake:

- **Agentic ETL.** The system ingests raw files (spreadsheets, CSVs, legacy system exports) and applies AI-driven agents to understand the source schema, map it to the target schema, and transform the data accordingly.
- **Schema inference and mapping.** Rather than requiring deterministic mapping rules, agents infer intent from column names, values, and context. This handles the long tail of variation that rules cannot anticipate.
- **Data quality and validation.** Agents detect anomalies, missing values, format inconsistencies, and outliers. Issues are surfaced with explanations, not just error codes.
- **Reconciliation.** Where data from multiple sources must be reconciled (matching records, resolving duplicates, validating cross-file consistency), agents handle the matching logic.
- **Workflow orchestration.** The platform connects intake, transformation, validation, and delivery steps into auditable workflows, important for regulated industries where every transformation decision must be traceable.
- **Enterprise integration.** Targets regulated enterprises specifically, emphasizing auditability, security, and the ability to connect with legacy systems that have no API.

---

## 5. Key Wedge and Differentiation

The original wedge (embeddable CSV importer for SaaS) was elegant and drove early adoption and the $6.3M seed from General Catalyst and Sequoia. The current wedge (AI agents for data operations in regulated enterprises) is a meaningful expansion but requires a different sales motion.

The differentiation in the current positioning:

- **Context-aware transformation, not rules.** AI agents can handle the long tail of format variation that kills deterministic ETL pipelines. This is the core technical differentiator.
- **Regulated enterprise focus.** Financial services firms, consulting practices, and insurers have large, painful, recurring data standardization problems and the compliance requirements that make them willing to pay for auditability.
- **Even when there is no API.** Targeting legacy system integration explicitly rules out cloud-native competitors who assume API-accessible data.
- **End-to-end automation platform.** The positioning as a complete automation platform for data operations teams suggests OneSchema is building a workflow layer, not just a one-off transformation tool.

---

## 6. Customer Profile

**Original ICP (embeddable importer era):** Developer or CTO at a B2B SaaS company building a product that needs to accept customer data uploads. Purchase motivated by the cost of building and maintaining their own importer.

**Current ICP (AI data operations era):** Operations or data team at a regulated enterprise with recurring, large-scale external data intake. Likely a VP of Operations, Head of Data, or COO-level sponsor. The specific framing around RFIs (Request for Information forms) suggests active targeting of asset management, financial advisory, or consulting firms.

The pivot to regulated enterprises suggests OneSchema is moving upmarket, which implies longer sales cycles but larger ACVs and stickier retention.

---

## 7. Business Model and Pricing

Specific pricing is not publicly available. The category and customer profile suggest:

- **Usage-based or workflow-based SaaS pricing.** Likely charged per volume of data processed, per workflow run, or per integration. Regulated enterprise buyers prefer predictable annual contracts.
- **Enterprise contract structure.** Given the target buyer, OneSchema likely pursues annual or multi-year contracts with procurement-cycle pricing, not self-serve monthly billing.
- **Services component.** Data operations transformations often require initial setup and professional services engagement for enterprise customers.

At $6.3M raised (2022 seed) with a 20-person team in 2026, the company has been capital-efficient. This either reflects strong ARR self-sufficiency or indicates they are running lean in a tough market. A follow-on raise would provide more signal on growth trajectory.

---

## 8. Competitive Landscape

- **Traditional ETL/ELT (Fivetran, Airbyte, dbt):** Excellent for structured, API-connected data pipelines between known systems. Not designed for semi-structured file intake from external parties with variable formats.
- **Informatica, MuleSoft, Talend:** Enterprise data integration platforms. Powerful but expensive, require significant implementation effort, and are oriented toward IT-managed pipelines rather than ops-team-managed file intake.
- **RPA tools (UiPath, Automation Anywhere):** Can automate repetitive data manipulation tasks but lack the AI inference capability to handle format variation without brittle rules.
- **Embedded CSV importers (Flatfile, Dromo):** Original competitors in the embeddable importer space. Flatfile in particular is a well-funded direct competitor in that original category.
- **Custom code / offshore teams:** The build-vs-buy alternative that OneSchema competes against most directly.

OneSchema’s clearest competitive advantage is the combination of AI-driven schema inference, end-to-end workflow automation, and a focus on regulated-industry data governance requirements.

---

## 9. Expansion Path

**Phase 1 (Original):** Embeddable CSV importer sold to SaaS developers. Established initial product, early revenue, and foundational credibility.

**Phase 2 (Current):** AI data operations agents for regulated enterprises. Expanded ICP, larger ACVs, higher value-creation story.

**Phase 3:** Horizontal expansion across regulated industries. Financial services to insurance to healthcare to government. Each vertical has specific data standards (ACORD for insurance, HL7/FHIR for healthcare) that create specialized mapping libraries, a compounding advantage.

**Phase 4 (Platform):** The agent-driven data operations platform could expand into broader data quality management, lineage tracking, and automated reporting, becoming the system of record for enterprise data intake operations.

The schema mapping library that accumulates across customer deployments is a potential data moat: every new client data format encountered and learned becomes part of the platform’s inference capability for all future customers in the same industry.

---

## 10. What Is Missing from Public Data

- **Growth trajectory post-pivot.** OneSchema pivoted from embeddable CSV importer to AI data operations. Whether the pivot is gaining commercial traction or is still in product-market fit exploration is unclear.
- **Revenue and ARR.** The $6.3M seed was raised in November 2022. With a 20-person team in 2026, the company has been operating for 3+ years on this capital. Current ARR and whether they have raised additional capital are critical unknowns.
- **Founder background depth.** Andrew Luo’s profile does not reveal deep data engineering or enterprise sales experience. The ability to navigate regulated enterprise procurement is a key execution risk.
- **The pivot’s impact on original customers.** SaaS developers who embedded the original CSV importer have a different product expectation than enterprise data operations buyers. Whether OneSchema has successfully retained and upsold original customers, or is effectively starting fresh, matters.
- **Competitive intensity from Flatfile.** Flatfile is a well-funded direct competitor in the CSV importer category and is also moving toward AI-enhanced data operations.

---

## 11. Founder Interview Questions

1. You started as an embeddable CSV importer and repositioned as AI agents for data operations. Walk us through that strategic shift: what happened in the business that told you the original product had a ceiling, and what is the evidence that the new positioning is working?

2. Your current website targets regulated enterprises and mentions RFIs specifically. Who is your largest customer today, what does a typical deal look like (ACV, sales cycle length, buying committee), and how did you close them?

3. AI-driven schema inference is your core technical differentiator. How does it actually work: is it a fine-tuned model, prompt engineering over a base model, or a proprietary approach? And how do you handle the error case where the AI misinterprets a column mapping in a way that silently corrupts the data?

4. Flatfile has raised significant funding and is also moving into AI-enhanced data operations. How do customers differentiate between you and Flatfile in practice? When you lose a deal, who wins it and why?

5. Your seed round was announced in November 2022. That is over three years ago with a 20-person team. Have you raised additional capital since then? What is your current ARR, and what is the growth rate over the past 12 months?

6. Regulated industries like financial services have strict requirements around data handling: GDPR, SOC 2, data residency. Walk us through your compliance posture. Are you SOC 2 certified, and how do you handle data residency requirements for EU-based enterprise customers?

7. The RFI use case (standardizing client data submissions to your format) is compelling. How deep does OneSchema go into the investment/financial services workflow, and are you embedded in any specific platform or workflow that creates switching costs beyond the transformation layer?

8. AI data transformation errors in a financial context can have real downstream consequences: a misclassified account type, an incorrect currency conversion. How do you handle the auditability and correction workflow when an agent makes an error? What is your liability model with enterprise customers?

9. You have 20 people. What is the split between engineering, sales, and customer success, and how has the team composition changed since the pivot to enterprise AI data operations?

10. What does even when there is no API mean concretely in your product? Are you doing screen scraping, SFTP-based file exchange, email attachment parsing, or some combination? This seems like a critical differentiator from cloud-native ETL tools: can you walk through a real customer example where this capability was the deciding factor?
