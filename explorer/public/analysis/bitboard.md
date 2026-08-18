# BitBoard — VC Analyst Investment Memo

**YC Batch:** P25 | **Location:** San Francisco, CA | **Category:** B2B Analytics / AI-Native BI / Developer Tools
**Team:** 2 co-founders (Connor Jones, CEO; Ambar Choudhury, CTO) | **Founded:** 2025 | **Website:** https://bitboard.work
**Data Confidence:** Low — very early-stage company with no public funding disclosed, no named customers, and minimal press coverage; analysis draws primarily on product documentation (docs.bitboard.work), pricing page, and founders' professional backgrounds

---

## Industry Reality and Underlying Pain

Business intelligence and data visualization is a mature, well-funded market — yet it remains deeply broken for the teams that AI agents are increasingly serving. The incumbent BI stack (Tableau, Looker, Power BI, Mode) was designed around a human analyst workflow: someone connects a data source, manually writes SQL, builds a chart, and publishes a dashboard. That workflow assumes the human is both the data retriever and the insight generator. AI agents have begun disaggregating that assumption. An agent can now write the SQL, execute the query, and synthesize the answer — but there is nowhere reliable to put the output. The agent's answer lives in a chat window, disappears from the conversation context, cannot be scheduled to run again next week, and cannot be shared with a team in a form that preserves the underlying query and assumptions.

The deeper structural problem is that existing BI tools are built around human-authored, human-maintained artifacts. A Looker dashboard is a human-defined view. A dbt model is a human-written SQL file. These tools have no primitive for "agent-generated analysis that a human can inspect, trust, and schedule." When a data analyst uses Claude or Cursor to answer a business question, the result is either a one-time chat response or a code snippet pasted into a notebook that then lives outside the BI infrastructure entirely. This creates a bifurcated data stack: AI-generated insights in chat history, human-curated dashboards in BI tools, with no bridge between them.

The trust problem compounds the workflow problem. Business stakeholders are appropriately skeptical of AI-generated data answers because they cannot inspect the work. When a non-technical executive asks "what was our revenue last Tuesday?" and an AI agent answers "$4.2M," the executive has no way to verify the query, the data source, or the business logic applied. BI tools solved this for human analysts by making the underlying SQL auditable. AI agent answers have stripped that auditability out. BitBoard's core insight is that the solution is not to make agents less autonomous but to make their work more inspectable and persistent.

## Why This Problem Deserves a Company Now

The proliferation of MCP (Model Context Protocol) as a standard for AI agent tool-calling has created a new primitive: agents can now call external tools and write to external systems as first-class operations rather than via brittle workarounds. BitBoard is architected around MCP from the ground up, meaning that any agent — Claude, Cursor, Windsurf, or a custom-built agent — can call BitBoard tools to generate charts, execute SQL, and publish annotated notebooks. This is a 2025-specific opportunity that did not exist in 2023.

The timing also reflects the maturation of the data infrastructure layer. Snowflake, dbt, and the modern data stack created a generation of companies with clean, centralized data warehouses but no good mechanism for making that data accessible to AI agents in a structured, governable way. BitBoard's Git-backed context store — where business definitions, canonical queries, and best practices are version-controlled — bridges the modern data stack (which lives in repos) with AI-native workflows. The product is designed for companies that have already invested in data infrastructure and now need to make that infrastructure legible to agents.

## What Customers Did Before

Before a product like BitBoard, teams building AI data analysis workflows had three inadequate options. The most common was purely conversational: analysts used Claude or ChatGPT directly, got answers in the chat window, then manually copied results into Google Slides or a Notion document for sharing. This approach has no repeatability — the same question asked tomorrow produces a different answer, and there is no audit trail connecting the answer to the underlying data. The second approach was using general-purpose notebooks (Jupyter, Hex) as the output layer, with AI coding assistance generating the code. This preserves the SQL and logic but requires the recipient to be technical enough to read Python — not a realistic expectation for business stakeholders.

