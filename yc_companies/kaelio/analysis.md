# Kaelio -- Investment Memo

**Batch:** Spring 2025 (P25)
**Stage:** Seed / Pre-revenue (open-source GTM)
**Team:** 8
**Founders:** Luca Martial (CEO) -- former data scientist and NLP engineer; Andrey Avtomonov (CTO) -- repeat AI safety founder, formerly at CERN and Dataiku
**Product:** ktx -- open-source context layer for data agents; ktx Cloud (hosted); managed Data Agent
**YC Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

Enterprise data stacks are defined by fragmentation. A single metric like monthly recurring revenue may be defined differently in dbt, Tableau, Salesforce, a finance spreadsheet, and institutional memory. For human analysts this causes debates and reconciliation overhead. For AI agents it causes something worse: confident but wrong answers delivered at machine speed.

The arrival of text-to-SQL agents and LLM-powered analytics tools has not solved this -- it has made the problem more visible. When an analyst runs a dashboard, a human reviewer catches the anomaly. When a data agent generates SQL and returns a number, no such check exists unless the infrastructure around the agent enforces it. Semantic layers (dbt Semantic Layer, Looker LookML, Cube) were the previous generation answer to metric consistency, but they require months of engineering to deploy correctly, often stall at partial coverage, and are built to serve BI tools rather than agents. The proliferation of MCP-compatible agents that can query warehouses directly has created a new urgency: raw schema access without governed business context guarantees hallucination.

The compounding problem is that tribal knowledge does not live in the warehouse. Rules like "exclude pilot customers from ARR calculations until GA" exist in Slack messages, Confluence pages, and analysts' heads. No existing tool ingests that context, connects it to the schema layer, and makes it queryable by agents at runtime.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged around 2024-2025 to make this acutely buildable and acutely needed:

First, the rise of agentic data workflows. Claude Code, Cursor, Codex, and internal copilots are being wired to data warehouses via MCP. Every enterprise that has done this has encountered the metric inconsistency problem at scale.

Second, the MCP standard. The emergence of a common agent protocol means a context layer that exposes an MCP server becomes a single integration point for any agent -- no need to rebuild per-tool.

Third, semantic layer project fatigue. Enterprises have failed at six-month semantic layer projects enough times that they are receptive to an approach that auto-generates the layer from existing evidence (warehouse schemas, BI dashboards, dbt models) rather than requiring manual authorship.

The open-source wedge is well-timed: data engineers are comfortable installing npm packages and reviewing YAML diffs in git. An Apache 2.0 tool that fits into their existing workflow lowers adoption friction to near zero.

---

## 3. What Customers Did Before

Before Kaelio, data teams and their agent infrastructure cobbled together context through a combination of:

- **Long system prompts**: copying metric definitions and schema documentation into agent prompts. This approach does not scale beyond a handful of tables and creates drift as definitions change.
- **Semantic layer projects**: attempting to build a formal semantic layer in dbt, Looker, or Cube. These projects routinely stall at 20-30% coverage and become a maintenance burden.
- **Human-in-the-loop verification**: routing every agent-generated number back to a data analyst for sanity checking, negating the automation benefit.
- **Per-agent prompt engineering**: each new agent receives its own curated context, with no shared governance layer. When a definition changes, every agent's prompt must be updated manually.
- **RAG over documentation**: vector-searching existing docs and feeding retrieved text to the agent. This retrieves prose but does not enforce structured query logic -- agents still hallucinate joins and filters.

None of these approaches provided a governed, versioned, automatically-updated context layer that all agents could query.

---

## 4. Product Mechanics

ktx operates in three stages:

**Ingest and reconcile**: ktx reads warehouse schemas, dbt models, BI dashboards (Looker, Metabase), semantic layer definitions, query history, and free-text documentation. It reconciles these sources into proposed context updates -- metric definitions, entity relationships, business rules -- and surfaces them as reviewable YAML and Markdown diffs.

**Govern and version**: Every durable change lives in git. Data teams review proposed updates, adjust them, and merge through normal pull request workflows. This makes the context layer auditable and reversible. The system continuously proposes updates as new queries are observed and new source evidence appears.

