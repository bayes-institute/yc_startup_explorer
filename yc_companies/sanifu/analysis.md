# Sanifu — VC Analyst Investment Memo

**YC Batch:** S22 | **Location:** Nairobi, Kenya | **Category:** SaaS / Data Engineering / B2B
**Team:** 5 | **Founded:** 2021 | **Website:** https://sanifu.ai
**Data Confidence:** Medium-High — Website, product page, how-it-works, pricing, and two customer case studies captured; no revenue or ARR data disclosed; company originally founded as Patika (receivables automation).

---

## Industry Reality and Underlying Pain

Across emerging market enterprises — and equally in developed markets — the spreadsheet is the universal operating system for back-office data work. Finance teams reconcile bank statements in Excel. Operations teams consolidate distributor sales reports by downloading CSV exports from a dozen portals and stitching them with VLOOKUPs. Supply chain teams match purchase orders to GRNs to invoices across three systems that do not talk to each other. The work is not complex in concept, but it is relentless: it runs every day or every week, consumes hours of analyst time, and fails quietly when someone applies the wrong formula, pastes data into the wrong column, or leaves the company taking their knowledge of "the right way to do it" with them.

This pain is especially acute in mid-market companies in Sub-Saharan Africa, where ERP adoption is growing but the integrations and data pipelines that make ERPs useful in developed markets do not yet exist. A company like Kenchic — Kenya's largest poultry producer — receives orders via email, WhatsApp message, scanned form, and photographed notepad. The order processing team manually extracts data from each of these channels, validates it against a product catalog, checks stock availability, and enters it into the ERP. At volume, this requires a dedicated clerical team that introduces errors, creates processing delays, and cannot scale without proportional headcount growth.

The specific pathology Sanifu targets is what the company calls "spreadsheet workarounds" — manual bridging processes that exist because systems do not integrate and because the cost of building real integrations exceeds what most mid-market companies can justify paying a software engineer. These workarounds are fragile by nature: they depend on a single person's understanding of the rules, break when formats change, and produce results that vary run to run depending on who performed the work.

## Why This Problem Deserves a Company Now

The enabling technology for Sanifu's product has matured at the right moment. LLMs can now extract structured data from unstructured documents (PDFs, scanned images, email bodies) with sufficient reliability to be production-worthy. Entity resolution algorithms can fuzzy-match "Acme Ltd," "ACME LIMITED," and "acme ltd." without bespoke engineering. The combination of natural language instruction, structured workflow capture, and deterministic replay — Sanifu's core architectural insight — was not feasible as an out-of-the-box product before 2022.

The market timing in the African enterprise context is also favorable: Kenyan and East African companies have been consolidating onto ERP systems (SAP Business One, Microsoft Dynamics, Sage, and local alternatives) at an accelerating rate. The adoption of ERP creates a data destination for automation but not the automation itself — which is exactly the gap Sanifu fills. A company that just deployed Microsoft Dynamics has a capable system but still receives orders via WhatsApp and still does its month-end reconciliation in Excel.

The company's pivot from Patika (a receivables automation and payments product for African SMBs) to Sanifu is instructive. The founders discovered, likely through customer conversations, that the general-purpose data processing problem was broader and more durable than the receivables-specific case. The current product reflects accumulated understanding of how African mid-market companies actually move data — not an abstraction from a Western playbook.

## What Customers Did Before

The pre-Sanifu reality, documented in the company's own case studies, is a combination of manual clerical labor and brittle spreadsheet scripts. Kenchic received distributor orders through multiple channels (email, WhatsApp, scanned paper forms) and had order processing clerks manually extract and re-enter data into their ERP. This process required overnight shifts to meet order deadlines, introduced transcription errors that caused downstream fulfillment problems, and created a headcount dependency that made scaling volume proportionally expensive.

Pwani Oil (a major East African FMCG manufacturer) faced similar dynamics: distributors sent orders in formats ranging from a typed list to a blurry photo of a handwritten note. The operations team spent hours cross-checking these against a master product catalog, validating quantities against available stock, and entering clean orders into the system. Order entry taking three times longer than necessary was the measured outcome before Sanifu.

In more analytically sophisticated companies, the alternative was a custom Python or SQL script maintained by a data analyst — fragile because it was undocumented, brittle because it broke whenever source formats changed, and slow to modify when business rules evolved. General AI tools (ChatGPT, Claude) were tried by some customers but failed because they reinvented the process differently each run, producing inconsistent outputs that required re-verification.

## Product Mechanics

Sanifu's architectural differentiator is what the company calls "deterministic replay": once a workflow is defined and executed for the first time, every future run replicates the exact steps rather than re-interpreting the instructions from scratch. This solves the core failure mode of general-purpose AI tools applied to business processes — the probabilistic nature that produces different results from identical inputs. Sanifu's output is predictable and auditable, which is a prerequisite for financial and operational processes.

