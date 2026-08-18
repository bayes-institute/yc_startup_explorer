# Investment Memo: Upsolve AI

**Batch:** W24 | **Stage:** Seed | **Team:** 5 | **Location:** Remote
**Founders:** Ka Ling Wu (CEO), Serguei Balanovich (CTO)
**Notable:** $1.5M from HubSpot; both founders built Palantir HyperAuto -- 50+ enterprise customers, 8-figure ARR in 2 years at Palantir

---

## 1. Industry Reality and Underlying Pain

Enterprise data teams sit at the center of a structural tension. Every business unit wants self-serve analytics -- instant answers without waiting on a ticket queue. Data teams cannot scale headcount fast enough to meet demand, so they turn to AI. The problem is that generic AI tools know nothing about a specific business: they do not know that revenue in the finance model excludes refunds processed after day 3, or that the mobile segment should always be filtered to activated users, or that the North America cohort definition changed in Q3 2023. Connect any generic LLM to a warehouse and it generates syntactically correct SQL that is semantically wrong. The output looks plausible, passes a casual review, and is then used to make decisions -- which is worse than no answer at all, because it destroys trust in the entire analytics stack.

The root cause is not model quality. It is missing context. Institutional knowledge about KPI definitions, data model quirks, business rules, and historical exceptions lives nowhere that an AI can access. It is in Notion docs, Slack threads, SQL comments, and people's heads.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge now: (1) LLMs are genuinely good enough at SQL generation that the bottleneck has shifted from model capability to grounding and governance; (2) the embedded analytics market is maturing -- SaaS companies want to offer analytics to their own customers, creating a second buyer persona beyond internal data teams; and (3) governance and trust requirements are tightening as analytics outputs feed into automated workflows and financial reporting. The market window is narrow: if generic models solve grounding on their own, the moat collapses. But grounding requires business-specific encoding, which is a workflow problem, not a model problem -- and workflow moats compound over time as customers encode more context.

---

## 3. What Customers Did Before

Before Upsolve, data teams had three options. First, build a custom semantic layer (dbt metrics, LookML, Cube) -- expensive to maintain, not inherently AI-ready, and still requires a translation layer to surface to end users via AI. Second, deploy a BI tool (Tableau, Looker, Power BI) and hope business users can self-serve -- they cannot; dashboards go stale and power users always end up back in Slack asking the data team. Third, attempt to prompt-engineer a generic LLM with schema context and business rules -- works for demos, fails in production because context windows overflow and institutional knowledge is never systematically captured. Data teams also evaluated purpose-built tools like ThoughtSpot, Atlan, or early text-to-SQL startups -- all sharing the same flaw: no structured mechanism for encoding tribal knowledge that makes a given company's data meaningful.

---

## 4. Product Mechanics

Upsolve is organized around Agent Studio, a two-sided platform with distinct workflows for data experts and for end business users.

On the data team side: (a) Data Model and Schema -- connect data sources (50+ connectors), choose which tables and columns the agent sees, annotate with business meaning, flag deprecated fields, and define relationships the LLM should respect. (b) System Prompts -- encode KPI definitions, behavioral rules, and data governance guardrails as structured instructions the agent always follows. (c) Golden Assets -- provide worked examples of correct query-answer pairs; the agent uses these as few-shot references for common question patterns.

On the deployment side: once the agent is configured and tested through an evaluation framework, it is embedded into a product or internal tool via a hosted frontend with multi-tenancy, row-level security, and RBAC. Business users ask questions in natural language and receive answers that respect all encoded context. Every interaction generates an eval log -- gaps surface as failures, and fixing them means adding context rather than retuning a model.

An MCP App layer allows the agent to be surfaced through Claude Desktop or other agentic interfaces. Enterprise tier adds BYOM (bring your own model -- Azure OpenAI, AWS Bedrock), on-prem/VPC deployment, SAML SSO, HIPAA, and Forward Deployed Engineering where Upsolve engineers embed with the customer data team.

---

## 5. Key Wedge and Differentiation

The wedge is the context layer as a product category. Upsolve frames Agent Studio not as a query tool but as the encoding infrastructure that makes any analytics agent trustworthy. This is meaningfully different from text-to-SQL tools: it is a systematic workflow for capturing institutional knowledge, testing it against real queries, and maintaining it over time as data models evolve.

The Palantir HyperAuto pedigree is a concrete differentiator: the founders have already built and sold a version of this at enterprise scale. They understand the deployment reality -- that the demo always works and production always fails -- because they lived through it. The evaluation and monitoring loop (every question generates an eval, gaps surface as failures) is not common in the competitive set and directly addresses the production failure mode.

The embedded analytics tier (Team/Enterprise with embeddable frontend, multi-tenancy) extends TAM significantly: the buyer is no longer just internal data teams but SaaS product companies who want to offer white-labeled AI analytics to their own customers without building and maintaining it in-house.

---

## 6. Customer Profile

Primary buyer: data team lead or VP of Data at a company with 50-5,000 employees, mid-market to enterprise SaaS, where the data team is 2-15 people fielding far more insight requests than they can handle. Secondary buyer: product teams at SaaS companies who want to embed an analytics layer for their customers.

The customer has already tried generic LLM integrations, found them unreliable in production, and is now looking for something that actually works. They are likely running dbt or a modern data stack, have a Snowflake, BigQuery, or Databricks warehouse, and have non-technical stakeholders (finance, sales ops, marketing) who want self-serve access to data.