The third approach was ignoring agents entirely and staying in the traditional BI stack: analysts maintained Looker or Power BI dashboards manually, AI was used only for drafting documentation or generating initial SQL that was then human-reviewed before being committed. This approach is safe but slow and leaves the agent's analytical capability largely unused. The cost of this workaround is that AI-assisted analysis remains a productivity tool for individual analysts rather than a shared organizational asset. BitBoard's value proposition is converting agent-generated insight from ephemeral personal output into durable team infrastructure.

## Product Mechanics

BitBoard operates as an agent-first analytics workbook with three distinct interaction surfaces. The first is the dashboard/notebook canvas: when an agent (connected via MCP) generates a chart, SQL query, or commentary, that output is written to a persistent, shareable workspace rather than disappearing into a chat window. Teams can view, inspect, and share these agent-generated artifacts as they would a traditional dashboard. The product supports charts, SQL, Python code, and prose commentary in a notebook-style layout — similar to Hex or Observable but specifically designed for agent-generated content.

The second surface is the "Ask" feature — a conversational query interface where users ask questions in natural language and BitBoard retrieves answers by combining a team's shared context (business definitions, canonical queries, internal best practices) with live data from connected sources. Ask supports PostgreSQL, Snowflake, Stripe, Linear, Notion, PostHog, Ramp, and Amplitude. Critically, every answer shows the query, source, and assumptions behind the result — solving the trust problem by making AI reasoning auditable. Answers can be saved back to the shared context, so the team's collective knowledge compounds over time.

The third surface is the Git-backed context store. BitBoard uses Git as the underlying versioning system for business context, canonical queries, and best practices. Data owners can approve changes via pull request — a workflow familiar to engineering teams — while non-technical users interact with the business layer without needing direct repo access. This architecture means that BitBoard's "brain" lives in source control rather than in a proprietary database, avoiding the data lock-in that plagues traditional BI platforms and enabling integration with existing data engineering workflows. The MCP layer allows external agents to both read from and write to this context store, creating a feedback loop where agent usage enriches the shared knowledge base.

## Key Wedge and Differentiation

BitBoard's wedge is the gap between "AI can analyze data" and "teams can rely on AI-analyzed data." Existing BI tools solve the reliability and shareability problem but not the AI-generation problem. Existing AI agents solve the generation problem but not the reliability and shareability problem. BitBoard's specific insight is that the missing primitive is a persistent, auditable workspace designed for agent output — not another chat interface or another BI tool.

The Git-backed context architecture is a meaningful differentiator because it aligns with how data engineering teams already work. dbt models live in Git. Analytics engineering workflows use PRs for review. BitBoard's context store plugs into this existing workflow rather than creating a parallel system. This is a credibility play for technical buyers — it signals "we understand how your data team works" in a way that Tableau or Power BI cannot claim. The flat-rate pricing (no usage billing at $49/seat for teams) is also differentiated from competitors that charge per query or per AI token, which creates unpredictable costs for teams trying to deploy AI analytics at scale.

## Customer Profile

BitBoard's ICP (inference based on product design and pricing) is a data analyst, analytics engineer, or head of data at a Series A-C technology company that has invested in a modern data stack (Snowflake + dbt or similar) but is struggling to make AI-generated analysis reliable and sharable. The buyer is likely the head of data or engineering, motivated by reducing the time analysts spend answering the same business questions repeatedly. The user is the analyst or the AI agent itself — the product is designed to serve both human and machine as first-class users.

A secondary ICP is the data-curious operator (head of growth, head of finance, head of product) who wants to query business data in natural language without asking an analyst. For this user, the Ask feature with visible sourcing solves the trust problem that has prevented broad adoption of AI data Q&A tools. BitBoard's pricing at $49/seat is accessible to non-technical operators without requiring a budget approval from engineering leadership, which lowers the barrier to expanding usage beyond the data team.

## Business Model and Pricing

BitBoard offers flat-rate SaaS pricing: free for individuals, $49/seat/month for teams, and custom enterprise pricing. The flat-rate model — explicitly no usage billing — is a deliberate positioning choice against AI-native competitors that charge per query or per AI token. This is a customer-friendly decision that removes a common objection to AI tooling but requires BitBoard to manage AI compute costs internally, which compresses gross margins if not carefully structured. Revenue at the current stage is not disclosed and is almost certainly pre-significant given the early 2025 founding. The team size (2 people) implies burn is very low, giving extended runway on a typical YC check.

