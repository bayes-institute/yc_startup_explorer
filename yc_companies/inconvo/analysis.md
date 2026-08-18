# Investment Memo: Inconvo

**Batch:** S23 (Summer 2023)
**Stage:** Acquired (joined Attio)
**Category:** Developer Tools / AI Data Agents / Analytics
**Location:** Limerick, Ireland
**Team Size:** 2
**Website:** inconvo.com (now redirects to acquisition announcement)

---

> **ANALYST NOTE -- ACQUISITION STATUS:** Inconvo has been acquired by Attio, the agentic CRM company. The company's homepage reads: "Inconvo is joining Attio, the agentic CRM. Natural language access to data belongs at the centre of the tools teams use every day." The open-source Inconvo codebase remains available for developers. This memo is written retrospectively, analyzing the company as it existed as an independent entity, but the acquisition outcome is material context for evaluating the strategic thesis.

---

## 1. Industry Reality and Underlying Pain

Every SaaS product sitting on a production database contains answers that its users need but cannot access. A customer success manager wants to know which accounts have not logged in for 30 days. A product manager wants the count of users who completed onboarding but never used feature X. A sales leader wants to see which enterprise customers are approaching their seat limit. Each of these questions requires a database query -- and most of the people asking them cannot write SQL.

The traditional solution has been to route data questions through the analytics or engineering team. This creates a bottleneck that is expensive (engineering time), slow (days rather than minutes), and frustrating for both sides. The analyst or engineer becomes a query translation service, spending hours on questions that take seconds to answer if you know SQL; the business user waits and often gives up, making decisions without the data they need.

Business intelligence tools (Looker, Tableau, Metabase) address this partially -- they allow non-technical users to explore pre-built dashboards -- but they require significant upfront work by engineers to define the semantic layer, and they cannot answer novel questions outside the dashboard structure.

The deeper pain, which Inconvo specifically targeted, is the customer-facing version of this problem: SaaS companies who want their own customers to be able to query data about their accounts, usage, and performance without requiring a support ticket or a CSV export. A B2B SaaS with 500 enterprise customers each asking the same three data questions is wasting enormous support capacity on query translation that could be automated.

---

## 2. Why This Problem Deserves a Company Now

The emergence of large language models capable of generating reliable SQL from natural language -- particularly GPT-4 and subsequent models -- changed the technical feasibility of this problem in 2023. Prior NLP approaches to text-to-SQL had accuracy rates that made them unusable in production. GPT-4 class models, combined with careful schema representation and query validation, achieved accuracy high enough to be production-viable for the first time.

Inconvo was founded in S23, the batch immediately after ChatGPT's release, making it one of the earliest companies to build a production-grade text-to-SQL product on top of modern LLMs rather than prior NLP approaches. The "open source platform for building data agents on production data" framing reflects the timing correctly -- the developer community was actively looking for infrastructure to build LLM-powered data access, and an open-source approach was the right distribution strategy to capture mindshare in that community.

