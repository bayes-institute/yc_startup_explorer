# Investment Memo: FlyCode

**YC Batch:** S22 | **Founded:** 2021 | **Location:** Boston, MA | **Team:** 7 | **Status:** Active
**Founders:** Tzachi Davidovich (CEO), Etai Avrahami (CTO), Jake Vacovec
**Website:** flycode.com

---

## 1. Industry Reality and Underlying Pain

Every subscription business loses revenue it has already earned. When a customer's credit card expires, gets replaced after fraud, hits its limit, or is declined for any bank-side reason, the transaction fails — and the revenue goes unrecovered unless the merchant actively pursues it. The customer, in most cases, has no idea this happened. They did not choose to cancel. This is involuntary, or passive, churn, and it is systematically underestimated by subscription operators.

Stripe's own billing data, cited on FlyCode's site, found that 43% of subscription businesses do not know how much revenue they are losing to involuntary churn — yet 72% identify churn reduction as a top priority. Payment failure rates across subscription businesses typically run 5-15% of attempted charges, and naive retry logic (retry once on day 3, again on day 7) leaves a substantial fraction of those transactions permanently lost. The industry norm for unassisted recovery rates is around 50-55%, meaning roughly half of all failed payments are recovered, and half are not.

For a SaaS business at $10M ARR, losing 5% of revenue to unrecovered failed payments represents $500,000 in annual revenue that simply never lands. This is high-margin revenue on customers who intended to pay, and recovering it requires no customer acquisition cost, no product change, and no sales effort.

The pain compounds because most companies treat payment failure as a processor problem. They rely on Stripe, Braintree, or their subscription management platform to handle retries — which those platforms do, but generically, with fixed schedules and no per-customer optimization. The result is a systemic revenue leak that is measurable, recoverable, and largely ignored.

---

## 2. Why This Problem Deserves a Company Now

The problem has existed since the first subscription business. Three factors make now the right moment for a dedicated ML-driven solution.

First, machine learning has matured to the point where per-customer, per-failure-reason retry optimization is tractable at commercial scale. Predicting the optimal retry window for a specific cardholder — accounting for their bank, geographic timezone, failure reason code, payment history, and card type — requires models trained on large transaction datasets. FlyCode's ability to build and operate those models at the level of individual merchants is now feasible with modern ML infrastructure.

Second, the subscription economy has scaled to the point where this is a large-enough market. Subscription and recurring revenue businesses collectively process trillions in annual transactions. Even a 1-2% improvement in recovery rate on a $50M ARR subscription business represents $500,000 to $1M in revenue — more than enough to justify a vendor relationship and produce attractive ROI.

Third, Stripe's and Visa's partnership ecosystems now provide the integration infrastructure for a zero-code deployment. FlyCode's Stripe app requires no engineering work from the merchant, dramatically compressing the sales cycle and deployment friction, which is the historical bottleneck for adding a third-party payment tool to a mature subscription stack.

---

## 3. What Customers Did Before

Before FlyCode, subscription businesses handled failed payments through one of several inadequate approaches:

**Processor-default retry logic.** Stripe, Braintree, and other processors offer basic smart retries as part of their billing products. These use generic models — not models trained on the specific merchant's customer base — and do not coordinate retry timing with outbound communication to the customer.

**Subscription platform dunning tools.** Recurly and Chargebee offer built-in dunning workflows: configurable retry schedules and templated email sequences. These are better than nothing but still rule-based and not ML-optimized per customer.

**Manual processes.** Smaller merchants email customers directly when payments fail, relying on customer service staff to follow up. This is labor-intensive and inconsistently executed.

**Ignoring the problem entirely.** As Stripe's data shows, 43% of subscription businesses do not even know the scale of their involuntary churn. These companies are losing revenue with no awareness that a solution exists.

FlyCode's case studies quantify what this gap means in practice: Cymbiotika had a 52% recovery rate with their existing stack before FlyCode raised it by 22 percentage points. Framer's recovery rate increased by 18%+ in two months. These are not incremental gains — they represent material revenue at the margin that was previously unrecoverable.

## 4. Product Mechanics

FlyCode's platform operates as a revenue intelligence and payment recovery layer that sits alongside the merchant's existing payment infrastructure. The core product has three components:

**ML-powered payment optimization.** FlyCode analyzes the merchant's historical transaction data — failure codes, cardholder behavior, bank response patterns, timing correlations — to build a custom model for that merchant's customer base. The model determines the optimal retry timing for each individual failed payment, accounting for failure reason, card type, bank, and customer history. This per-merchant, per-cardholder optimization is the core technical differentiation over generic retry logic.

**Coordinated transactional communications.** Retry attempts are synchronized with outbound emails and SMS to the affected customer. The communications are timed to maximize the probability of the customer updating their payment method — not just blasted on a fixed schedule. The platform manages email deliverability using the merchant's own domain to maximize open rates.

**Revenue intelligence dashboard.** Merchants see real-time visibility into failure rates, recovery rates, revenue at risk, and trend data. FlyCode offers a free payment audit that quantifies the recoverable revenue before a merchant commits to the platform, which functions as a sales tool that makes the value case concrete prior to conversion.

The platform supports out-of-the-box integrations with major payment processors and subscription management platforms, plus a Stripe-native app that requires zero engineering work. FlyCode also offers white-label capabilities for billing platforms that want to offer payment recovery to their own merchant customers.

---

## 5. Key Wedge and Differentiation

FlyCode's wedge is a combination of outcome-based pricing and superior ML performance on the specific problem of payment recovery.

The outcome-based pricing model is structurally important. FlyCode charges based on recovered revenue — not per seat, not a flat subscription. This eliminates the procurement objection for the initial sale: if FlyCode does not recover revenue, the merchant pays nothing or very little. The company claims a target of 10x ROI on monthly recovery and 20x on net new revenue. Cymbiotika's case study shows a 24x ROI.

The technical differentiation is per-merchant model customization. Unlike processor-native retry logic or generic dunning tools, FlyCode builds a model tuned to each merchant's specific customer base, failure patterns, and payment history. This means FlyCode should systematically outperform generic tools on recovery rate.

The Stripe and Visa partnerships provide both distribution advantage (Stripe app marketplace exposure) and data advantage. The Stripe app with no-integration deployment compresses the merchant's time-to-value from weeks to hours and removes engineering resource requirements from the buying decision.

The 45-day money-back guarantee removes the remaining adoption risk and converts a trust problem into a trial problem.

---

## 6. Customer Profile

FlyCode's disclosed customer base spans two segments: SaaS subscription businesses and DTC subscription eCommerce.

**SaaS companies:** Framer (design/web builder). SaaS companies typically have stable monthly billing, high average contract values, and customers who are engaged with the product and therefore likely to resolve payment issues if reached intelligently.

**DTC subscription eCommerce:** Cymbiotika (health supplements) is the anchor case study. DTC subscription companies have high transaction volumes, lower average order values, and customers who may be less brand-engaged — making the ML optimization and communication timing even more critical for recovery.

The stated buyer personas are CFOs, retention leads, and revenue operations and billing leaders at high-growth companies. The ideal FlyCode customer has sufficient subscription transaction volume that per-customer ML optimization adds meaningful incremental recovery over generic tools.

---

## 7. Business Model and Pricing

FlyCode uses outcome-based pricing: merchants pay based on the revenue FlyCode recovers, not a flat fee. The stated model targets 10x ROI on monthly recovery and 20x ROI on net new (previously irrecoverable) revenue.

This pricing structure has compounding advantages. It aligns FlyCode's revenue directly with customer value, eliminating the classic SaaS problem of customers paying for tools that underperform. It scales automatically with customer size — a $5M ARR business and a $500M ARR business both see FlyCode's take as a percentage of recovered revenue, so contract value grows without renegotiation. It creates a sales motion focused on a quantified ROI calculation rather than feature comparison.

The model also creates retention dynamics: as long as FlyCode is recovering revenue in excess of its fees, there is no rational basis for a customer to churn. The switching cost is the knowledge embedded in FlyCode's per-merchant model and the recovery rate improvement that would disappear upon switching.

All plans include a free payment audit, smart retry models, coordinated emails, custom recovery schedules, reporting dashboard, and payment expert support. The 45-day money-back guarantee further reduces commitment risk.

## 8. Competitive Landscape

**Stripe Smart Retries:** Stripe's native dunning product is the primary baseline competitor. It is already installed for any Stripe merchant and costs nothing incremental. FlyCode's differentiation is per-merchant ML optimization versus Stripe's cross-merchant generic model.

**Subscription platform dunning:** Recurly, Chargebee, and Paddle offer built-in recovery workflows. These are adequate for merchants who do not prioritize payment recovery optimization but are rule-based and not customized per merchant.

