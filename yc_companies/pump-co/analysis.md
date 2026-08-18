# Pump.co -- Investment Memo

**Batch:** S22 | **Stage:** Growth (Series A/B equivalent) | **Team:** 75 | **Location:** San Francisco, CA
**Tagline:** The Costco for cloud -- save up to 60% on AWS, for free.
**Website:** pump.co

---

## 1. Industry Reality and Underlying Pain

Cloud infrastructure costs are the single largest and fastest-growing line item on most tech company P&Ls. AWS, GCP, and Azure collectively generate over $200 billion in annual revenue, and their pricing models are deliberately opaque: tiered commitments, reserved instances, savings plans, spot pricing, egress fees, and hundreds of SKUs interact in ways that confuse even experienced infrastructure engineers. A mid-size startup spending $500K/year on AWS is almost certainly leaving 20-60% of that on the table through suboptimal commitment strategies, idle resources, untagged spend, and missed discount programs.

The mechanism Amazon and others use to offer discounts -- committed spend via reserved instances and savings plans -- requires predicting usage 1-3 years in advance and paying upfront or accepting risk. This is economically rational for large enterprises with stable, predictable workloads and dedicated FinOps teams, but it is a trap for startups: either you over-commit and waste money on unused capacity, or you under-commit and pay on-demand rates that are 40-70% more expensive than committed pricing.

Beyond cost, cloud visibility is broken. Engineering teams do not know what is running or what it costs until the bill arrives. Security misconfigurations (public S3 buckets, over-permissioned IAM roles) sit undetected for months. Incidents are diagnosed slowly because context lives across CloudWatch, multiple accounts, and team memory rather than in one accessible surface.

---

## 2. Why This Problem Deserves a Company Now

The cloud cost problem has existed since AWS launched reserved instances in 2009, but several factors make this the right moment for Pump to scale. First, startup cloud spend has compounded enormously -- the median YC-backed company spends dramatically more on cloud due to AI inference workloads, data-intensive products, and infrastructure-first architectures. Second, AI-native cost optimization -- using ML to predict usage patterns, automatically right-size commitments, and flag anomalies -- has become technically reliable at the precision needed to act autonomously. Third, the FinOps market has fragmented: Cloudability, CloudHealth (VMware), and Apptio are enterprise-focused, expensive, and require implementation effort. A product-led, free-to-start platform delivering immediate value without an engineering project is a clear gap.

The group buying mechanism -- Pump aggregates committed spend across its entire customer base to qualify for enterprise-tier discount rates -- is a genuinely novel structural advantage. AWS discount tiers reward volume; Pump effectively pools hundreds of startups into a single negotiating entity, making enterprise-level pricing accessible to companies that individually would never qualify. This is the Costco insight applied to cloud: the network of buyers is the product.

---

## 3. What Customers Did Before

Before Pump, companies addressed cloud costs through: (1) manually configuring AWS reserved instances or savings plans on a best-guess basis, typically under-optimizing because engineers lacked time to model scenarios; (2) hiring a FinOps consultant or dedicated cloud cost engineer ($150K-$200K hire) -- economically unjustifiable for companies spending less than $1M/year on cloud; (3) deploying legacy FinOps tools like Cloudability or Spot.io requiring IT/procurement involvement, multi-week implementation, and annual contracts exceeding six figures; (4) applying for AWS credits (which expire and do not compound) or negotiating enterprise agreements (only accessible to companies spending $1M+/year); or (5) simply accepting the waste and treating cloud overspend as the cost of doing business.

The result: the FinOps benefit was structurally reserved for large enterprises. Companies spending $50K-$500K/year on AWS had no good option -- the savings were real but the path to capturing them was inaccessible.

---

## 4. Product Mechanics

Pump now covers four interconnected pillars, having expanded significantly beyond its original cost-savings wedge:

