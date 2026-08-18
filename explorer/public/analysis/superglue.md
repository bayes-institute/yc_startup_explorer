# Investment Memo: superglue

**Batch:** W25 | **Stage:** Early | **Location:** Germany | **Team:** 6
**Website:** https://superglue.ai | **GitHub:** https://github.com/superglue-ai/superglue
**YC Partner:** Tom Blomfield

---

## 1. Industry Reality and Underlying Pain

Enterprise software integration is a perpetually unsolved problem. The average mid-market company runs 130+ SaaS applications and on-premise systems, yet these systems rarely talk to each other natively. The gap is filled by expensive professional services: implementation consultants, systems integrators (SIs), and internal engineering teams. An ERP implementation for a mid-market company routinely costs $500K-$2M in services fees and takes 12-18 months -- the majority of that cost attributable to data mapping, migration, and configuration work that is repetitive, painstaking, and fundamentally rule-based.

Simultaneously, enterprise AI adoption has created a second, related crisis: AI platforms need clean, structured access to enterprise data, but that data is fragmented across ERP, CRM, databases, and legacy systems. Giving AI agents access to enterprise systems requires the same plumbing -- authentication, schema mapping, access governance, audit trails -- that has always been the bottleneck. The market for enterprise integration software (iPaaS, ESB, ETL) is estimated at $15B+ and growing, yet no incumbent has automated the human coordination and engineering labor at the core of every implementation project.

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this moment different from prior attempts to automate enterprise integration:

First, large language models can now ingest unstructured documentation, API specs, and institutional knowledge and produce high-quality schema mappings and data transformation logic -- tasks that previously required experienced consultants to do manually.

Second, the Model Context Protocol (MCP) and the broader agent ecosystem have created pressure for enterprises to expose their internal systems as structured tool APIs. Every enterprise starting an AI initiative immediately hits the same wall: their data is inaccessible or ungoverned. The urgency is real and the budget is available -- AI budgets are flowing in 2024-2026 even when other software budgets are frozen.

Third, the open-source distribution model has changed the economics of developer tooling. Superglue has crossed 2,000 GitHub stars with a self-hostable product, creating a land-and-expand vector that bypasses traditional enterprise procurement gatekeeping.

## 3. What Customers Did Before

Before superglue, enterprise teams faced several unpleasant alternatives:

- **Hire SIs and consultants:** Firms like Deloitte, Accenture, or specialized VAR partners handle ERP implementations for 1-3x the software cost in services fees. A Sage Intacct VAR described cutting migration hours per project by 80% after switching to superglue -- implying the prior state was consuming enormous billable time on repetitive mapping work.
- **Build internal engineering teams:** Large enterprises staff integration engineering teams who spend months on point-to-point integrations. These integrations are brittle, undocumented, and break when either system changes.
- **Use iPaaS platforms (MuleSoft, Workato, Boomi, Zapier):** These require significant technical expertise to configure, lack AI-native interfaces, and charge usage-based pricing that becomes expensive at scale. They also do not solve the implementation coordination problem -- they provide connectivity, not autonomous execution.
- **Use Excel as middleware:** Smaller organizations synchronize systems via spreadsheet exports, manual reconciliation, and email. This creates compliance risk, data drift, and significant labor overhead.

## 4. Product Mechanics

Superglue ingests company knowledge -- documentation, API specs, existing integration logic, system schemas -- and uses this context to reason about how systems connect. It then executes implementation tasks autonomously:

**ERP Implementation Agent:** Handles NetSuite, Sage Intacct, SAP, Business Central, and Acumatica implementations. The agent maps legacy data to target schemas, migrates records, configures the new system, and maintains ongoing data synchronization post go-live. What previously took months of consultant time compresses to days.

**AI Rollout Agent:** Creates a governed integration layer between enterprise systems (ERP, CRM, databases) and AI platforms like Claude. This addresses the "blast radius" problem the team has written about: as enterprises deploy AI agents with access to real systems, they need fine-grained access control, audit trails, and tool portability enforced at an integration boundary rather than inside each AI application.

**Customer Onboarding Agent:** Designed for software companies that need to connect their platform to customer systems as part of the sales and onboarding process. Cedar (YC) is a cited customer, reducing onboarding from weeks to days.

The product is deployable cloud-hosted or self-hosted, with enterprise features including scheduling, webhook triggers, RBAC, tool versioning, run monitoring, and telemetry. Telemetry is vendor-neutral (OpenTelemetry), so customers retain all instrumentation data even if they leave.

## 5. Key Wedge and Differentiation

The initial wedge is **ERP implementation for the mid-market**, a high-pain, high-cost, and time-bounded engagement where the before/after comparison is stark. This creates demonstrable ROI (80% reduction in migration hours was cited for one Sage VAR customer) that justifies enterprise procurement.

Differentiation rests on three claims:
- **AI-native vs. connector-library:** Traditional iPaaS platforms depend on pre-built connectors. Superglue works from natural language and documentation, handling non-standard systems and custom authentication without pre-built templates.
- **Open-source trust vector:** The 2,000+ GitHub star project gives technical buyers a way to evaluate the product independently, builds community, and creates a moat that is hard for closed-source incumbents to replicate quickly.
- **Governed integration layer thesis:** The team has published thinking positioning them as the architectural answer to the "where does access control live for AI agents" question -- a strategic positioning that could expand the TAM significantly.

