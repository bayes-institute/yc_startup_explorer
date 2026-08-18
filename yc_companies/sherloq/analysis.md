# Investment Memo: Sherloq

**Batch:** YC W23
**Date of Analysis:** August 2026
**Stage:** Seed
**Sector:** Data Infrastructure / Analytics AI / B2B SaaS
**Location:** Tel Aviv-Yafo, Israel
**Team Size:** 6
**Status:** Active

---

## 1. Executive Summary

Sherloq is building the collaborative SQL repository and AI data agent layer for data teams -- a single source of truth for SQL queries that lives directly inside analysts' existing query editors. The company attacks a structural inefficiency in how data-driven organizations manage their most valuable analytical asset: the SQL code that powers business decisions. With W23 YC batch, Nicolas Dessaigne (co-founder of Algolia) as group partner, and a 6-person team in Tel Aviv, Sherloq targets the millions of data analysts who currently manage SQL in a fragmented, undiscoverable tangle of Slack messages, notepads, and internal wikis. The plugin-first distribution strategy, compounding repository moat, and AI grounded in team context make this a credible category-defining bet in a proven large market.

---

## 2. Problem

SQL is the universal language of data analysis, used by an estimated 5-10 million professionals globally. Despite being the most critical analytical tool in most organizations, it is managed with essentially zero infrastructure discipline:

- Analysts store queries in personal notepads, Slack channels, Google Docs, or local files -- invisible to teammates
- The same business question is independently re-answered by different analysts, yielding inconsistent results and wasted effort
- When an analyst leaves the company, their SQL institutional knowledge leaves with them
- Onboarding new data team members requires months of hunting through historical queries with no catalog to reference
- Collaborative refinement of SQL is nearly impossible without a shared, version-controlled repository
- Existing solutions (dbt for transformation, BI tools for dashboards) do not solve ad-hoc exploratory SQL management

The result: organizations confidently quote contradictory metrics in the same executive meeting, eroding trust in data and slowing decisions at scale.

---

## 3. Solution

Sherloq provides a collaborative SQL repository delivered as a plugin on top of existing query editors including DBeaver, DataGrip, VS Code, and Jupyter. Core capabilities:

- **Centralized SQL library:** All queries saved, tagged, and searchable by any team member without leaving the editor
- **Version history and ownership:** Track changes, attribute authorship, surface the most reliable version of any query
- **AI-powered SQL assistance:** Natural language queries return contextually aware SQL suggestions built on the team's existing query history and business logic, not generic AI output
- **Collaborative workflows:** Comment on queries, flag for review, share with context, build on teammates' work
- **Analytics on analytics:** Usage data showing which queries run most, which datasets matter, where duplication is occurring

The plugin architecture is the core strategic wedge: Sherloq meets analysts in their existing workflow, dramatically lowering adoption friction and creating a daily-use habit loop.

---

## 4. Market Opportunity

The data analyst population stands at roughly 4 million in the US and 8-12 million globally, growing 25%+ annually. The data tools market exceeds $50B; the SQL-specific workflow and collaboration layer represents a $2-5B near-term opportunity. Adjacent expansion into data lineage, query cost optimization, and AI-assisted data discovery extends the ceiling further.

Comparable benchmark: dbt Labs raised $222M at a $4.2B valuation solving the SQL transformation problem for data engineers. Sherloq targets the adjacent and larger population of data analysts doing ad-hoc analysis, where no comparable standard has emerged.

Enterprise data teams at Fortune 500 companies experience the most acute version of this problem and carry dedicated budget. Seat-based licensing at 100+ analyst organizations creates a strong revenue-per-account profile.

---

## 5. Business Model

Sherloq operates as a B2B SaaS business with seat-based pricing across three tiers:

- **Free tier:** Individual analysts begin for free, driving bottom-up PLG adoption within organizations
- **Team tier:** Paid seats for shared repositories, collaborative features, and usage analytics, targeting team leads and data managers
- **Enterprise tier:** SSO, admin controls, audit logs, advanced AI features, and dedicated support

Revenue compounds as the SQL repository becomes embedded in daily workflows. Churn is structurally low once the library has meaningful query history, because that history is a proprietary organizational asset that cannot easily be migrated. Expansion revenue is natural as data teams grow and new analysts are onboarded.

---

## 6. Competitive Landscape

| Competitor | Approach | Gap vs. Sherloq |
|---|---|---|
| dbt | SQL transformation for data engineers | Different persona; transformation not ad-hoc analysis |
| Notion / Confluence | General-purpose wikis | Not SQL-aware, not in editor, no AI assistance |
| Mode Analytics | BI and SQL notebooks | Full platform requiring context switch |
| GitHub Copilot / Cursor | AI code completion | Generic AI, no team SQL context or repository |
| Atlan / Alation | Data catalogs | Asset-level metadata, not query collaboration; expensive |

Sherloq's defensibility comes from three sources: plugin architecture creating zero-friction adoption, the team SQL library compounding as a proprietary knowledge base over time, and AI suggestions grounded in the organization's own query history producing meaningfully better outputs than generic AI tools.

---

## 7. Team

**Noy Twerski (Co-founder)**
Data and product background based in Tel Aviv. The founding insight comes from lived practitioner experience as a data user, not market analysis.

**Nadav Gutman (Co-founder)**
Computer science background with focus on data infrastructure. The team describes themselves explicitly as data users who built the tool they needed, a strong founder-market fit signal.