**Automated Savings (the core):** Pump analyzes a customer AWS usage patterns and automatically purchases the optimal mix of savings plans and reserved instances on behalf of the customer -- using Pump aggregated buying power to access enterprise discount tiers. Customers see a 60% reduction without touching AWS settings. Pump handles the commitment risk by pooling it across many customers with different usage profiles, reducing variance.

**Spend Observability (Pump View):** A real-time cloud cost visibility dashboard across AWS, GCP, and Azure. Shows spend by service, team, environment, and tag. The UserGems case study shows $166K+ in savings identified and 58 hours of engineering time saved. HEO Space achieved 81% savings ($40K) and eliminated the need for a dedicated cloud finance review process across three AWS environments.

**Security (Cloud Security Posture):** Identifies misconfigurations, over-permissioned resources, public exposure risks, and compliance violations. Built-in security scanning reduces the need for a separate CSPM tool (Wiz, Orca, Lacework).

**Incident Response:** Real-time alerting and context aggregation for cloud incidents, reducing mean time to detect and resolve.

**Pricing:** Pump is free. The economics work because Pump receives a margin on the AWS committed spend it purchases or a revenue share from AWS as a large committed buyer, and/or charges for premium features in higher tiers. With 75 employees and 24 open positions, revenue clearly exists.

---

## 5. Key Wedge and Differentiation

The core differentiator is structural, not merely technical: group buying creates a moat that compounds with scale. Every new customer Pump adds increases the total committed spend Pump can negotiate with cloud providers, which makes the discount available to the entire pool larger. More customers leads to more leverage, which leads to better pricing, which leads to stronger value proposition, which leads to more customers. This is a true supply-side network effect, not just a data network effect.

The free model eliminates the single biggest barrier to FinOps adoption: the conversation about whether the tool cost justifies its savings. For a company spending $100K/year on AWS, a 20% savings is $20K -- free is an obvious yes if the product delivers.

Pump expansion into visibility, security, and incident response transforms the initial cost-savings wedge into a full cloud operations platform. This shifts the buyer from a CFO-driven cost conversation to an engineering/platform conversation -- stickier, higher-ACV, and aligned with where cloud spend grows.

---

## 6. Customer Profile

**Primary ICP (initial wedge):** Early-stage startups and growth-stage tech companies spending $10K-$500K/year on AWS. These companies have: no dedicated FinOps function, real but manageable cloud waste, a CTO or VP Engineering who feels vaguely guilty about AWS spend but lacks time to fix it. The free entry point makes this a no-brainer, no-process purchase.

**Expanding ICP:** Mid-market tech companies ($500K-$5M/year AWS spend) where the savings quantum justifies a more deliberate procurement process. UserGems and HEO Space are representative: real tech companies with real AWS spend, not infrastructure specialists, finding significant value in automated optimization and visibility without an engineering project.

**Geographic expansion:** Pump India (live) signals an international expansion thesis. AWS is global; the group buying mechanism and cost savings value proposition translate across geographies.

---

## 7. Business Model and Pricing

Pump stated pricing is free. The plausible revenue models:

- **AWS rebates/revenue share:** AWS offers significant rebates to resellers and large committed buyers. Pump aggregated savings plan purchases likely generate a margin (estimated 10-20% of committed spend) that AWS shares with Pump.
- **Premium tiers:** Freemium model where base savings and visibility are free; advanced features (multi-cloud, SOC 2 compliance reporting, API access, enterprise SSO) are paid. With 75 employees and 24 open positions, this is not a charity.
- **Managed savings plans:** Pump may retain the economic difference between what customers would have paid on-demand and the committed rate, passing a portion of savings to customers while keeping a spread.

The model is unusual but has precedent: AWS Marketplace resellers operate on similar economics. The key risk is margin compression if AWS changes partner economics or if customers with large enough spend negotiate directly with AWS.

---

## 8. Competitive Landscape

