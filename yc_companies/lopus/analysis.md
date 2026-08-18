# Investment Memo: Lopus

**Batch:** W25 | **Stage:** Pre-seed | **Team:** 2 | **Location:** San Francisco, CA
**Tagline:** Headless Data Team
**Website:** https://lopus.ai | **YC:** https://www.ycombinator.com/companies/lopus

---

## 1. Industry Reality and Underlying Pain

At growth-stage B2B SaaS companies, the data team is the most chronically overloaded function relative to organizational demand. Business questions -- which cohort is churning, what is the LTV by acquisition channel, which enterprise segments have the best expansion revenue -- should be answerable in minutes. In practice, they take days or weeks because every question requires a data analyst to write SQL, validate the query against the correct metric definition, and build or update a dashboard. The backlog is permanent.

The root cause is not a shortage of data. Most SaaS companies are drowning in data from their CRM, product analytics, revenue systems, and data warehouses. The problem is translation: business logic -- the precise definition of "active customer," the correct exclusions for the churn rate calculation, the edge cases in the expansion MRR formula -- lives in the heads of 1-2 data analysts and is not encoded anywhere a machine (or a new hire) can reliably access. When an LLM is pointed directly at raw data to answer business questions, it confidently generates plausible-looking but wrong numbers. Hallucinated metrics are worse than no metrics.

Lopus diagnosis -- "pointing an AI at all your data is a recipe for disaster" -- is correct and underappreciated. The text-to-SQL wave of 2023-2024 mostly produced products that were impressive in demos and unreliable in production precisely because they skipped the semantic layer.

---

## 2. Why This Problem Deserves a Company Now

**The semantic layer architecture is the right answer and is now buildable.** Semantic layers (metric definitions, business logic encoding, a trusted single source of truth for metric calculation) have been theoretically correct for years but historically required enormous manual engineering effort to build and maintain. The combination of LLMs (for encoding and inferring business logic from schemas, documentation, and conversations) and self-healing mechanisms (for detecting and correcting schema drift) has made the semantic layer economically viable to build and maintain for the first time.

**The business intelligence tooling market is failing at NL query.** Tableau, Looker, and Power BI have all added AI query features. All suffer from the same root problem: they sit on top of raw data without a business-logic encoding layer, so the AI generates unreliable results. Lopus architecture -- semantic layer first, AI query interface second -- is the correct sequencing.

**The "headless data team" framing opens the enterprise buyer conversation.** Replacing the data team is not a compelling pitch. Augmenting the data team by giving business users self-service access -- without requiring SQL, without filing a ticket, without waiting for a dashboard -- is a productivity pitch with no political resistance.

---

## 3. What Customers Did Before

Growth-stage SaaS companies manage the analytics bottleneck through four inadequate approaches:

**Jira tickets to the data team.** The standard workflow: business stakeholder files a request, data analyst picks it up in 2-5 days, runs the analysis, returns a Slack message with a number and a screenshot. No self-service, no repeatability, high analyst toil.

**Static dashboard proliferation.** Looker, Metabase, or Tableau dashboards built by the data team. Each dashboard answers the question asked 6 months ago. Business questions evolve; dashboards do not. Organizations accumulate hundreds of stale dashboards that nobody trusts.

**Spreadsheet exports.** Business leaders export data to Excel or Google Sheets and run pivot tables manually. Works for one-time analyses but does not scale, introduces version control problems, and has no access to real-time data.

**Hiring more analysts.** The instinctive response to the analytics backlog is to headcount-solve it. This is expensive ($120-180K fully loaded per analyst), slow (3 months to hire, 3 months to onboard), and does not scale -- more analysts create more internal API surface, not less backlog.

---

## 4. Product Mechanics

Lopus builds and maintains a semantic layer -- a structured representation of business metrics, their definitions, calculation logic, exclusions, and edge cases -- by connecting to the company existing data infrastructure (CRM, revenue systems, product databases, data warehouse). The semantic layer is the company single source of truth for metric definitions, encoded once and referenced by every query.

