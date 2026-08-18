# Subsets -- Investment Memo

**Batch:** S23 | **Status:** Active | **Team:** 7 | **HQ:** Copenhagen, Denmark
**Raised:** $6.1M | **YC Partner:** Tom Blomfield
**Named Customers:** The Atlantic, NBCUniversal, Daily Mail, Matas Group, Hearst

---

## 1. Industry Reality and Underlying Pain

Consumer subscription businesses -- digital media, streaming, publishing, retail membership programs -- are caught in a structural tension: subscriber acquisition costs have risen sharply as digital advertising costs compounded, while churn rates have remained stubbornly high. The economics of a subscription business are driven by a single lever more than any other: how long the average subscriber stays. A subscriber who stays 24 months instead of 12 months generates roughly the same amount of revenue for half the customer acquisition cost on a per-dollar basis. This makes retention the highest-leverage variable in the business model.

Despite this, the organizational structure of most subscription businesses creates a retention execution gap. The data science team knows which subscribers are at risk of churning but cannot autonomously run interventions -- they need to define segments, brief the CRM team, build email journeys, wait for engineering to expose new data fields, and eventually receive results weeks or months later. The CRM and retention teams want to act on the insights but cannot access or interpret the behavioral data that lives in separate systems. The result is that most subscription businesses run retention programs that are slow (months from insight to experiment), broad (targeting large, poorly differentiated segments), and unmeasured (A/B test infrastructure requires engineering support that is always backlogged).

---

## 2. Why This Problem Deserves a Company Now

Three developments make this the right moment. First, the quality of machine learning for churn prediction -- particularly explainable ML that can describe WHY a specific subscriber is at risk in behavioral terms, not just a probability score -- has advanced to the point where those explanations are actionable by non-technical retention teams without translation by a data scientist. Second, the growth of headless CRM infrastructure (Braze, Iterable, Salesforce Marketing Cloud) means that once a platform can compute and sync targeted segments, it can activate those segments across channels without engineering involvement. Third, the consumer subscription economy matured from growth-mode to profitability-mode between 2022 and 2024 -- the streaming bundle fatigue wave and the digital media advertising collapse forced subscription businesses to prioritize retention over acquisition, dramatically raising willingness to pay for retention tooling.

---

## 3. What Customers Did Before

Before Subsets, subscription retention teams operated in a pattern DailyMail+ Head of Retention described directly: since behavioral data was not available in the CRM system, the retention team required support from the internal data team to model and add new data, which prevented the retention team from creating segments, setting up experiments, and measuring the impact. The consequence was that teams would often resort to broader linear journeys and rely on the CRM data, such as open rates and click-through rates. The Matas case study adds further color: the loyalty team did not have clear indications about which subscribers to prioritize for specific retention initiatives, but also lacked an efficient way to run experiments and measure the actual impact. The status quo was expensive, slow, and produced campaigns with limited measurable impact, but fixing it required engineering bandwidth perpetually allocated elsewhere.

---

## 4. Product Mechanics

Subsets operates as a decisioning layer between a subscription business's data sources and its engagement channels. The data inputs are subscription platform data, product and behavioral engagement data (sessions, pageviews, content consumed, time in app), and CRM data -- ingested via integrations with Snowflake, BigQuery, Databricks, Stripe, Piano, Zuora, RevenueCat, and other subscription management platforms. On top of this data, Subsets trains a unique ML model per customer on their specific first-party behavioral signals -- not a generic churn model applied uniformly, but a model calibrated to the specific behaviors that predict churn in that publisher's or retailer's subscriber base.

The outputs are predictive audiences: automatically identified cohorts (dormant subscribers who were active 30-60 days ago, subscribers with declining content breadth over the past two weeks) surfaced to the retention team through an intuitive, non-technical UI. Explainable AI shows why each subscriber is in the audience -- which behaviors are driving the risk -- providing the context needed to design a relevant intervention. From audience to action, Subsets integrates directly with 30+ CRM and engagement platforms (Braze, Sailthru, Salesforce Marketing Cloud, Iterable, MoEngage, Agillic) to sync segments automatically and orchestrate A/B tests. When an experiment achieves significance and demonstrates a lift, Subsets recommends turning it into an always-on automation.

Customer results: Matas achieved a 29-point retention lift and 20% more orders in 30 days; DailyMail+ boosted 30-day engagement by 14%; DailyMail+ also increased CLV by 32%; another streaming media company boosted engagement by 23% and trial signups by 110%.

---

## 5. Key Wedge and Differentiation

The core wedge is the combination of audience intelligence and end-to-end experiment automation in a no-code interface designed for commercial (non-technical) teams. This is not just a churn prediction tool -- prediction tools exist and have limited adoption because predictions that require engineering to act on are not actionable at the speed the market demands. The differentiation of Subsets is closing the full loop from who is at risk and why, to intervention designed and running in the CRM, to impact measured across the right metrics -- without requiring data team or engineering involvement.

The per-customer ML model is a second differentiator. Generic churn models applied across industry systematically underperform models that learn the specific behavioral fingerprint of engagement in a given product. The breadth of integrations -- 34 listed -- is a meaningful moat: each integration is a business development relationship and technical certification that competitors cannot replicate quickly.

