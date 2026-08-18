# Investment Memo: Thematic

**YC Batch:** S17 | **Stage:** Growth (9 years post-founding) | **Location:** Auckland, New Zealand | **Team:** 20
**Website:** getthematic.com
**Notable Customers:** DoorDash, Woolworths, BNY, Mitsubishi, Vodafone, LinkedIn
**Key Metrics:** 543% three-year ROI (Forrester), NPS gains of 5-35 points, $4.8M revenue from a 6-month pilot, time-to-insight reduced 80-95%

---

## 1. Industry Reality and Underlying Pain

Large enterprises generate staggering volumes of unstructured customer feedback -- NPS surveys, support tickets, call center transcripts, app reviews, CRM notes, social media -- across dozens of channels and business units. The operational reality is almost universally dysfunctional:

**The data exists but is not usable.** A Fortune 500 retailer may receive 500,000 survey responses per quarter. Human analysts cannot read them. The knee-jerk solution is to apply a static taxonomy -- predefined categories applied by keyword matching or rules -- that becomes outdated within months as customer issues evolve.

**AI black boxes created a new problem.** CX platforms (Qualtrics, Medallia, Chattermill) bolted on AI-powered text analytics, but those systems produce opaque outputs: a theme cluster that says "Product Quality" with no traceability to the actual customer comments that generated it. Teams cannot explain findings to executives or defend them in cross-functional debates.

**Fragmentation is structural.** Product uses Qualtrics for NPS. Support uses Zendesk. Operations analyzes call transcripts separately. Each team runs its own analysis, producing conflicting versions of the customer story. The same complaint shows up in three dashboards with three different labels. No one trusts any of it.

**The analyst bottleneck.** Before any insight reaches a decision-maker, an analyst must spend days cleaning data, running models, reconciling outputs across sources, and formatting reports. Thematic's own customer data shows this was typically 7 days per cycle. The analyst becomes the single point of failure and the constraint on how often the business can act on customer intelligence.

## 2. Why This Problem Deserves a Company Now

Three structural shifts make this the right moment:

**AI agents require a trustworthy data layer.** Enterprises are deploying AI agents to automate CX decisions -- routing tickets, triggering interventions, personalizing outreach. These agents need a grounded, consistent source of customer truth to act on. The fragmented, black-box analytics that exist today are unusable as agent inputs because they cannot be audited, reconciled, or trusted at scale.

**The governance demand has intensified.** Boards and regulators increasingly require AI decisions to be explainable and traceable. A system that produces a dashboard number with no link to source evidence fails this bar. Thematic's design philosophy -- every theme traces to the raw comments that created it -- is built for this environment.

**Forrester ROI validation.** A 543% three-year ROI from an independent analyst provides a credible anchor for enterprise procurement processes that require business case justification. This is a meaningful commercial moat.

## 3. What Customers Did Before

Enterprise CX and insights teams prior to Thematic relied on a combination of:

- **Manual analysis:** Teams of analysts reading and tagging verbatims, then aggregating into Excel-based reports. A cycle took 5-10 days and could not scale to tens of thousands of responses.
- **Static taxonomies in legacy platforms:** Qualtrics, Medallia, and similar tools offered predefined categories that required expensive professional services engagements to configure and reconfigure. These taxonomies drifted out of date constantly.
- **Internal data science teams:** Larger enterprises built NLP models in-house using tools like spaCy or BERT. These required ongoing maintenance, dedicated ML engineers, and failed to generalize across new issue types.
- **Survey-only NPS tracking:** Many teams measured NPS but had no systematic way to understand which specific product or service issues drove score changes. They knew the score was declining; they did not know why.
- **Expensive consulting engagements:** McKinsey, Bain, and boutique analytics firms were hired periodically to analyze large feedback datasets, producing one-time reports with no operational continuity.

## 4. Product Mechanics

Thematic operates as an enterprise intelligence layer across five stages:

