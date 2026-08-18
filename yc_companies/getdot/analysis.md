# Investment Memo: GetDot (Dot)

**Batch:** YC S21 | Stage: Growth | Location: Berlin, Germany | Team: 6
**Website:** https://getdot.ai | Category: B2B SaaS, Analytics, AI

---

## 1. Company Overview

GetDot (product name: Dot) is an AI-powered data analyst that allows any employee in an organization to ask business questions in natural language and receive SQL-backed, verified answers directly from their data warehouse. Dot integrates with Snowflake, BigQuery, Redshift, Postgres, Databricks SQL, AWS Athena, and Microsoft SQL, learning from existing DBT metrics, LookML definitions, SQL queries, and documentation. Users interact via Slack, Teams, or a native web app. SOC 2 Type II certified, GDPR compliant, zero-data-retention policy on LLM providers.

---

## 2. Problem and Market Opportunity

Data teams are perpetually bottlenecked by ad hoc questions from non-technical stakeholders. Individually simple questions collectively consume a disproportionate share of analyst time. The global BI and analytics market was approximately 30B USD in 2024 and is projected to exceed 60B USD by 2030. If Dot becomes the default analytics interface, it sits between the data warehouse and the workforce -- a structurally valuable position.

---

## 3. Product and Solution

- **Semantic understanding:** Ingests existing DBT metrics and LookML without net-new metadata work, reducing onboarding friction significantly.
- **Verified SQL output:** Every answer is backed by auditable SQL, addressing the trust gap that has plagued AI analytics tools.
- **Multi-channel delivery:** Slack and Teams integrations meet users where they work.
- **Enterprise security:** SOC 2 Type II, GDPR, SSO/SAML, role-based access control, zero data movement, full audit logging.
- **Connector coverage:** Snowflake, BigQuery, Redshift, Postgres, Athena, Databricks SQL, Microsoft SQL.

## 4. Business Model and Monetization

B2B SaaS model targeting mid-market and enterprise buyers. Pricing not disclosed. Likely structures: per-seat licensing, usage-based query volume, or a hybrid. Enterprise ACV in this category ranges from 50K to 500K+ USD. Revenue is recurring with strong retention: deep data stack integration creates switching costs, and internal network effects (more users generating feedback on answer quality) deepen retention over time.

---

## 5. Traction and Validation

Named customers include Duolingo (public company with sophisticated data infrastructure), BlaBlaCar, Babbel, Choco, Airbyte, and Emerge. Duolingo and Airbyte represent credible peer-level endorsements. SOC 2 Type II certification is a prerequisite for many enterprise procurement processes and signals institutional process maturity.

The company was founded in 2021 and remains active as of August 2026 -- five years in. With a team of 6 and no disclosed institutional funding round, growth appears organic and potentially constrained relative to the competitive set.

---

## 6. Team Assessment

**Theo Tortorici** (Founder) -- No public bio available.
**Rick Radewagen** (Founder) -- Self-described analyst and pixel-crafter. Suggests analytics domain expertise and product/design sensibilities.
**Sven Rudolph** (Founder) -- No public bio available.

Three-founder structure is a positive durability signal. Berlin provides access to strong European engineering talent. Limited founder bios make it difficult to assess technical depth or prior company-building experience. A team of 6 after five years suggests either deliberate capital efficiency or constrained growth.

---

## 7. Competitive Landscape

- **Incumbents adding AI:** Tableau Pulse, Looker with Gemini, ThoughtSpot Sage, Microsoft Fabric Copilot, Qlik Staige.
- **AI-native direct competitors:** Julius AI, DataGPT, Vanna.ai, Chat2DB, Outerbase, WrenAI, Hex AI, Sigma Computing.
- **Native warehouse tools:** Snowflake Cortex, BigQuery Gemini -- NL-to-SQL built directly into the warehouse layer.

GetDot differentiates on: (a) depth of DBT/LookML metadata integration, (b) enterprise security posture, and (c) multi-channel delivery. The existential risk is native warehouse NL-to-SQL eliminating the need for a third-party overlay among single-warehouse enterprises.

---

## 8. Risks and Mitigations

**Risk 1 -- Native warehouse competition.** Snowflake Cortex and BigQuery Gemini offer in-platform NL-to-SQL. Mitigation: Dot multi-warehouse support and semantic layer depth may outperform single-vendor native tools; most enterprises use more than one warehouse.