The user experience is described-in-plain-language-first: the operator describes their workflow to Sanifu as they would explain it to a new employee. Sanifu asks clarifying questions, generates a structured SOP capturing all business rules and exception handling, and then encodes that SOP into a deployable data app. The app connects to the relevant source systems (email inboxes, ERP APIs, spreadsheet exports), executes the steps, writes outputs to built-in data stores, and updates live dashboards — all on a defined schedule or triggered by an event.

The component library is materially deep: 1,000+ native functions covering finance (three-way match, payment allocation, loan amortization), document extraction (invoice, bank statement, purchase order, GRN), entity resolution (fuzzy match, semantic match, business name disambiguation), data validation, statistical analysis, and classification. These are not AI-generated each run — they are tested, deterministic components that behave identically every execution. This is a meaningful engineering investment that creates a switching cost once a customer's business logic is encoded in Sanifu's component library.

The platform also includes 5,000+ integrations, built-in data storage, auto-generated dashboards, approval workflows, scheduling, and a full audit trail. This is positioned explicitly as an alternative to stitching together Zapier plus Airtable plus dbt plus a dashboard tool — a single platform for the full data ops lifecycle.

## Key Wedge and Differentiation

The central wedge is the combination of unstructured input handling with deterministic execution. Most no-code automation tools (Make, Zapier, n8n) require clean, structured inputs — they cannot read a photographed order form or normalize "Sunrise Foods Ltd" against "Sunrise Food Products." Most AI tools that can handle unstructured inputs cannot guarantee consistent outputs. Sanifu occupies the intersection: it ingests messy inputs, applies consistent business rules, and produces repeatable outputs. For financial and operational processes, this intersection is the only viable production-ready position.

The African enterprise market is a secondary strategic differentiator. Sanifu has customer relationships with named reference accounts (Kenchic, Pwani Oil, Kartasi Industries, Peak Accounting Associates) that are credible references in a market where most Western data tools have no footprint. This gives the company a distribution advantage in expanding to other mid-market East African companies, where buyer trust is built on reference relationships rather than analyst reports.

The "captured tribal knowledge" framing is a stickiness driver: once a company's reconciliation logic, matching rules, and approval flows are encoded in Sanifu, migrating to another tool requires re-encoding that institutional knowledge — a significant switching cost.

## Customer Profile

The primary buyer is the head of finance, operations, or supply chain at a mid-market company with $5M to $200M in annual revenue, operating in a context where data volumes have outgrown manual spreadsheet management but IT budgets cannot support enterprise data engineering. In the East African context, this profile maps to FMCG distributors, food manufacturers, logistics companies, and multi-branch retailers. The economic buyer is a CFO or COO; the daily user is a finance analyst or operations coordinator.

A secondary buyer profile emerging from the product's global positioning is the operations or revenue team at a regional SaaS company that needs to consolidate data from multiple sources (billing, CRM, bank) into a consistent reporting format without engineering resources. The SaaS metrics dashboard and investor update builder templates suggest deliberate targeting of this profile.

The decision cycle is typically triggered by a specific crisis: a financial close that took three days because the reconciliation spreadsheet broke, a customer complaint traced back to a data entry error in order processing, or a team member departure that exposed how dependent a workflow was on one person's knowledge.

## Business Model and Pricing

Sanifu uses a credit-based consumption pricing model layered over fixed subscription tiers. The Pay-As-You-Go tier includes usage-based credits with no commitment. The Starter tier includes 217,500 credits per month; Professional includes 693,000; Business includes 1,943,500 with 50 concurrent runs, 50 GB storage, 90-day run history, audit logs, and Slack/WhatsApp support; Enterprise is custom with 100+ concurrent runs, unlimited storage, a year of retention, dedicated support, and on-premises deployment options.

The credit-based model is well-suited to the customer profile: mid-market companies in East Africa often have variable processing volumes (month-end is heavier than mid-month) and credit consumption aligns pricing to actual usage. The model also creates natural upsell triggers — when a customer's workflow runs daily and exhausts their monthly credits, the expansion conversation is data-driven.

Backers include Y Combinator, Goodwater Capital (a consumer-focused growth fund that has recently expanded into B2B), Asymmetry Ventures, and True Culture Fund — a relatively diverse capital base for a Nairobi-headquartered company, suggesting the investors expect both African market growth and global expansion.

## Competitive Landscape

In the Western market, the direct competitor set includes general-purpose automation platforms (Zapier, Make, n8n), no-code data transformation tools (Coefficient, Equals), and AI workflow builders (Relay.app, Bardeen). None of these handle unstructured document inputs well, and none offer the deterministic replay architecture. Sanifu's positioning relative to these tools is: "AI can build the logic, Sanifu is the platform your business actually runs it on" — a distinct separation of the builder interface from the reliable execution layer.