**Connect:** Ingest from any feedback source -- Qualtrics, Zendesk, Intercom, Salesforce, data warehouses (Snowflake, BigQuery), app stores, social. PII redaction and language translation built in. SOC 2 Type II certified.

**Unify:** Create one consistent analytical layer across all sources. Role-based "Lenses" give each team -- product, operations, CX, leadership -- a tailored view of the same underlying data without running separate analyses or producing conflicting outputs.

**Theme:** The Thematic Theming Agent surfaces emergent themes from what customers actually said, not from predefined taxonomies. Themes are transparent: every theme links to the exact customer comments that generated it. The model is steerable -- teams can adjust it -- and self-updating as customer language evolves.

**Score:** The Thematic Scoring Agent generates predicted NPS, churn propensity, and effort scores from unstructured feedback without waiting for survey waves. This closes the feedback loop from weeks to near-real-time.

**Route:** Predictive Actions route insights to the right teams via Slack, Jira, Salesforce, or BI tools. AI agent workflows connect via open architecture (including MCP for direct querying). The system functions as an operational intelligence layer, not just a reporting tool.

## 5. Key Wedge and Differentiation

**Traceability as governance infrastructure.** The core technical differentiation is that every theme is traceable to source comments. This is not a UI nicety -- it is the architectural feature that enables enterprise teams to defend findings to executives, pass compliance audits, and trust AI-driven decisions. Competitors' black-box models cannot replicate this without a fundamental rearchitecture.

**The customer data network effect.** Nine years of operating at scale across DoorDash, Woolworths, BNY, Mitsubishi, LinkedIn, and Vodafone has produced a proprietary dataset of how customer language maps to business outcomes across industries. This trains better models and enables faster time-to-value for new customers.

**AI agent compatibility as a new moat.** The explicit positioning as "the grounded data foundation your AI agents need to scale safely" is a forward-looking wedge. As enterprises deploy CX automation and agentic workflows, Thematic becomes the data substrate those agents run on -- creating switching costs that extend beyond the analytics function itself.

**Forrester ROI validation.** Third-party ROI certification changes the procurement dynamic at large enterprises. Security and procurement teams have an anchor; the business case becomes defensible without custom analysis.

## 6. Customer Profile

**Ideal Customer Profile:**
- Enterprise or large mid-market companies (1,000+ employees) with meaningful customer feedback volume (10,000+ verbatims per month)
- Industries with high CX sensitivity: retail, financial services, telecommunications, e-commerce, SaaS
- Organizations with a dedicated VoC, CX, or customer insights function -- typically reporting to Chief Customer Officer, VP of CX, or Head of Insights
- Companies already paying for Qualtrics, Medallia, or similar platforms and experiencing the taxonomy/black-box problem

**Champions vs. Buyers:**
- Champion: Head of Customer Insights, CX Analytics Manager
- Economic Buyer: Chief Customer Officer, VP Customer Experience
- Blocker risk: IT security (mitigated by SOC 2 Type II), existing platform contracts (mitigated by "layers on top, not replaces" positioning)

## 7. Business Model and Pricing

Thematic uses a tiered enterprise subscription model:

- **Foundation:** Entry-tier plan for organizations getting started with structured feedback analysis
- **Enterprise:** Custom-priced, includes dedicated specialist support, advanced integrations, governance features, and SLA commitments

The pricing appears to be volume-based (feedback volume or data sources) with custom enterprise agreements. Key commercial characteristics:
- Implementation is measured in days, not months -- compressing time-to-value and reducing the professional services cost that competitors charge
- "A dedicated specialist from day one" creates a relationship-based lock-in beyond pure product stickiness
- Competitors (Qualtrics, Medallia) typically price per response or per user at $100K-$500K+ annually; Thematic likely competes in this range for enterprise accounts

The $4.8M revenue attributed by a customer from a 6-month pilot suggests the product creates measurable ROI that justifies significant contract values.