**Serve at runtime**: Agents query the context layer via CLI or MCP server. Given a business question, ktx searches the wiki, resolves the appropriate metric definitions, plans grain and joins, compiles a read-only SQL query, executes it against the warehouse, and returns results. The same approved context is available to any MCP-compatible agent: Claude Code, Cursor, Codex, or custom agents.

ktx Cloud wraps the open-source engine with multi-user workspace, SSO, audit logs, approval workflows, observability on every agent query, and included LLM credits. The managed Data Agent product adds Kaelio-run ingestion and modeling, delivering proactive digests, alerts, and Q&A through Slack or email -- targeting business users rather than data engineers.

The benchmark claim -- number 1 on Spider 2.0-Lite for text-to-SQL -- provides a credible quality signal, though this benchmark tests SQL generation accuracy, not full agent reliability in production settings.

---

## 5. Key Wedge and Differentiation

The open-source engine is the wedge. ktx is Apache 2.0, installable via npm, and runs locally with no infrastructure dependency. This removes the procurement and security review friction that kills enterprise SaaS trials for data teams. Once ktx is embedded in a team's workflow and the context layer is being built, switching costs accumulate rapidly -- the institutional knowledge encoded in the YAML files becomes an asset the team owns.

Differentiation relative to alternatives:

- **vs. dbt Semantic Layer / Cube**: those are author-first systems that require manually writing definitions. ktx auto-generates them from existing evidence, dramatically reducing time-to-value. ktx also targets agent runtime queries, not just BI consumption.
- **vs. raw text-to-SQL (Defog, Vanna, etc.)**: those tools generate SQL from schema alone. ktx adds the business context layer -- metric definitions, business rules, join logic, caveats -- that prevents semantic hallucination even when the SQL is syntactically valid.
- **vs. semantic layer in Looker/Tableau**: those are closed to the tools you use them with. The ktx MCP interface makes the same context available to any agent in any environment.

The git-native governance model is a genuine differentiator for data teams that already operate with dbt: they understand and trust diff-and-review workflows.

---

## 6. Customer Profile

**Primary buyer**: Data engineering and analytics teams at B2B SaaS companies (50-500 person companies), where a small data team (2-8 people) supports multiple internal and external stakeholders. These teams have an existing dbt or warehouse-centric workflow and have started deploying or evaluating AI data agents.

**Secondary buyer**: Larger enterprise data platforms teams (500+ employees) that have evaluated or begun semantic layer projects and found them prohibitively slow to deploy.

**Economic buyer**: VP of Data / Head of Analytics or equivalent, with potential IT/security involvement for ktx Cloud deployment.

**User**: Data engineers and analytics engineers who operate the warehouse and own metric definitions.

**Expansion signal**: The managed Data Agent product targets a second buyer persona -- business operations, finance, CS, and revenue teams -- who want proactive intelligence delivered to Slack without engaging the data team. This is a meaningful expansion opportunity if ktx Cloud adoption validates the underlying context layer.

---

## 7. Business Model and Pricing

The pricing page is sparse (free/cloud/managed tiers described but amounts not published), which is consistent with early-stage enterprise discovery pricing. The model appears to be:

- **ktx (open source)**: free, Apache 2.0 -- the acquisition channel
- **ktx Cloud**: subscription, likely per-seat or per-workspace, targeting data teams. Includes LLM credits, which creates an ongoing compute revenue component alongside the software subscription.
- **Data Agent**: higher-value managed service with Kaelio-run infrastructure, likely value-based pricing tied to teams or workflows served.

The open-source-to-cloud conversion funnel is well-validated in developer tools (dbt, Airbyte, Temporal). The key risk is conversion rate: data teams are adept at self-hosting and may resist cloud products if the open-source version is sufficient for their scale.

The inclusion of LLM credits in ktx Cloud pricing is notable -- it creates a consumption revenue layer and aligns Kaelio's pricing with the value delivered (more agent queries = more value = more revenue) while removing a procurement friction point for buyers who would otherwise need their own LLM API keys.

---

## 8. Competitive Landscape

