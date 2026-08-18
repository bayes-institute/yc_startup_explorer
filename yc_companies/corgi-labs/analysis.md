# Corgi Labs â VC Investment Memo

**Batch:** W23 | **Status:** Active | **Location:** Singapore | **Team:** 3 | **Founded:** 2022
**YC Partner:** Gustaf Alstromer | **Website:** corgilabs.ai

---

## 1. Industry Reality and Underlying Pain

Payment fraud and chargebacks are a persistent, costly tax on e-commerce and SaaS businesses. For a merchant processing $10M per year in card transactions, a chargeback rate of 1% means $100K in lost revenue, plus the administrative cost of dispute handling (typically $15-70 per case in staff time), plus the reputational risk of exceeding processor thresholds â at 1% chargebacks, Stripe and Shopify Payments will flag an account; at 2%, they may terminate it. The average e-commerce fraud rate has increased as card-not-present volume has grown and as fraud tooling has become increasingly commoditized and accessible.

The core pain is not that fraud exists â merchants accept some level of fraud as a cost of doing business in digital commerce â but that the signals needed to detect and prevent fraud are fragmented, delayed, and hard to act on. Payment processors provide dispute dashboards that report what happened days or weeks after the fact. Fraud tools like Signifyd or Kount operate as black-box models that approve or decline transactions without explaining the underlying rule logic. Merchants relying on manual review have no scalable system for flagging transactions that fall into ambiguous zones.

For fast-growing e-commerce companies in particular, the problem compounds at scale: fraud patterns shift with each new product line, each new geography, and each promotional event. A rule set that worked at $1M GMV is often inappropriate at $10M GMV. The analytics infrastructure to understand this in real time does not exist in most SME and growth-stage merchant stacks.

---

## 2. Why This Problem Deserves a Company Now

The convergence of AI and modern payment infrastructure creates a window where a small team with deep payment data science expertise can build significantly better fraud detection than what incumbents offer, at a price point accessible to growth-stage merchants.

Stripe, Shopify, and Adyen now expose programmatic rule engines (Stripe Radar, Shopify fraud tools, Adyen RevenueProtect) that merchants can configure but rarely do effectively â most merchants use default settings and accept suboptimal outcomes. An AI layer that sits above these rule engines, analyzes transaction patterns, and recommends specific rule configurations turns a passive tool into an active fraud management system. This was not technically or commercially practical at the same level of precision before large-scale ML models became available.

Additionally, the shift to real-time data pipelines (webhooks, event streaming from Stripe and Shopify) means a small company can build near-real-time fraud analytics without a large data infrastructure team â something that would have required a full data engineering team five years ago.

---

## 3. What Customers Did Before

Most growth-stage e-commerce and SaaS businesses before Corgi Labs did one of three things. First, they relied entirely on the default fraud protection built into their payment processor. These are adequate for average merchants but not tuned to specific business models, verticals, or risk tolerances. Second, they purchased point solutions: specialized chargeback management services like Chargebacks911 or Midigator, which help fight disputes after the fact but do not prevent fraud or help merchants understand their dispute patterns proactively. Third, larger merchants invested in enterprise fraud platforms like Signifyd, Kount, or Riskified â solutions that cost $50K+/year, require significant implementation effort, and are designed for businesses with dedicated fraud operations teams, not growth-stage companies with no fraud analyst on staff.

None of these approaches combined analytics (understand what is happening), AI detection (flag specific suspect transactions), and rule recommendations (configure the existing payment tool stack) in a single unified workflow accessible to a small operations team.

---

## 4. Product Mechanics

Corgi Labs offers three integrated products built on a shared data layer. First, an Analytics dashboard that aggregates dispute and fraud metrics across the merchant's payment processor(s), giving merchants a unified view of chargeback rates, dispute reasons, and fraud patterns by product, geography, and time of day. Second, an AI Transaction Flagging model that reviews transactions in or near real time and highlights specific orders for merchant follow-up, surfacing high-risk orders for human review rather than producing a blanket block/allow binary. Third, a Rule Recommendation Engine â the most technically differentiated component â that analyzes the merchant's historical dispute and fraud patterns and recommends specific rule configurations that can be implemented directly in Stripe Radar, Shopify, or Adyen RevenueProtect. This closes the loop: analytics surface the problem, AI flags at-risk transactions, and recommendations tell the merchant what to change in their payment stack to prevent the next wave.

---

## 5. Key Wedge and Differentiation

The key wedge is deep payment processor integration combined with actionable recommendations rather than passive dashboards. Most fraud analytics tools report what happened; Corgi Labs tells merchants what to do about it, calibrated to the specific rules available in their processor. Building accurate rule recommendations for Stripe Radar, Shopify, and Adyen requires deep familiarity with each platform's rule language, logic, and effectiveness characteristics â a narrow expertise that creates a short-term barrier to replication.

The founder's background reinforces this: Saif Farooqui spent time as a data scientist at Stripe, Google, and Facebook. The Stripe background in particular suggests deep institutional knowledge of how Stripe Radar works, what merchant data Stripe surfaces via API, and where the gaps in Stripe's native fraud tooling are â knowledge that informs both the product design and the partnership approach.

---

## 6. Customer Profile