The customer-facing angle (embedding the query interface in a SaaS product for the SaaS company's own customers) was a smart wedge because it combined two motions: developer tool adoption (via open source) and enterprise SaaS sales (the SaaS company paying for the hosted service).

---

## 3. What Customers Did Before

**Internal analytics teams:** Companies building customer-facing analytics hired BI engineers to build dashboards in Metabase, Looker, or Tableau. These dashboards answered the questions the BI team anticipated; novel questions went unanswered or back into the request queue.

**CSV exports and Excel:** The most common "solution" to custom data questions was exporting data to CSV and letting the customer do their own analysis in Excel or Sheets. This is time-consuming for support teams, exposes raw data, and produces inconsistent results.

**Support tickets:** Customers asking complex data questions opened support tickets. CS teams queried the database manually or routed to the analytics team. This is the single biggest time sink that Inconvo was designed to eliminate.

**Embedded analytics platforms (Sigma, Holistics, Luzmo):** These allow SaaS companies to embed pre-built dashboards for their customers. They address the "view your data" use case but not the "ask a novel question" use case. They are also typically expensive and require significant implementation effort.

**Direct SQL access for power users:** Some SaaS companies give technical customers read-only SQL access. This works for the 5% of customers who are technically sophisticated and destroys the experience for the other 95%.

---

## 4. Product Mechanics

Inconvo operated as an open-source platform with a hosted commercial version:

**Core open-source offering:** A platform for building data agents that connect to production databases. Developers could self-host and integrate the natural language query layer into their own application. Open-source availability drove developer adoption and reduced the "black box" concern for companies handling sensitive production data.

**Key capabilities:**
- **Safe query execution:** The system generates and validates SQL before execution, with guardrails against destructive queries (DELETE, UPDATE, DROP) and scope limitations to prevent data leakage.
- **Permission system:** Queries are executed with the permissions appropriate to the authenticated user -- a customer's data agent can only access that customer's data, enforced at the query generation level.
- **Stateful conversations:** The agent maintains context across a conversation session, allowing follow-up questions without re-specifying the full context.
- **Structured outputs:** Results are returned in structured, application-friendly formats rather than raw database output.
- **Observability:** Query logs, success/failure tracking, and performance monitoring built in.

**MCP server evolution:** Inconvo's second launch ("Build MCP servers for SaaS customers") shows the company pivoting to build on the Model Context Protocol -- Anthropic's standard for connecting AI models to external data sources. This positions Inconvo as infrastructure for the emerging ecosystem of AI agents that need to access structured data, a broader and more durable framing than "text-to-SQL."

**Integration angle:** Inconvo could be called directly from the SaaS application, embedding the natural language interface in the product UI -- the customer of the SaaS company experiences a chat interface; under the hood, Inconvo handles the query generation, validation, and execution.

---

## 5. Key Wedge and Differentiation

**Open-source distribution.** The open-source approach is the correct distribution strategy for developer-facing infrastructure. It allows engineering teams to evaluate and integrate without procurement, builds community trust, and creates a funnel from self-hosted to commercial hosted.

**Customer-facing angle.** Most text-to-SQL tools (Vanna, NSQL, SQLChat) are internal analytics tools. Inconvo's focus on the customer-facing use case -- enabling SaaS companies to embed a query interface in their product -- was a specific wedge that avoided direct competition with Looker/Tableau while addressing a pain point those tools do not solve.

**Permissions and safety.** Production data environments require strict access control. Inconvo's built-in permission system and safe query execution addressed the primary reason engineering teams resist putting LLM-generated SQL near production databases.

**MCP timing.** Pivoting to MCP infrastructure positioned Inconvo at the emerging standard layer for AI-data integration. If MCP becomes the dominant protocol for AI agent data access, being an early MCP infrastructure builder creates a structural advantage.

---

## 6. Customer Profile

**Primary buyer:** Engineering teams at B2B SaaS companies (50-500 employees) who receive a high volume of data-related customer support requests and want to automate them with an embedded natural language interface.

**Champion persona:** A technical co-founder, VP Engineering, or Head of Platform who is personally annoyed by the number of support tickets that are just "can you pull a report on X."

**Secondary audience:** Developer community members building AI agents who need a structured way to connect those agents to production databases.

**Anti-profile:** Large enterprises with established data governance frameworks and dedicated BI teams, who would require extensive compliance review before allowing an LLM-based system to touch production data.

---

## 7. Business Model and Pricing

Inconvo followed the classic open-source commercial model:
- **Free:** Self-hosted open-source version
- **Commercial:** Hosted version with managed infrastructure, SLAs, and support

Pricing for the commercial tier was not publicly disclosed. In the developer-tool/data-infrastructure category, comparable products (Metabase, Retool) price at $500-$2,000/month for small teams and scale into enterprise contracts based on usage and data volume.

The MCP server product represented an evolution toward a usage-based or per-tenant pricing model -- SaaS companies pay based on the number of their customers using the natural language interface, creating a natural land-and-expand motion as the SaaS company grows.

**Acquisition outcome context:** The acquisition by Attio suggests that Inconvo's team and technology were more valuable combined with Attio's CRM context than as a standalone product. Attio is building an "agentic CRM" where natural language data access is a core capability -- the fit is logical. Attio's customer relationships and data about customer interactions are exactly the kind of production data Inconvo was designed to make queryable.

---

## 8. Competitive Landscape

**Text-to-SQL tools:**
- **Vanna AI:** Open-source text-to-SQL with fine-tuning capabilities. Similar open-source positioning but less focused on the customer-facing deployment use case.
- **NSQL (NumberStation):** Enterprise-focused, raised $17M Series A. Less developer-accessible than Inconvo.
- **SQLChat:** Open-source, simple, less production-ready.

**Embedded analytics platforms:**
- **Luzmo (formerly Cumul.io):** Embedded analytics, dashboards, some natural language features. Primarily dashboard-first, not query-first.
- **Sigma Computing:** Spreadsheet-like interface on top of data warehouses. More powerful but not LLM-based and not customer-facing by default.

**AI-native data platforms:**
- **Thoughtspot:** Long-standing "search-to-insight" product. Enterprise pricing, large installed base, but built before LLMs and not optimized for the embedded/customer-facing use case.
- **Hex:** AI-powered data analysis, more analytics-team focused.

**The acquirer (Attio):** Attio is building the modern CRM with AI-native capabilities. The acquisition of Inconvo brings natural language data querying directly into the CRM context. This is a more specific and valuable context for natural language data access than Inconvo's generic "any SaaS database" positioning.

---

## 9. Expansion Path

*(This section analyzes what the expansion path would have been as an independent company; the actual outcome is acquisition.)*

**Internal analytics extension:** After establishing the customer-facing use case, the natural expansion was to offer the same natural language interface for internal analytics -- enabling the SaaS company's own employees to query their production database. This would have doubled the addressable use case within the existing customer base.

**MCP ecosystem play:** As MCP adoption grew, Inconvo could have become the standard library for connecting AI agents to structured production data -- effectively becoming middleware in the AI agent stack. This would have been a high-value, defensible infrastructure position.

**Vertical specialization:** Deep integrations with specific data models (Salesforce CRM data, Stripe billing data, PostgreSQL with specific schema patterns) would have created sticky, vertical-specific products with higher switching costs.

**Why acquisition makes sense:** Attio offers a better distribution channel (direct CRM customer relationships), a more specific data context (customer data rather than generic production data), and the resources to scale the technology. For a 2-person team approaching the limits of what they could build and sell independently, this was the rational outcome.

---

## 10. What Is Missing from Public Data

- **Revenue at time of acquisition.** Whether Inconvo had meaningful ARR or was primarily valued on team and technology (acqui-hire) is unknown. The answer matters significantly for interpreting whether the business model was working.
- **Acquisition price and structure.** No financial terms are disclosed. Given the 2-person team size and early-stage status (S23 YC, likely raised seed), the acquisition was almost certainly sub-$20M but the range is unknown.
- **Reasons for not scaling independently.** The company had 3+ years from YC (S23 to acquisition in ~2026). Understanding whether the constraints were technical, distribution-related, or market-timing would inform future founders building in this space.
- **Open-source adoption metrics.** GitHub stars, forks, and active contributors to the open-source codebase were not disclosed.
- **Customer count and NRR.** Whether the commercial hosted product had a handful of customers or dozens, and whether they were expanding or churning, is not visible from public data.

---

## 11. Founder Interview Questions

1. At the time of the Attio acquisition, what was Inconvo's ARR and customer count -- was this an acqui-hire, a technology acquisition, or a revenue-based acquisition?

2. Looking back at the S23 launch through to acquisition, what was the biggest obstacle to growing Inconvo into a standalone company -- was it technical (LLM accuracy, integration complexity), distribution (finding the right buyers), or market timing?

3. The pivot from "customer-facing analytics" to "MCP servers for SaaS customers" represented a meaningful shift in framing. What drove that pivot, and did it change your customer conversations materially?

4. Production database access with LLM-generated SQL is a security-sensitive proposition. What were the most common objections from engineering teams evaluating Inconvo, and how did you address them?

5. Open-source was your distribution strategy -- how many developers self-hosted Inconvo, and what percentage converted to the commercial hosted version?

6. You are two founders (Eoghan and Liam Mulcahy) based in Limerick, Ireland, building for a primarily US market. How did geography affect your ability to do enterprise sales, customer discovery, and YC networking?

7. Attio positioned the acquisition around "natural language access to data belongs at the centre of the tools teams use every day." Did you pitch this framing as the reason Inconvo fit Attio specifically, and what was the origination story of the acquisition conversation?

8. Text-to-SQL accuracy is the core technical challenge -- what was your query success rate on novel questions against customer schemas, and how did you handle failures gracefully in production?

9. If Inconvo remained independent and raised a Series A, what would you have built next -- the internal analytics use case, deeper MCP integration, or something else?

10. What would you tell a founder starting a similar company today, given the emergence of more capable base models and the MCP ecosystem that now exists?