HubSpot investment (vs. just being a customer) suggests the embedded analytics angle is particularly compelling to platform companies with large customer bases.

---

## 7. Business Model and Pricing

Credit-based consumption: one credit equals the simplest AI response; analytical queries cost 5-10 credits; capped at 20 credits per complex query. Plans:

- **Free:** 2,000 one-time credits. No credit card required. Evaluation tier.
- **Pro:** $500/month (or $400/month annual) -- 2,000 credits/month, $0.05/credit overage. Single-tenant.
- **Team:** $2,000/month (or $1,600/month annual) -- 10,000 credits/month, multi-tenancy, RBAC, embeddable frontend, AI dashboards, semantic layer tooling.
- **Enterprise:** Custom -- BYOM, on-prem/VPC, SAML SSO, HIPAA, Forward Deployed Engineering, 24/7 Slack support.

The credit model is reasonable but carries two risks: customers perceive consumption pricing as unpredictable, and the ~200-question free tier is thin for serious evaluation. The Team tier at $2K/month is the clear revenue-generating wedge; Enterprise with FDE is where margin is highest but also most service-dependent.

---

## 8. Competitive Landscape

- **ThoughtSpot / Looker / Power BI (AI features):** Large incumbents adding AI to existing BI. Legacy architecture not designed for agent-first workflows; no systematic context encoding.
- **Atlan / Alation / Collibra:** Data catalog and governance tools -- store metadata but not designed to power a conversational agent or deploy to business users.
- **Text-to-SQL point solutions (Vanna, Defog, etc.):** Narrowly focused on query generation; no structured context management, no evaluation loop, no embedded analytics.
- **Hex, Mode, Observable:** Analyst-facing notebooks adding AI. Not designed for business-user-facing deployment or multi-tenant embedding.
- **Palantir AIP:** Most comparable in philosophy (context encoding, governance, enterprise deployment) but priced at 7-8 figures and requires the Palantir professional services machine. Upsolve is the self-serve version.

The primary competitive risk is that Snowflake Cortex, BigQuery Analytics Hub, or Databricks AI/BI commoditize the query layer. The moat is in the context encoding workflow and evaluation framework -- a product discipline problem, not a raw model access problem.

---

## 9. Expansion Path

Near-term: deepen the embedded analytics offering for SaaS companies. This is a large, underpenetrated market where the value prop (avoid building and maintaining an analytics stack for your customers) is clear and the contract size is naturally larger.

Medium-term: the context layer (schema annotations, KPI definitions, system prompts, golden assets) becomes a proprietary semantic graph that competitors cannot replicate without rebuilding the workflow. Expanding MCP integration lets the Upsolve agent be invoked from any agentic environment, widening the distribution surface without additional sales motion.

Long-term: the platform expands from analytics queries to full data workflows -- automated report generation, anomaly alerting, financial close support -- using the same context foundation. International expansion is natural given Ka Ling's background opening Korea for Palantir.

---

## 10. What Is Missing from Public Data

- Actual ARR and growth rate post-YC; HubSpot investment suggests traction but scale is unknown.
- Customer count and churn data. Are customers clustering in Free/Pro or converting to Team/Enterprise?
- Net revenue retention -- the credit model makes NRR analysis non-trivial.
- How much enterprise value is product versus Forward Deployed Engineering service? High FDE dependency would compress margins.
- Competitive win/loss dynamics against ThoughtSpot AI and the BI incumbents.
- Whether the context encoding workflow is sufficiently low-effort for self-serve tiers, or whether customers stall at onboarding.
- LLM cost structure and gross margins at Pro pricing ($500/month, $0.05/credit).

---

## 11. Founder Interview Questions

1. When Palantir HyperAuto reached 50+ enterprise customers and 8-figure ARR, what was the core growth motion -- product-led, sales-led, or Palantir-specific distribution? What translates to Upsolve and what does not?

2. The hardest part of this problem is getting data teams to invest time in the context encoding workflow. What does the activation funnel look like from first data connection to a deployed, production-quality agent? Where do customers drop off?

3. How do you defend against Snowflake Cortex, BigQuery Analytics Hub, and Databricks AI/BI adding native semantic layer features? How sticky is the context encoding workflow once customers have invested in it?

4. The pricing model charges per credit. As LLM costs fall, do you pass savings to customers, expand credit allocations, or hold pricing? What do gross margins look like per query today versus 18 months ago?

5. The Team tier at $2K/month with embedded analytics and multi-tenancy is the natural SaaS company offering. What is your typical contract size, and are customers using it primarily for internal analytics or for their own end customers?

6. Forward Deployed Engineering is listed as an Enterprise feature. How much of initial deployment success depends on FDE involvement, and what is the path to making that model scalable?

7. What percentage of Enterprise deals require on-prem or VPC deployment versus cloud-hosted? How does that affect deployment cost and time-to-value?

8. The HubSpot strategic investment -- what is the commercial relationship? Is HubSpot a customer, a distribution partner, or both?

9. The evaluation framework is a stated differentiator. What percentage of customers actively use the eval loop versus treating the agent as a black box? How do you encourage continued context improvement?

10. Palantir is famous for high-touch delivery. How are you intentionally building a product-first culture that does not recreate the services-heavy model at smaller contract sizes?