## 8. Competitive Landscape

| Competitor | Core Weakness vs. Thematic |
|---|---|
| Qualtrics XM Discover | Black-box AI, static taxonomies, expensive professional services, slow to update |
| Medallia | Enterprise-grade but siloed, heavy implementation burden, similar opacity issues |
| Chattermill | Strong NLP but weaker enterprise governance and traceability |
| Forsta (formerly Confirmit) | Traditional survey company adapting to text analytics, not native AI |
| Sprinklr | Broad social/CX platform with text analytics as a module, not specialized |
| DIY (internal NLP) | High maintenance cost, requires ML engineers, no cross-source unification |

Thematic's defensible position: traceability + cross-source unification + AI agent compatibility + 9 years of domain-specific training data. The combination is hard to replicate quickly.

## 9. Expansion Path

**Current:** Enterprise VoC and CX teams as primary buyer; replace static taxonomy tools and manual analytics workflows.

**Near-term (12-24 months):** Deepen the AI agent integration story -- become the MCP-queryable customer truth layer that CX automation platforms and AI agents plug into. This expands the buyer from CX insights teams to AI/automation platform teams.

**Medium-term:** Expand from reactive VoC (understanding what happened) to predictive CX intelligence (forecasting what will happen and routing preemptive action). The Scoring Agent's churn propensity feature is the first step in this direction.

**Long-term:** Become the enterprise standard for grounded AI inputs in customer experience -- the layer that all AI agents in CX touch when they need to understand the customer. This is analogous to what Bloomberg is to financial data: the authoritative, trusted, structured source that AI systems are trained on and query at runtime.

## 10. What Is Missing from Public Data

- **ARR and growth rate:** No public revenue figures; the company is 9 years old, raising the question of whether growth has plateaued or accelerated with the AI agent positioning
- **Net Revenue Retention:** Critical for an enterprise SaaS model; high NPS customers and stated results suggest NRR could be strong, but not disclosed
- **Churn rate:** Enterprise churn after 9 years would indicate whether the product delivers durable vs. one-cycle value
- **International expansion progress:** HQ in Auckland, NZ, but customers are global -- what is the distribution of ARR by region?
- **Competitive win rate vs. Qualtrics and Medallia:** What percentage of deals are greenfield vs. displacement, and what is the win rate in direct comparisons?
- **Fundraising history:** No Crunchbase data visible; has Thematic raised any institutional capital beyond YC, or is it bootstrapped?
- **Pricing specifics:** What is average contract value, and how has it trended?

## 11. Founder Interview Questions

1. You have been operating since 2017 -- what does the growth curve look like today versus three years ago, and has the AI agent positioning created a visible step-change in inbound demand?
2. The "grounded data foundation for AI agents" positioning is compelling -- how many of your current customers are actively using Thematic as an input to agentic CX workflows, not just for human-facing reporting?
3. You compete against Qualtrics and Medallia in accounts that already have those platforms under contract -- what is your displacement rate and what argument wins?
4. What is your net revenue retention, and which customer actions or product expansions drive expansion revenue?
5. Forrester measured 543% ROI -- was this based on a single customer or a sample, and can you replicate that methodology across your customer base for enterprise sales purposes?
6. You are headquartered in Auckland, NZ, while your best-known customers are US-headquartered -- how does geography affect your ability to win and retain enterprise accounts, and is there a plan to relocate or expand the sales presence?
7. The dedicated specialist model is a differentiated retention mechanism but adds headcount costs -- what is your revenue-per-employee metric and what does the specialist-to-customer ratio look like?
8. What is the natural competitive response from Qualtrics or Medallia if Thematic continues to win displacement deals -- can they replicate your traceability architecture?
9. What percentage of your ARR is now in accounts that are actively building or deploying AI agents in their CX function?
10. Given 9 years of operation without visible institutional funding, have you raised external capital, and if so on what terms -- or are you seeking your first institutional round now?