The self-healing property implies automated schema drift detection: when an upstream data source changes (a column is renamed, a new product line is added, a CRM field changes meaning), the semantic layer detects the inconsistency and either auto-corrects or flags it for review. This addresses the primary reason semantic layers fail in practice -- manual maintenance cost makes them economically unviable.

Business users interact via natural language: they ask questions in plain English, and Lopus translates to the correct metric calculation using the semantic layer as guardrails, not raw SQL generation. The answer is grounded in the encoded business logic rather than in the LLM interpretation of raw schema -- this is the key architectural bet that prevents hallucinated metrics.

Pricing starts at $1,999/month with a custom enterprise tier, indicating a structured B2B sales motion rather than self-serve PLG.

---

## 5. Key Wedge and Differentiation

**"Trust your AI like a calculator" is a precise and powerful positioning.** The market is full of AI analytics products that generate impressive-looking but unreliable outputs. Lopus trust narrative directly addresses the primary adoption blocker for AI in business analytics: executives do not act on numbers they do not trust.

**The semantic layer is the correct architectural moat.** Once a company business logic is encoded in Lopus semantic layer -- all the metric definitions, edge cases, exclusions, and historical decisions about how to calculate things -- switching costs are significant. The semantic layer becomes a proprietary asset of the customer business logic, and any replacement tool starts from zero.

**Self-healing is a genuine technical differentiator.** Static semantic layers require data team maintenance to stay current. If Lopus can deliver automated maintenance with low false positive rates, it eliminates the primary operational cost that makes semantic layers economically unattractive for small data teams.

**The $1,999/month starting price is a deliberate B2B signal.** It positions Lopus as a serious business tool, not a consumer analytics toy. At this price point, the ROI calculation is simple: replace the equivalent of 2 weeks of a data analyst time per month and the product pays for itself.

---

## 6. Customer Profile

**Primary ICP:** High-growth B2B SaaS companies at Series A-C stage with 20-200 employees. Sufficient data complexity to have meaningful analytics needs, insufficient data team scale to serve all business stakeholders. Revenue: $2M-$50M ARR.

**Economic buyer:** VP Revenue Operations, Head of Growth, COO, or CFO -- the business leader frustrated by analytics latency and the inability to answer board-level questions in real time. Alternatively, CTO or Head of Data who wants to give business teams self-service access without drowning the data team.

**Champion:** The business analyst or RevOps lead who has to manually run the same analyses repeatedly and sees Lopus as personal time savings. Or the data team lead who sees Lopus as a way to eliminate recurring requests and focus on higher-value analytical work.

**Anti-ICP:** Companies with large, mature data teams that have already invested in Looker or dbt semantic layers. The ROI case is weaker when there is already a functioning analytics infrastructure.

---

## 7. Business Model and Pricing

The pricing page shows two tiers:

- **$1,999/month:** Starting price. Specific inclusions not publicly described.
- **Custom:** Enterprise tier, presumably for larger organizations or additional data sources/users.

At $1,999/month (~$24K ACV starting), this is a meaningful enterprise purchase requiring VP-level approval. The custom tier likely ranges from $5K-$20K/month for larger organizations ($60K-$240K ACV). Total ARR potential per customer is meaningful, which supports a direct sales motion.

The unit economics are attractive for a semantic layer SaaS: once built, the semantic layer is incrementally cheap to maintain, the incremental cost of additional business user queries is minimal, and the switching cost is high. Net revenue retention should be strong if the product delivers consistent, trustworthy query results.

---

## 8. Competitive Landscape

| Competitor | Approach | Key Limitation |
|---|---|---|
| ThoughtSpot | AI-powered search analytics | Expensive, enterprise-only, no semantic layer encoding of business logic |
| Looker / Tableau + AI features | Dashboard-centric with AI overlay | Reactive, requires dashboard pre-build, unreliable on raw schema |
| Metabase | SMB self-serve BI | No AI, no semantic layer, no business logic encoding |
| Cube.dev | Semantic layer infrastructure | Developer-facing, requires engineering resources, no AI query UX |
| dbt semantic layer | Developer-facing metric definitions | Data team tool, not business-user-facing, no conversational query |
| Text2SQL point solutions | LLM-to-SQL translation | Skips semantic layer, produces hallucinated metrics, demos better than it works |
| Sigma Computing | Spreadsheet-style BI | No AI, no semantic layer, no NL query |