**Risk 2 -- Category commoditization.** Open-source models increasingly handle SQL generation. Mitigation: The moat is the semantic context layer (DBT/LookML understanding), not raw SQL generation.

**Risk 3 -- Team scale.** Six people after five years limits product velocity. Mitigation: Capital-efficient operation is possible, but GTM scaling requires capital.

**Risk 4 -- Geographic concentration.** Berlin-based team may face friction in US enterprise sales. Mitigation: Duolingo as a named US customer indicates this is manageable, but dedicated US GTM investment is required.

**Risk 5 -- Funding gap.** No disclosed institutional round. Mitigation: Customer revenue may sustain current team; competitive response requires capital deployment.

## 9. Investment Thesis

GetDot occupies a structurally attractive position between enterprise data warehouses and the non-technical workforce that needs answers from them. The product is enterprise-ready (SOC 2 Type II), has real customers including Duolingo, and the semantic layer approach -- ingesting existing DBT/LookML -- reduces onboarding friction that has killed prior NL-to-SQL attempts.

The bear case is compelling: the space is brutally competitive, the team is small relative to the opportunity, and native warehouse AI integrations from Snowflake and Google represent platform risk. At five years with a 6-person team, this is either a durable capital-efficient business or a company at a strategic crossroads. The investment case is strongest if ARR has scaled at high margins and the team is raising to accelerate US GTM. Without those data points, this is a cautious watch rather than a conviction investment.

---

## 10. Key Metrics to Watch

1. Annual Recurring Revenue (ARR) and YoY growth rate
2. Net Revenue Retention (NRR) -- target greater than 120% for enterprise SaaS
3. Average Contract Value (ACV) and enterprise vs. SMB mix
4. Time to first meaningful query (activation metric)
5. Data warehouse coverage as percentage of prospect stack
6. Customer logo retention rate
7. Percentage of queries answered with high confidence vs. escalated to human analyst
8. Sales cycle length and win rate vs. named competitors
9. Headcount growth trajectory relative to revenue
10. US revenue as percentage of total ARR

---

## 11. Verdict and Recommendation

**Rating: Cautious Interest -- Diligence Required**

GetDot has built a real product with real enterprise customers in a large market. The enterprise security posture and semantic layer depth are genuine differentiators. However, five years in with a 6-person team and no disclosed funding raises questions about growth trajectory. The competitive environment has intensified dramatically since S21. Before proceeding, we require ARR figures, YoY growth rate, churn data, and a clear plan to defend against native warehouse AI integration. If ARR is at 2M+ USD with strong NRR and a credible US GTM plan, this warrants a 1-3M USD investment conversation.

---

## Founder Questions

1. **What is your current ARR, and what has been your YoY growth rate for the past two years?** We want to understand whether the business is growing or plateauing relative to the competitive heat in the category.

2. **How do you differentiate from Snowflake Cortex and BigQuery Gemini native NL-to-SQL features, and what happens when a customer uses both platforms?** This is the single largest existential risk -- we want a crisp, specific answer on technical and commercial differentiation.

3. **Why is the team still at 6 people after 5 years -- is this capital-efficient profitability, or constrained hiring?** The answer shapes our view on capital deployment and ambition.

4. **What is your Net Revenue Retention, and what are the primary drivers of expansion revenue?** NRR above 120% signals a product that earns more from existing customers as they grow.

5. **What percentage of revenue comes from US-based customers, and what does your US go-to-market look like?** The US enterprise market is the primary prize; we need to understand your penetration and plan.

6. **How does Dot handle incorrect or hallucinated answers, and what is your rate of query fallback to the human data team?** Trust is the core issue in AI analytics -- your error-handling approach is a key differentiator.

7. **Have you received acquisition interest from Snowflake, Databricks, or major BI vendors? If so, why did you decline?** Helps calibrate strategic alternatives and founder ambition.

8. **What is your pricing model, and what is the range of your largest and smallest contracts?** We want to understand whether you are moving upmarket and whether ACV trends support the GTM investment needed.

9. **What does your current sales motion look like -- PLG, inbound, or outbound enterprise? What is your average sales cycle and CAC payback period?** This tells us whether the GTM is efficient and scalable.

10. **What is the founding team equity split, and have there been any co-founder departures or material equity changes since incorporation?** Founder alignment is a key input into durability at current team size.