---

## 6. Customer Profile

The buyer is a Head of Retention, VP of Subscriptions, or Chief Revenue Officer at a consumer subscription business with an active paying subscriber base in the tens of thousands to millions. The named customers -- The Atlantic, NBCUniversal, Daily Mail, Matas Group, Hearst -- indicate a focus on established subscription media and retail membership programs in the $50M-$2B revenue range. The organizational profile Subsets serves is one where: a retention or CRM team exists as a dedicated function; that team does not control the data science or engineering roadmap; and the business has enough subscriber volume that cohort analysis and A/B testing is statistically meaningful.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed but is consistent with enterprise SaaS at the customer scale served. Benchmarks for comparable retention intelligence platforms suggest contract values in the $50K-$250K/year range for mid-to-large subscription businesses. The $6.1M raise for a team of 7 implies lean operations and capital efficiency.

---

## 8. Competitive Landscape

The retention intelligence market has several layers of competition. Horizontal CRM platforms (Braze, Iterable) can build audience segmentation features and have financial incentive to add Subsets-like capabilities. Vertical-specific tools exist: Cleeng and Zuora for streaming and media subscription management with basic churn analytics; ChurnZero and Gainsight for B2B SaaS retention with a different buyer profile. The closest direct competitor is Klaviyo (e-commerce retention marketing with AI features) but Klaviyo is focused on DTC e-commerce, not subscription media. The key structural defense is the combination of per-customer ML models plus CRM integrations plus no-code experiment management -- no existing platform has all three.

---

## 9. Expansion Path

The natural expansion vectors are: vertical (from media subscription into adjacent subscription verticals -- streaming, SaaS with a consumer component, subscription healthcare and fitness, insurance renewal); geographic (the US market is larger than the European market and has the named customers to use as references for a US sales push); and functional (from retention-only to full lifecycle, including acquisition optimization). The integration ecosystem is an underutilized strategic asset -- Subsets could deepen platform partnerships into co-sell agreements with Braze, Salesforce Marketing Cloud, or Piano. Longer term, the per-customer behavioral models accumulated across dozens of publishers constitute a proprietary dataset that could enable cross-customer benchmarking, creating network effects as the customer base grows.

---

## 10. What Is Missing from Public Data

Revenue and ARR are not disclosed, making it difficult to assess growth trajectory. Net revenue retention -- whether existing customers expand their use and spend -- is the most important metric for a platform business of this type and is not public. The customer case studies demonstrate impressive lift percentages but are specific experiments rather than representative of average performance; understanding whether results are consistent across the customer base or concentrated in best-case campaigns is critical. The Subsets team has strong academic backgrounds (Mathematical Modeling and Data Science from Technical University of Denmark) well-suited for the modeling component, but the commercial execution track record -- building and scaling a B2B enterprise sales function -- is less visible in public bios.

---

## 11. Founder Interview Questions

1. What is your current ARR and net revenue retention, and how many of your named enterprise customers (The Atlantic, NBCUniversal, Hearst, Matas, Daily Mail) have expanded their contracts since initial onboarding?

2. The Matas case study showed a 29-point retention lift and the Daily Mail case showed 14% engagement uplift. Are those representative of typical results across your customer base, or are they best-case outcomes -- and what does the distribution of measured lift look like across all experiments run on the platform?

3. Braze and Salesforce Marketing Cloud are both investing heavily in AI-powered audience intelligence. How do you win customers who are being pitched AI retention features by their existing CRM vendor, and what is your evidence that Subsets produces meaningfully better outcomes than CRM-native AI features?

4. Your per-customer ML model is a key differentiator. How long does it take for the model to produce useful predictions for a newly onboarded customer, and what minimum subscriber volume and data history does a customer need before the model is predictive?

5. You have 34+ integrations. Which three integrations drive the majority of your customer activations, and are there integration gaps that are causing you to lose deals?

6. The Copenhagen headquarters creates a geographic tension with a US-heavy named customer list. What is your US go-to-market structure -- do you have US-based sales and customer success, and what has been the impact of timezone and relationship distance on US enterprise sales cycles?

7. Consumer subscription businesses are consolidating -- streaming bundles, media mergers -- which could reduce your addressable customer count. How does your pipeline composition reflect that consolidation risk, and are you expanding into subscription verticals outside media?

8. Martin Johnsen background is in management consulting helping organizations scale AI, and Oliver Brandt background is in MLOps at a large logistics company. How did that background give you the initial insight into the retention automation problem, and did you have industry connections into subscription media that accelerated early customer acquisition?

9. The experiment management feature is a core differentiator, but running rigorous A/B tests requires sufficient subscriber volume to achieve statistical significance in a reasonable timeframe. What is the minimum subscriber base a customer needs for the experiments to be meaningful, and does this create a natural market size ceiling?

10. You raised $6.1M across YC and subsequent rounds for a team of 7. What does the next funding round look like in terms of use of capital -- are you planning to accelerate primarily on sales and GTM, on product and integrations, or on expanding the data science and ML infrastructure?