## 6. Customer Profile

Current customer archetypes:
- **ERP value-added resellers (VARs):** Professional services firms running fixed-fee ERP implementations who want to increase project margin.
- **Enterprise AI early adopters:** Large organizations (the cited European online marketplace with 100+ AI use cases) trying to connect heterogeneous data sources to AI platforms while maintaining governance.
- **Software companies with complex customer onboarding:** SaaS companies (like Cedar, YC) that must connect to customer systems as part of go-live.
- **Universities and nonprofits:** Organizations with fragmented legacy systems that need to be synchronized but cannot afford traditional SI engagements.

The ICP appears to be mid-market enterprises (200-5,000 employees) with heterogeneous system landscapes and either an AI initiative or an active ERP project.

## 7. Business Model and Pricing

Published pricing: free cloud tier (no credit card required), team plans from EUR99/seat/month, custom enterprise pricing for self-hosted deployments with SSO and SOC 2.

The business model has two revenue vectors:
- **SaaS subscription:** Recurring revenue from organizations using superglue as ongoing integration infrastructure.
- **Implementation services offset:** By enabling VARs and implementation partners to cut project hours dramatically, superglue captures value either through software licensing or a services attach. The partner channel is potentially a high-leverage distribution path.

The open-source model creates a freemium funnel that reduces CAC for technical buyers, with enterprise features (RBAC, versioning, telemetry, self-hosting) providing the upgrade path.

## 8. Competitive Landscape

- **iPaaS incumbents (MuleSoft, Boomi, Workato, Zapier):** Large, entrenched, but fundamentally built around GUI-configured connectors. Not AI-native. MuleSoft charges $75K-$300K+ annually at enterprise.
- **ETL/ELT platforms (Fivetran, Airbyte, dbt):** Focused on data pipeline engineering, not end-to-end system implementation.
- **AI integration platforms (Merge.dev, Apideck):** Unified APIs for SaaS integrations, limited to supported connectors, do not address custom enterprise systems or the governance layer problem.
- **Consulting firms (Deloitte, Accenture, regional SIs):** The most direct substitute -- human-labor-intensive, slow, and not software companies.
- **New entrants:** Various startups building in adjacent spaces, but none appear to have the same combination of open source traction, ERP implementation focus, and enterprise governance positioning.

## 9. Expansion Path

Near-term: expand ERP implementation to cover more systems and deepen the VAR partner channel as a distribution flywheel.

Medium-term: the AI Rollout Agent is potentially a much larger opportunity than ERP implementation. Every enterprise rolling out AI needs a governed integration layer. If superglue becomes the standard for connecting enterprise systems to AI agents, it sits in a critical bottleneck position with network effects.

Long-term: the company's core IP around automating implementation work extends beyond ERP to CRM migrations, data warehouse builds, and compliance system rollouts. The TAM for professional services automation in enterprise software is measured in tens of billions.

Geographic expansion from Germany/Europe into the US market is a natural next step, particularly given that SAP dominates European markets while NetSuite and Salesforce dominate US mid-market.

## 10. What Is Missing from Public Data

- Revenue figures, ARR, and growth rate are not public. The pricing page reveals a EUR99/seat/month floor, but average contract values, seat counts, and churn are unknown.
- The depth of the VAR channel is unclear -- is the Sage VAR case study representative of 5 partners or 50?
- Open-source community conversion rate to paid is unknown. 2,000 GitHub stars is meaningful, but the path from self-hosted user to enterprise customer needs validation.
- The AI Rollout Agent is new enough that customer evidence is thin -- the European marketplace case study is cited but not named.
- Team composition: with only 6 people, the split between engineering, GTM, and customer success matters a great deal.

## 11. Founder Interview Questions

1. The Sage VAR case study shows 80% reduction in migration hours per project -- what does the VAR pay for superglue access, and how does superglue's economics compare to what they bill the end client? Is there a revenue-share or margin-capture model on the time savings?

2. Your blog post describes the "intermediate integration layer" as the correct enterprise AI governance architecture. How many enterprise customers have you signed explicitly for the AI Rollout Agent versus ERP implementation? Where is the budget coming from -- IT versus AI initiative budget?

3. What percentage of your enterprise customers are self-hosted versus cloud? How do you maintain the monitoring relationship with customers who take the product on-premise?

4. The open-source repository has 2,000+ stars. What is your conversion rate from open-source user to paid customer, and what are the most common triggers for conversion?

5. ERP implementation is a project-based engagement by nature -- the implementation ends. How do you ensure recurring revenue after go-live? Is the post go-live data sync a meaningful ongoing revenue stream?

6. What does your go-to-market in North America look like today, and how do you plan to build distribution there as a 6-person team based in Germany?

7. What is your current average contract value, and what do you believe the natural ceiling is for a superglue contract at a mid-market versus large enterprise customer?

8. How do you handle the cold-start problem for companies with poor documentation? How much human input is required before the agent can execute meaningfully?

9. OpenAI, Anthropic, and Microsoft are all building enterprise integration capabilities. How do you think about the risk that AI platforms your customers already pay for build "good enough" integration tooling?

10. You mention that telemetry is vendor-neutral and customers keep all data even if they leave. Is this a strategic choice to build trust with security-sensitive enterprise buyers, or does it create a business model tension where customers feel free to exit?