In the AI-native space, tools like Parabola (visual data workflow automation), Retool (internal tools), and Clay (GTM data automation) address adjacent problems but do not handle document ingestion or East African enterprise contexts. The most credible competitive threat in the pure data automation space is Parabola, which has been expanding into document processing.

In the East African market specifically, there are few credible competitors. The incumbent "solution" is custom spreadsheets and manual entry, which is not a vendor — it is a behavior to displace. This gives Sanifu more greenfield opportunity in its home market than it would face competing against entrenched SaaS tools.

The risk is that a large horizontal platform (Microsoft, with Power Automate and Copilot for Excel) expands capabilities that address the same workflow automation problem. However, Microsoft's enterprise minimum contract sizes typically exclude the mid-market segment Sanifu targets, and the document extraction and entity resolution capabilities remain significantly weaker than purpose-built alternatives.

## Expansion Path

The most direct expansion is geographic within Africa: from Kenya to Nigeria, South Africa, Egypt, and Ethiopia — markets with large mid-market enterprise segments and similar spreadsheet-dependent data operations. The reference customers (Kenchic, Pwani) are credible in East Africa; replicating them in West Africa requires business development rather than product development.

The second expansion vector is vertical deepening within existing verticals: FMCG supply chain automation, financial services reconciliation, and healthcare claims processing each have large volumes of document-heavy manual work that maps well to the current product capabilities.

The global SaaS metrics and reporting angle (evidenced by the investor update builder and SaaS metrics tracker templates) suggests a deliberate intention to expand beyond African enterprises into global SaaS companies — a potentially higher-ACV market with less geographic sales friction. However, this market has more competition, and the differentiation story (versus Coefficient, Equals, or even a Notion AI integration) requires more sharpening than the East Africa story does.

The data moat argument is compelling long-term: a platform that encodes business logic for hundreds of companies accumulates pattern knowledge about how mid-market enterprises structure their reconciliation rules, matching logic, and approval flows. This could support benchmarking, template improvement, and eventually AI-generated workflow suggestions that are grounded in real operational patterns rather than synthetic training data.

## What Is Missing from Public Data

ARR, customer count, and churn are not disclosed. The transition from Patika (receivables/payments) to Sanifu (data automation) suggests a meaningful pivot; it is unclear whether any Patika customers converted to Sanifu or whether the customer base was rebuilt from scratch. The team size of 5 is small relative to the product surface area described — it is not clear how many of those 5 are engineers. Specific credit pricing (cost per credit, typical monthly credit consumption for a mid-market use case) is not disclosed on the pricing page, making ACV estimation difficult. The Goodwater Capital investment amount is not disclosed. The status of the company's Patika-era Facebook page versus the current Sanifu brand suggests the rebrand is relatively recent, and it is unclear how much of the go-to-market motion has been rebuilt.

## Founder Interview Questions

1. The pivot from Patika (payments/receivables for African SMBs) to Sanifu (data automation platform) is significant — what specific customer insight drove the shift, and how much of Patika's customer base converted to Sanifu?

2. Your two published case studies (Kenchic, Pwani) are both Kenyan FMCG and food manufacturing companies — is that the deliberate initial ICP, and what does the rest of your customer base look like by industry and geography?

3. Deterministic replay is the core architectural insight — how does the system handle it when source data formats change (a distributor changes their spreadsheet template, an email format shifts), and what does the failure mode look like?

4. You have a team of 5 with a large product surface area (5,000+ integrations, 1,000+ functions, dashboards, approvals, scheduling) — how much of that is built versus federated from third-party services, and what is the actual engineering headcount?

5. Microsoft Power Automate is included in most Office 365 licenses that your target customers likely already pay for — how often does it come up in sales conversations, and what is your counter-positioning?

6. What is your current ACV and ARR, and what does the credit consumption of a typical Starter versus Business tier customer look like in practice?

7. You list Goodwater Capital, Asymmetry Ventures, and True Culture Fund as backers alongside YC — what was the total capital raised, and how does the runway look relative to your current burn rate with a 5-person team?

8. The global SaaS templates (investor update builder, SaaS metrics tracker) suggest an ambition beyond African enterprises — have you signed any non-African customers, and how does the sales motion differ?

9. Your entity resolution capability (matching "Acme Ltd" to "ACME LIMITED") is described as a key feature — is this built on top of a third-party matching library or proprietary, and does it improve with use across your customer base?

10. What does the implementation timeline look like for a new customer from sign-up to first production run, and where in that journey do customers most commonly churn or fail to activate?