**Team Assessment:** 6-person headcount represents meaningful growth from founding. Nicolas Dessaigne as YC group partner is a strategic asset: he co-founded Algolia, which built a developer-focused infrastructure product with a PLG motion scaling to $150M+ ARR -- a near-perfect playbook analog for Sherloq. His operating experience navigating the developer tool adoption curve is directly applicable to Sherloq's go-to-market.

---

## 8. Traction and Milestones

- YC W23 graduate with two public launches showing product evolution from SQL collaboration to AI-first positioning
- Team of 6 represents successful early hiring in a competitive Tel Aviv engineering market
- Active product at sherloqdata.io with free tier driving PLG adoption
- Positioning matured from general SQL management to AI Data Agent, reflecting customer feedback and market opportunity

Key metrics to validate in diligence:
- Active organizations and paid seat count
- Daily and weekly active users per organization (habit formation signal)
- Query repository size per org (the actual moat metric)
- Free-to-paid conversion rate and time-to-convert

---

## 9. Risks

**1. Platform Risk from Query Editors**
If JetBrains (DataGrip), Microsoft (VS Code), or DBeaver builds native SQL collaboration, Sherloq's distribution moat erodes. Microsoft's Copilot integration into VS Code is an active threat vector.

**2. AI Commoditization**
The AI for SQL space is increasingly crowded. Sherloq must maintain differentiation through team context and repository depth rather than raw AI capability, which incumbents can match on compute resources alone.

**3. Enterprise Data Security**
Organizations are sensitive about SQL queries encoding proprietary business logic being processed by external SaaS systems. Enterprise procurement requires robust security posture, data residency options, and SOC 2 compliance.

**4. Freemium Conversion Discipline**
Balancing a free tier that drives adoption without undermining paid conversion is notoriously difficult in B2B developer tools. Getting this wrong stalls revenue even with strong usage growth.

**5. Geographic Go-to-Market Gap**
A Tel Aviv-based team pursuing US enterprise customers requires either a US sales presence or a highly efficient PLG funnel. Without US presence, the largest revenue market is difficult to close at enterprise scale.

**6. Budget Competition in Data Stack**
Data teams simultaneously evaluate dbt Cloud, Snowflake Cortex, Databricks AI/BI, and many other tools. Sherloq competes for mindshare and budget in an already crowded tooling cycle.

---

## 10. Investment Thesis

Sherloq makes a specific, defensible bet: SQL query management will follow the same infrastructure arc as source code management, evolving from personal chaos to shared, version-controlled, AI-augmented infrastructure that becomes a team's single source of truth. GitHub proved this pattern for code. The SQL equivalent for the analyst persona remains genuinely unsolved.

The AI layer is the correct timing element. Prior attempts at SQL collaboration lacked the AI capability to make query discovery and suggestion genuinely useful at scale. With LLMs that understand SQL semantics, an agent trained on a team's entire query history can answer contextual questions in seconds, creating a new category of analytical leverage that generic AI tools cannot replicate without the proprietary repository foundation.

The plugin-first distribution strategy is the right go-to-market motion, and the Algolia co-founder partnership provides a mentor who executed precisely this developer PLG playbook at scale. The dbt TAM comparison gives investors a credible $1B+ exit benchmark within the same data infrastructure category.

The bear case is platform absorption by an incumbent. The bull case is Sherloq becomes the GitHub of SQL -- a category-defining infrastructure company worth $1B+.

---

## 11. Recommendation

**Invest at Seed -- Subject to Traction Validation**

Sherloq is a compelling thesis with the right team, timing, and distribution strategy. Before committing, validate: (1) daily active usage demonstrating genuine habit formation across multiple organizations, (2) at least 3-5 orgs with 10+ active users each proving team-level adoption, and (3) a visible path to first enterprise paid contracts.

Suggested check size: $500K-$750K as part of a $2-4M seed round.

---

## 10 Founder Questions

1. What does daily active usage look like per analyst -- how many queries are being saved per user per week, and what does the 30/60/90-day retention curve show across your existing organizations?

2. Which query editors have the highest adoption of your plugin today, and how do you prioritize new editor integrations given that your entire distribution depends on being inside the analyst's existing workflow?

3. How does your AI SQL suggestion feature use team query history technically -- are you using fine-tuning, RAG over the repository, or prompt engineering -- and how does suggestion relevance compare to generic GitHub Copilot?

4. What is your current free-to-paid conversion rate, and what is the most common reason team leads who have individual analysts using Sherloq decline to upgrade to a team plan?

5. How do you handle enterprise security concerns when procurement teams raise questions about SQL queries encoding proprietary business logic being processed by your platform, and do you offer on-premise or VPC deployment options?

6. Walk through your biggest or most complex customer relationship to date -- who was the champion, what was the internal sales motion, and what ultimately closed the deal?

7. Is Sherloq complementary to dbt or competitive in the data team tooling budget, and have you seen organizations successfully adopt both simultaneously?

8. If JetBrains announced tomorrow that DataGrip would natively support collaborative SQL query libraries, how would you respond and what parts of your value proposition remain clearly differentiated?

9. Your two YC launches show clear evolution from general SQL collaboration to AI-first positioning -- what specific user feedback or usage data drove that repositioning?

10. With 6 people and a PLG motion, what are your current burn and runway, and what specific metrics -- ARR, org count, or usage thresholds -- define the Series A readiness milestone you are building toward?