Primary customer: an e-commerce company processing $1M-$50M GMV annually, running on Stripe, Shopify, or Adyen, experiencing chargeback rates above 0.5% or fraud losses above budget, and without a dedicated fraud analyst on staff. The operations or finance lead handles fraud as a part-time responsibility. Geography: US, UK, Southeast Asia (consistent with Singapore base), or Australia.

Secondary customer: a SaaS business with significant card volume (subscription billing) experiencing subscription fraud, credential stuffing-driven unauthorized charges, or high dispute rates from card-not-present transactions where the service was legitimately rendered but the cardholder denies it.

The Singapore location suggests an initial focus on the Southeast Asian e-commerce market, where merchants are underserved by enterprise fraud tools designed for US/EU merchants â an interesting early wedge given that Stripe and Shopify have both expanded aggressively into Southeast Asia.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the product structure, the most likely models are a SaaS subscription tiered by GMV or number of transactions analyzed, or success-based pricing tied to a percentage of fraud and dispute reduction versus a baseline. Given the small team size (3 people), the company likely serves a limited customer base in a hands-on engagement model, appropriate for a W23-vintage company still finding product-market fit. The absence of news coverage and job postings as of mid-2026 suggests either a deliberate low-profile approach or slow traction â the latter being a risk flag for a company three years post-YC with a still-minimal team.

---

## 8. Competitive Landscape

Processor-native tools (Stripe Radar, Shopify fraud analysis, Adyen RevenueProtect) are free or low-cost, deeply integrated, but static and untailored to specific merchants â this is the default competitor. Enterprise fraud platforms (Signifyd, Riskified, Kount, Sift) have strong ML models and broad integrations, but are priced for mid-market and enterprise merchants ($50K+/year) with implementation overhead that makes them inaccessible to growth-stage companies. Chargeback management specialists (Chargebacks911, Midigator) address the dispute handling workflow after fraud occurs rather than preventing it. Analytics-first tools (Sardine, Unit21) are adjacent but focused on different segments or fraud types.

Corgi Labs's theoretical position â affordable, AI-driven, integrated with existing processor rule engines â occupies a gap between the processor-native tools (free but dumb) and enterprise platforms (smart but expensive). Whether that gap is large enough and underserved enough to support a standalone business at scale is the central question.

---

## 9. Expansion Path

Near-term: expand integrations to cover major payment processors comprehensively (adding PayPal, Braintree, WooCommerce beyond Stripe/Shopify/Adyen), expanding addressable market and reducing processor concentration risk.

Medium-term: build out the analytics layer into a broader payment intelligence platform â acceptance rate optimization (increasing approval rates for legitimate transactions incorrectly declined by overly aggressive fraud rules is often worth more in recovered revenue than fraud prevention itself), BIN routing optimization, and gateway performance benchmarking.

Long-term: the combination of cross-merchant fraud signal aggregation creates the conditions for a network-based fraud model â where patterns identified at one merchant can be used to protect others in the network, similar to how Signifyd's network approach works. This requires sufficient merchant volume to make the network valuable. Geographic expansion from Singapore into broader Southeast Asia and from there into the US SME market is the natural path.

---

## 10. What Is Missing from Public Data

The most important missing data points are customer count, ARR, and chargeback reduction efficacy metrics. Without these, it is impossible to assess whether Corgi Labs has found product-market fit in three years of operation. The team of 3 post-YC W23 raises the question of whether this reflects a deliberate bootstrap approach, fundraising difficulty, or slow revenue growth. The absence of any news coverage is notable for a fraud-detection company, a space with regular press coverage. The geographic distribution of customers is unknown and would significantly affect the go-to-market assessment. Whether the company has obtained additional funding beyond YC is not reflected in public data.

---

## 11. Founder Interview Questions

1. Three years post-YC with a team of 3 â what is the current ARR, and what has the growth trajectory looked like quarter over quarter since graduating from W23?

2. Your most differentiated product appears to be the rule recommendation engine for Stripe/Shopify/Adyen â what percentage of your customers actually implement the recommended rules, and what measurable impact have you seen on chargeback rates for merchants who do?

3. You have deep Stripe background â do you have any form of partnership, data-sharing arrangement, or referral relationship with Stripe, Shopify, or Adyen, or are you building entirely on top of their public APIs?

4. The fraud detection market has well-funded enterprise players and free processor-native tools. What is the specific merchant archetype where Corgi Labs wins consistently, and what is the most common objection you lose deals on?

5. Acceptance rate optimization â increasing approval rates on legitimate transactions that are currently declined â is often a larger revenue lever than fraud prevention for growing merchants. Is this in your roadmap, and have customers asked for it?

6. Singapore-based: is your primary customer base in Southeast Asia, the US, or global? And what does the go-to-market motion look like in terms of inbound vs. outbound, and average sales cycle?

7. Network effects are the primary moat for fraud detection at scale â what would it take to build a cross-merchant fraud signal network, and at what merchant volume does the network start generating meaningful signal above what individual merchant data provides?

8. What is your pricing model, and what is the typical contract size? How does CAC compare to 12-month LTV in your current customer base?

9. Chargebacks have multiple causes (friendly fraud, genuine unauthorized use, service disputes) â which category does your model address most effectively, and which is the hardest to prevent given the available signals?

10. What is the single biggest limitation of building on top of Stripe Radar's rule engine versus building a fraud decisioning layer that sits in front of the payment processor entirely?