## Competitive Landscape

The competitive surface is crowded but fragmented. Hex is the most direct analog — a collaborative data notebook with AI features, raised $52M and positioned at data teams. Hex has first-mover advantage in the "AI + notebooks" category and significantly more resources. Observable (acquired by Databricks), Mode (acquired by ThoughtSpot), and Sigma are additional notebook/BI players. AI-specific competition includes newer entrants: Dot (AI data analyst), Cascade (AI analytics), and increasingly native AI features inside Snowflake (Cortex), BigQuery (Gemini), and dbt. The risk for BitBoard is that the platform vendors (Snowflake, Databricks) have strong incentives to own the AI analytics layer natively and the distribution advantage to do so.

BitBoard's differentiation against Hex specifically is the MCP-first architecture — Hex is built for human analysts using AI, BitBoard is built for agents using humans as reviewers. This is a genuine architectural distinction that could matter as agentic workflows become primary rather than supplementary. Whether that distinction is durable or whether Hex and others simply add MCP support is the critical competitive question.

## Expansion Path

BitBoard's natural expansion follows the analytics value chain in two directions. Upward in complexity: from answering questions to automating recurring reports (scheduled agent runs that refresh dashboards on a cadence), then to proactive anomaly detection (agent notices revenue anomaly and surfaces it without being asked), then to decision automation (agent not just reporting but recommending). Downward in breadth: from data teams at Series A-C startups to broader enterprise teams — finance, operations, sales — who want AI-assisted data access without depending on scarce analyst time.

The Git-backed context store creates a potential platform play: if BitBoard becomes the system of record for a company's business definitions and canonical queries, it becomes deeply embedded in the data stack and difficult to replace. This is analogous to how dbt became the system of record for data transformation — the value is not just the tool but the institutional knowledge encoded in it. A network effect could emerge if agents from different providers (Claude, Cursor, custom) all contribute to and consume from the same context store, making BitBoard more valuable as agent adoption grows.

## What Is Missing from Public Data

BitBoard does not disclose revenue, customer count, or growth metrics. No external funding beyond YC has been announced. Named customers or case studies are not available. The specific AI model(s) powering the Ask feature are not disclosed. Details on how BitBoard handles conflicting or erroneous canonical queries are not publicly described. Competitive win/loss rates versus Hex and other alternatives are unknown. The founders' prior context at Forward — specifically what commercial role Connor Jones played — would inform the go-to-market hypothesis.

## Founder Interview Questions

1. Hex has $52M raised and is actively adding MCP integrations — what is your specific advantage in a head-to-head evaluation against Hex with a data team that already uses both AI coding tools and a collaborative notebook?
2. The Git-backed context store is the core architectural bet — how do you handle the governance problem when a canonical query is wrong or outdated, and who in the organization is responsible for maintaining the context store over time?
3. What percentage of your early users are coming from the data team versus business operators (non-technical users), and does the product currently serve both well or is one persona an aspiration?
4. Snowflake Cortex and Databricks Genie are building native AI querying — what is your argument that a standalone product survives when the data warehouse itself adds this capability?
5. The trust problem (users cannot verify AI-generated answers) is central to your positioning — beyond showing the SQL, what additional governance or verification mechanisms are you building for high-stakes financial or operational queries?
6. Your pricing is flat-rate at $49/seat with no usage billing — how do you manage AI compute costs as usage scales, and what is your path to gross margins that support a venture-scale business?
7. The MCP standard is early and fragmented — what happens to BitBoard's architecture if MCP is superseded by a different agent tool-calling standard, and how defensible is your integration layer?
8. The Ask feature compounds knowledge as queries are saved — how do you handle data that is sensitive or proprietary (salary data, M&A targets, customer PII) that should not be added to the shared context store accessible to all team members?
9. Connor's background is at Forward (AI-enabled healthcare) and BlackRock — what specific customer conversations have validated that the enterprise analytics buyer will purchase from a 2-person team over Hex, Sigma, or their existing BI vendor?
10. What is the path to your first $1M ARR, and what does the customer acquisition motion look like — product-led growth, direct sales, or channel via data infrastructure partners?
