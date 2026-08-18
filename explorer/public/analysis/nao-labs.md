# Investment Memo: nao Labs
**Open Source Analytics Agent Builder (Cursor for Data)**
*YC Spring 2025 | Founded 2024 | Paris, France | 2 employees*

---

## 1. Industry Reality and Underlying Pain

Data teams in mid-to-large organizations face a perennial problem: business stakeholders want answers from data, but the path from question to answer requires a data analyst or engineer to write SQL, understand the schema, apply business logic, and surface the result in a usable format. This creates a bottleneck where data teams are perpetually backlogged with ad-hoc requests that could, in principle, be handled by a capable AI. The text-to-SQL problem has been studied for over a decade, but production deployments consistently fail for the same reason: the AI does not have enough context about the specific data model, business semantics, and organizational rules to generate reliable SQL for anything beyond trivial queries.

The dirty secret of most AI data tools is that they work in demos on clean, simple schemas and fail on production data warehouses with hundreds of tables, complex naming conventions, undocumented business rules (e.g., revenue excludes internal accounts, or France uses net-60 terms), and evolving dbt models. Data teams who have tried tools like ThoughtSpot Sage, Tableau AI, or generic ChatGPT SQL generation have encountered hallucinated column names, wrong aggregation logic, and metric definitions that are technically syntactically valid but semantically wrong. The result is distrust: even a 90% accurate AI is unusable for self-service analytics if users cannot tell which 10% is wrong.

---

## 2. Why This Problem Deserves a Company Now

The context engineering framing that nao Labs uses is the right diagnosis: the failure mode of AI analytics is not the underlying model, it is the missing context. Frontier models can write excellent SQL when given the right schema, semantics, and rules -- the challenge is reliably and efficiently providing that context at query time. This is a 2024-2025 problem because: (1) LLMs are now good enough at SQL generation that context quality is the binding constraint; (2) dbt has become the standard transformation layer in modern data stacks, creating a structured metadata layer that can be indexed as context; (3) enterprises are actively investing in data democratization initiatives that require non-technical users to get answers without analyst involvement; and (4) the open-source-first motion allows rapid adoption by data engineers who are the true champions and gate-keepers for any data tool.

nao Labs is attempting to be the platform that makes context engineering tractable -- treating it as a software engineering discipline with version control, testing, and deployment, rather than a prompt engineering art form.

---

## 3. What Customers Did Before

Before nao Labs (and tools like it), data teams addressed the business-users-asking-questions problem in two ways. First, they built semantic layers: Looker's LookML, dbt metrics, or custom BI tools that pre-defined approved metrics and locked down what questions could be answered. This works for known questions but fails for ad-hoc exploration. Second, they hired more data analysts and created ticketing systems (Jira, Slack channels) where requests queue up and get processed in days or weeks. The most sophisticated teams also built internal NLP-to-SQL tools using early transformer models -- almost all of which were abandoned as brittle and unmaintainable.

For the data engineer specifically, the tooling situation before nao Labs was: a warehouse console (BigQuery UI, Snowflake Worksheets, dbt Cloud IDE) for query editing; a separate AI coding tool (Cursor, GitHub Copilot) with no warehouse schema access; and manual switching between the two. nao's IDE product collapses this into a single environment where the AI has schema-aware context.

---

## 4. Product Mechanics

nao Labs has two distinct but integrated products:

**nao Framework (Open Source CLI)**: The nao-core CLI allows a data engineer to define the context for an analytics agent as a file system. The nao_config.yaml specifies databases (BigQuery, Snowflake, Postgres, Databricks, etc.), their access patterns (columns, descriptions, previews, profiling), dbt repositories, external documentation sources (Notion pages), and custom rules (RULES.md). The framework then automatically synchronizes context from these sources -- pulling column descriptions from dbt YAML, table descriptions from the warehouse, and business context from external docs -- into a structured folder hierarchy. A unit testing framework allows data engineers to write test questions and measure context reliability (answer rate, accuracy, token efficiency) against a ground truth.

**nao IDE (Desktop App)**: An AI-native data editor that connects directly to the data warehouse without routing data through nao's servers. Key features: full warehouse console replacement (query editor, table browser, column autocomplete, BigQuery dry run cost estimation), AI agent with direct schema access, drag-and-drop data to AI context, chart creation, dbt integration (preview models, view lineage), data stack docs as context, and one-click MCP server installation. Pricing tiers: Free (15-day Pro trial, 5 agent requests/day), Pro (unlimited agent requests, team collaboration), Custom (bring-your-own LLM key, enterprise workspace).

The MCP interface is notable: nao agents can be accessed from Slack, Teams, WhatsApp, Telegram, Claude, Codex, or Cursor -- positioning nao as the analytics context layer regardless of what AI interface the end user prefers.