- **CloudHealth (VMware/Broadcom):** Enterprise-focused, expensive, complex to implement. Not a realistic competitor for startups.
- **Cloudability (Apptio/IBM):** Similar to CloudHealth. Targets Fortune 500.
- **Spot.io (NetApp):** Compute cost optimization through spot instances. More infrastructure-level, complementary more than competing.
- **Harness Cloud Cost Management:** DevOps platform adding FinOps; competes at mid-market. Engineering-intensive setup.
- **ProsperOps:** Automated savings plans for AWS; direct overlap. Charges a percentage of savings (typically 10-20%). Pump free model is direct counter-positioning.
- **Finout / Vantage / Kubecost:** Newer, developer-friendly FinOps visibility tools. Competing on the observability pillar, less on group buying.
- **AWS Cost Explorer (native):** Free but limited, no automation, no group buying leverage.

Pump strongest moat is the group buying mechanism -- no competitor has replicated this because it requires large upfront committed spend risk and a critical mass of customers before it works.

---

## 9. Expansion Path

Logical expansion sequence: (1) deepen AWS coverage and expand to GCP and Azure with equivalent savings mechanisms; (2) move upmarket to mid-market and enterprise (higher ACV, longer sales cycles); (3) build out premium SaaS tiers for security, compliance, and advanced analytics; (4) expand internationally -- Pump India is live, other markets with high AWS startup density (UK, Israel, Canada, Australia) are natural next steps; (5) potential to become a cloud marketplace or procurement layer -- not just optimizing what companies spend, but also helping them buy cloud tools at group rates (software, SaaS on AWS Marketplace).

The 75-person team and 24 open positions signal aggressive growth. The company appears to be in a scaling phase rather than early PMF search, which aligns with the S22 vintage.

---

## 10. What Is Missing from Public Data

- ARR and revenue figures are not disclosed
- Customer count and NRR/churn data are absent
- The exact revenue mechanism (how Pump makes money on free customers) is opaque from public materials
- Competitive win/loss data against ProsperOps (most direct competitor) is unknown
- GCP and Azure savings mechanisms -- whether group buying logic applies the same way -- is unclear
- Unit economics of the group buying model (margin per dollar of AWS committed spend) are unknown
- Fundraising history and total capital raised are not visible in public data

---

## 11. Founder Interview Questions

1. The group buying mechanism is your core structural moat -- can you walk me through exactly how the AWS economics work: what is Pump margin on committed spend, how does that scale with customer volume, and what happens to your model if AWS changes partner economics?

2. You describe Pump as free, but you have 75 employees and 24 open positions -- can you share your ARR range and what percentage of customers are on paid tiers versus free, and what are the primary paid features driving conversion?

3. ProsperOps charges a percentage of savings generated -- a pure success-based model that aligns incentives with customers. Why will a CTO or CFO choose free-with-potential-upsell over a clear success-fee model, and what is your head-to-head win rate against them?

4. What is your NRR, and what are the top three reasons customers churn or reduce usage -- is it primarily competitive displacement, cloud spend reduction, or acquisition?

5. You launched Pump India -- what have you learned about whether the group buying mechanism translates in markets where AWS discount structures differ from the US, and where else internationally are you prioritizing?

6. As you expand into security (CSPM) and incident response, you are competing with Wiz, Orca, and PagerDuty in categories where they have massive head starts. What is your theory for how you win those battles rather than becoming a cost-savings tool with free security features that serious buyers ignore?

7. You are hiring aggressively with 24 open positions -- what is your revenue per employee today, and what does the hiring plan imply about your burn and runway?

8. What is the single biggest risk to your business in the next 18 months -- AWS pricing changes, a well-funded competitor replicating group buying, or something else?

9. Spandana, your previous company (Sleek) was acquired by Snackpass -- what specifically did you learn from building and selling that company that has directly shaped how you built Pump?

10. If AWS were to launch a free, automated savings plan optimizer as a native product tomorrow, what percentage of your value proposition would remain, and how does your response strategy look?