| Competitor | Approach | Gap |
|---|---|---|
| dbt Semantic Layer | Author-first metric governance | No auto-generation; no agent runtime interface |
| Cube | Semantic layer for BI and APIs | Author-first; no MCP; no business context ingestion |
| Looker (LookML) | Governed BI semantic layer | Closed to Looker ecosystem; no agent interface |
| Defog / Vanna.ai | Text-to-SQL from schema | No governed business context; no git versioning |
| Atlan / DataHub | Data catalog / lineage | Discovery, not agent query execution |
| Glean (data) | Enterprise knowledge search | Prose retrieval, not structured query compilation |

The most credible competitive threat is dbt adding an auto-generation capability to their Semantic Layer and integrating it with their growing agent tooling. dbt already owns the modeling layer for most mid-market data teams and has the distribution to bundle this. Kaelio's head start is in the MCP integration, the git-native governance UX, and the multi-source reconciliation (not just dbt -- also BI, docs, Slack).

---

## 9. Expansion Path

**Near-term**: Deepen integrations (Snowflake, BigQuery, Redshift on the warehouse side; dbt, LookML, MetricFlow on the semantic side; Confluence, Notion on the knowledge side). The "900+ connectors" claim suggests a marketplace strategy.

**Medium-term**: The Data Agent product is the expansion motion into non-technical buyers. If ktx Cloud governs the context layer and proves reliable, selling a Slack-delivered intelligence product to revenue, finance, and ops teams at the same company is a natural land-and-expand sequence.

**Long-term**: As agentic systems proliferate, the context layer becomes foundational infrastructure -- analogous to how dbt became the transformation standard. Kaelio could expand into: (1) cross-organizational context federation for multi-entity companies, (2) compliance and auditability products for regulated industries that need traceable agent outputs, (3) a marketplace of pre-built context templates for common SaaS data sources.

The framing of "context is infrastructure" positions Kaelio not as a point solution but as a platform that other tools integrate with -- a strong long-term positioning if the open-source adoption creates enough gravity.

---

## 10. What Is Missing from Public Data

- **Current adoption metrics**: GitHub stars, npm download counts, and number of active ktx installations are not disclosed. These are critical for evaluating the open-source funnel.
- **Conversion rate from OSS to cloud**: No data on how many ktx users have migrated to ktx Cloud.
- **Specific customer names**: No design partners or paid customers are named publicly.
- **Pricing specifics**: ktx Cloud and Data Agent pricing are not disclosed.
- **Spider 2.0-Lite benchmark details**: The number-one claim needs context -- which date, which model used for SQL compilation, whether it reflects the governed-context setup or raw text-to-SQL.
- **Founder GTM experience**: Luca Martial's NLP/data science background and Andrey's CERN/Dataiku background are technical. No clear evidence of prior enterprise GTM or sales experience, which matters for the cloud product motion.
- **Revenue**: No ARR or revenue figures disclosed.

---

## 11. Founder Interview Questions

1. How many teams are actively using ktx in production today, and what does the distribution look like by company size and warehouse type?

2. What is the conversion rate from the open-source CLI to ktx Cloud, and what has been the primary objection from teams that have tried but not converted?

3. The Spider 2.0-Lite benchmark result is compelling -- walk me through exactly how you set up ktx in that evaluation, and how that setup maps to a real customer deployment.

4. dbt is the obvious acquisition or product extension threat -- their Semantic Layer already covers some of this ground and they have the distribution. How do you think about that risk, and what is the moat that survives a dbt response?

5. The "900+ connectors rolling out soon" claim is ambitious. What is the actual connector roadmap, and how are you prioritizing which integrations drive the most customer value?

6. Your pricing page lists three tiers but no numbers. What has the sales conversation looked like for ktx Cloud -- who is the buyer, what is the budget, and what objections do you encounter most often?

7. Andrey's background is at CERN and Dataiku -- very technical. Luca is in NLP and enterprise data. Who is doing enterprise sales today, and what does the sales cycle look like?

8. The managed Data Agent product targets a different buyer (business teams) than ktx Cloud (data engineers). Are you finding these two motions reinforce each other, or are they creating organizational confusion in your own go-to-market?

9. The git-native governance model is a genuine differentiator for data-team buyers, but it may be a friction point for less technical organizations. How do you plan to serve less-technical buyers who cannot operate a git review workflow?

10. What is the hardest unsolved technical problem in making ktx reliable -- not just for SQL accuracy but for full agent-query fidelity -- and what does your research roadmap look like to address it?