Both products emphasize security: data connections are local (between the user's computer and their warehouse), no data is sent to nao's servers, and only data the user explicitly shares is sent to the LLM. SOC 2 Type II certified.

---

## 5. Key Wedge and Differentiation

The open-source-first motion is the primary wedge. Data engineers are deeply skeptical of vendor lock-in for their core data stack. An open source framework that a data engineer can inspect, contribute to, and self-host is a fundamentally different trust proposition than a proprietary AI data tool. Open source also accelerates adoption: the framework spreads through GitHub and word-of-mouth within data communities without a sales team.

The context-engineering-as-software-discipline positioning is meaningfully differentiated from competitors. Most text-to-SQL tools treat context as a configuration detail (connect your warehouse, add some table descriptions). nao treats it as a first-class engineering artifact: versioned, tested, deployed, and continuously improved based on measured reliability metrics. This appeals to data engineers who think in terms of CI/CD and quality gates.

The IDE product's security model (no data sent to nao servers, local connections) is a genuine differentiator for enterprise customers who cannot allow data to leave their perimeter. It enables self-hosted deployments without a complex vendor security review.

---

## 6. Customer Profile

Primary ICP: data engineers and analytics engineers at companies with a modern data stack (dbt, BigQuery/Snowflake/Databricks) who are responsible for enabling self-service analytics. Secondary ICP: data platform teams at mid-market to enterprise companies who are building internal analytics agents. The Paris-based team and the founder backgrounds (BCG Gamma data science, head of data at a $100M Series A startup, data infrastructure consulting for French government and scale-ups) suggest initial traction in the European market, though YC affiliation will accelerate US expansion.

---

## 7. Business Model and Pricing

The open source CLI is free and perpetual -- it drives adoption and creates the installed base. Revenue comes from the nao IDE:

- **Free tier**: 15-day Pro trial, unlimited data connections, unlimited AI autocomplete, 5 agent requests/day. No credit card required.
- **Pro tier**: Unlimited agent requests, team collaboration, direct Slack support. Pricing not publicly listed.
- **Custom/Enterprise**: Bring-your-own LLM key (eliminating nao's API cost pass-through), enterprise workspace, centralized billing, dedicated support.

The bring-your-own-LLM-key option reduces nao's unit economics on the enterprise tier (no model cost margin) but dramatically lowers the enterprise buyer's total cost and eliminates a data security concern. This suggests nao expects to monetize primarily on seats/users rather than model consumption.

---

## 8. Competitive Landscape

- **ThoughtSpot Sage / Tableau Pulse / Looker AI**: Enterprise BI vendors shipping NLP/AI layers on top of their existing semantic models. Well-funded and with existing enterprise relationships, but architecturally constrained by their BI tool roots.
- **Hex / Mode / Deepnote**: Collaborative data notebooks with AI features. More developer-friendly than BI tools but not specifically focused on agent context engineering.
- **Cursor / GitHub Copilot**: General-purpose AI coding tools that work in any file, including SQL, but have no warehouse schema awareness unless the engineer manually pastes schema into the context window.
- **Metabase AI / Sigma AI**: Lighter-weight BI tools adding natural language interfaces; similar limitation of being query-layer rather than context-engineering-layer.
- **LangChain / LlamaIndex**: Open source frameworks that a data team could use to build their own text-to-SQL agent. nao competes here by offering the data-stack-specific context engineering layer pre-built.
- **MindsDB / Weaviate**: AI-native database layers with some NL query capability; different architectural approach.

The main competitive risk is that a well-resourced incumbent (dbt Labs, Snowflake Cortex, Databricks AI) ships a native context-engineering layer that eliminates the need for a third-party tool.

---

## 9. Expansion Path

The natural expansion is from data-engineering tooling to a broader analytics intelligence platform. Specific paths: (1) become the standard context layer interface consumed by any AI assistant (the MCP server approach already enables this); (2) expand vertically into specific industries with pre-built context templates (finance, e-commerce, healthcare); (3) build a marketplace of nao context packages that companies can share and reuse; (4) expand the IDE to support not just SQL and dbt but Python data engineering (pandas, PySpark, Polars) workflows; and (5) an upmarket enterprise move offering managed deployment, context governance, and audit trails for regulated industries.

---

## 10. What Is Missing from Public Data

- Revenue and number of paying customers are not disclosed.
- GitHub star count and contributor activity on the open source repo (github.com/getnao/nao) would be the best proxy for developer adoption velocity.
- The IDE pricing for the Pro tier is not listed on the public pricing page.
- Team size of 2 for a Spring 2025 YC company is very early -- the product depth described (IDE, CLI, MCP server, SOC 2 Type II certification, multi-warehouse support) is significant for a 2-person team, raising questions about what is built vs. roadmapped.
- SOC 2 Type II is listed but for a company founded in 2024, this would be unusually fast to achieve -- needs verification of certification date and scope.
- The competitive differentiation vs. dbt Labs' own semantic layer and AI features is not directly addressed in public materials.

---

## 11. Founder Interview Questions

1. What is the current number of active nao IDE users and nao-core CLI installations, and what is the week-over-week growth rate in both?
2. Claire's background is head of data at a Series A startup and BCG Gamma; Christophe has built data platforms for 10+ companies -- how much of your current user base came through your personal networks versus organic discovery, and what does the conversion rate look like from open source CLI users to paid IDE users?
3. SOC 2 Type II is listed on your website for a company founded in 2024 -- when was this certification completed, what was the scope, and which auditor conducted it?
4. The context reliability unit testing framework is genuinely novel -- what does a typical data engineer's context reliability score look like at initial deployment versus after 30 days of iteration, and what is the improvement curve?
5. dbt Labs has explicit roadmap items around AI-assisted development and semantic layer automation -- what happens to nao's value proposition if dbt Cloud ships native context-aware SQL generation?
6. The IDE sends no data to nao's servers -- so what telemetry do you have on how the product is actually used, and how do you make product decisions without usage data?
7. The open source framework is free -- what conversion rate from CLI to IDE Pro have you observed, and what is the median time between initial CLI install and first paid IDE subscription?
8. Your MCP server approach means nao context can be consumed from any AI interface (Claude, Cursor, etc.) -- have you seen any customers primarily use the MCP integration without using the nao IDE at all, and does that cannibalize your IDE revenue?
9. With a 2-person team, how do you prioritize between the framework (open source, distribution), the IDE (revenue), and enterprise sales -- and what does the team need to look like at 12 months to execute all three?
10. The analytics agent space is moving fast -- what is the insight or technical capability that you believe will still be differentiating in 3 years that a well-funded competitor cannot replicate by simply hiring more engineers?