Lopus combination of semantic layer + self-healing maintenance + AI query interface is differentiated from all current alternatives. The closest architectural peer is Cube.dev, but Cube targets data engineers building the infrastructure layer, not business users querying the results.

---

## 9. Expansion Path

**Data source breadth:** Connecting to more upstream systems (Salesforce, HubSpot, Stripe, Snowflake, BigQuery, Redshift, product event databases) is the primary near-term expansion driver. Each new connector makes Lopus more comprehensive and harder to replace.

**Metric library by business model:** Pre-built semantic layer templates for common SaaS business models (usage-based billing, PLG, marketplace, enterprise-contracted ARR) would accelerate time-to-value and open a product-led motion alongside the sales motion.

**Proactive alerting:** Shift from reactive query (user asks a question) to proactive monitoring (Lopus alerts when a metric crosses a threshold, a cohort pattern changes, or an anomaly appears). This turns Lopus from a query tool into a business intelligence nervous system.

**Board and investor reporting:** CFO-grade output (board deck data, investor reporting, financial model linkage) is a natural premium feature tier given the business data access and trust the product requires.

**Vertical specialization:** Different verticals (e-commerce, fintech, healthcare SaaS) have distinct metric vocabularies and regulatory data handling requirements. Vertical-specific semantic layer templates could accelerate enterprise sales in those markets.

---

## 10. What Is Missing from Public Data

- **Data source integrations:** No public list of which data sources Lopus currently connects to. Whether it supports the CRM/revenue stack a target customer uses is the first sales qualification question.
- **Semantic layer construction process:** How is the initial semantic layer built? Is it automated (LLM reads schema and documentation), collaborative (founders work with customer data team), or customer self-service? Onboarding time-to-value is unknown and critical to the sales motion.
- **Self-healing mechanism detail:** Self-healing is a strong claim. What exactly triggers a healing action, how often does it require human review, and what is the false positive rate on change detection?
- **Customer validation:** No published customer logos, case studies, or usage data. The W25 vintage means there should be some early customers -- the absence of any reference is notable.
- **Revenue metrics:** No ARR, customer count, or growth trajectory information.
- **FAQ and blog substance:** The FAQ page and most blog pages are rendered as stubs with no substantive content -- the public product information surface is thin beyond the homepage framing.

---

## 11. Founder Interview Questions

1. Walk me through how the semantic layer is built for a new customer -- from signed contract to first business user getting a trustworthy answer to an ad-hoc question, what does that onboarding process look like and how long does it take?

2. What does self-healing mean specifically at the technical level -- are you running automated schema diffing against upstream sources on a schedule, and when the semantic layer detects drift, does it auto-correct, suggest a fix, or require human review?

3. Walk me through a case where Lopus gave a business user a wrong number -- what caused it, how was it caught, and what architectural change prevented it from recurring?

4. What are the top 3 data source integrations your current customers are using, and which integration caused the most unexpected complexity?

5. Who is the economic buyer in your deals today -- is it the data team leader, the RevOps lead, the CFO, or the CEO -- and who initiates the conversation?

6. At $1,999/month, what does your sales motion look like -- inbound demo requests, outbound prospecting, or PLG trial conversion -- and what is your average deal length?

7. How do you handle the situation where a customer churn rate is defined differently by the CFO, the VP Customer Success, and the data team -- whose definition wins, and how does Lopus encode and version-control that disagreement?

8. Aamish background includes LLM-centered ML research and DARPA DIGIHEALS project -- what proprietary model work is happening at Lopus, or are you building the semantic layer and query interface on top of commodity LLMs with careful prompt engineering?

9. How do you think about the competitive risk from dbt Labs building a business-user-facing AI query interface on top of the dbt semantic layer -- are you a substitute or complementary to dbt, and what happens if they decide to compete directly?

10. What does the path from 5 customers to 50 customers look like -- is there a repeatable ICP and sales motion you have validated, or are you still experimenting with which company profile and buyer gets the most value?