**Dedicated dunning tools:** Churn Buster and Gravy (now acquired by Chargebee) address similar problems. Churn Buster is the most direct competitor — it offers recovery services for subscription eCommerce with human concierge follow-up in addition to automated retries. The competitive differentiation is FlyCode's ML-first approach and Stripe partnership.

**ProfitWell (now Paddle):** ProfitWell's Retain product was a significant player in SaaS payment recovery before its acquisition by Paddle. The integration into Paddle may reduce its go-to-market aggressiveness in the independent market, creating an opening.

The market is not winner-take-all: most subscription businesses have only one payment recovery vendor, and the switching cost is low enough that best-in-class performance is the primary selection criterion.

---

## 9. Expansion Path

FlyCode's stated product vision has expanded beyond the initial failed payment recovery use case into a broader revenue intelligence layer for subscription billing. The product platform now includes customer outreach (proactive communication with at-risk customers before payments fail), retention flows (identifying high-LTV customers who are churning actively), and always-on agents (continuously monitoring and acting on revenue risk signals).

Geographic expansion is a natural lever given that payment failure rates and subscription models are global phenomena. FlyCode's Visa partnership likely provides infrastructure for cross-border payment intelligence.

The white-label product is an alternative distribution path: selling FlyCode's ML capabilities to billing platforms (Recurly, Chargebee, WooCommerce, Shopify) as a revenue-enhancing service they offer to their own merchant customers. This could create a platform relationship that drives scale without a direct enterprise sales motion.

---

## 10. What Is Missing from Public Data

- Revenue and growth rate: No ARR or MRR figures are disclosed. Whether the business is at $500K ARR or $5M ARR has significant implications for scale and growth rate.
- Number of active merchants: The case study customers are disclosed, but total merchant count, average contract value, and distribution of merchant size are unknown.
- Recovery rate benchmarks: FlyCode claims 10x improvement over basic tools, but independent benchmarks comparing FlyCode to Churn Buster, Stripe Smart Retries, and Recurly dunning in controlled conditions are not available.
- Gross margin: As a primarily software business with ML infrastructure costs, the gross margin should be high — but the actual number is not disclosed.
- Own customer churn: How long do merchants stay on FlyCode? If merchants churn after proving out the product, the model is less attractive than the gross revenue numbers suggest.
- Visa partnership details: The specific nature of the Visa partnership and whether it provides proprietary card network data — which would be a significant competitive moat — is not disclosed.

---

## 11. Founder Interview Questions

1. What does a typical merchant's recovery rate look like before FlyCode, and what is the average improvement your ML model delivers? How does that performance vary across SaaS versus DTC eCommerce, and what drives the variance?

2. Your outcome-based pricing model creates perfect alignment with customer value but also makes your revenue highly correlated with your customers' subscription volumes. What happens to your revenue if a customer's overall business contracts or their payment failure rate naturally decreases?

3. The Stripe app with no-integration deployment is a significant advantage for speed-to-value. What percentage of your current customers are using the no-code Stripe integration versus custom integrations, and how does that affect recovery rates and customer satisfaction?

4. Churn Buster and ProfitWell Retain (now Paddle) have been in this market for several years. In competitive sales situations where you are directly compared, what is your win rate and what most often determines whether you win or lose?

5. You describe FlyCode as a revenue intelligence layer with outreach, retention, and agent capabilities beyond payment recovery. What percentage of your current revenue comes from those adjacent products, and how has the expansion affected your sales motion?

6. Your ML models are built per-merchant. Does training those models on cross-merchant aggregate data (with anonymization) improve individual merchant model performance, and how do you handle merchant data privacy concerns in that context?

7. The Visa partnership is mentioned prominently. What specifically does that partnership provide — distribution, data access, co-marketing, or technology integration — and how material is it to your product performance and go-to-market?

8. A $500M ARR subscription business losing 5% to payment failure represents $25M in recoverable revenue. Is your pricing model designed to scale to enterprise contract values at that level, and have you closed any enterprise deals where FlyCode's fee represents $500K+ annually?

9. What is your current gross margin, and how does your cost structure break down between ML infrastructure, customer support (the payment expert layer), and go-to-market?

10. The white-label product for platforms is a different business model from direct merchant sales. Is that a current revenue line or a future product direction, and which platforms are you in conversations with?
