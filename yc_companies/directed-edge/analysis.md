# Investment Memo: Directed Edge

**Batch:** S09 (Summer 2009)
**Stage:** Mature / Bootstrapped
**Location:** San Francisco, CA
**Team Size:** 2
**Website:** http://directededge.com

---

## 1. Executive Summary

Directed Edge is a YC S09 alumni company that provides product recommendation infrastructure for e-commerce businesses, primarily through a Shopify plugin that delivers half a million recommendations per day. Founded over 15 years ago, the company has operated as a small, bootstrapped business with a 2-person team serving the Shopify ecosystem. The core product replicates Amazon-style collaborative filtering recommendations -- Related Products, Shopping Cart Recommendations, Personalized Recommendations, and Product Bundles -- via a REST API with a Shopify App Store presence.

This memo evaluates Directed Edge from a current investment perspective. The honest assessment is that Directed Edge is a mature, niche product business that has not scaled into a venture-scale company over 15+ years. It operates a stable, small-scale SaaS product with modest recurring revenue but faces significant structural headwinds from commoditization and competition.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | Circa 2009 |
| Batch | S09 |
| Headquarters | San Francisco, CA |
| Team | 2 (Scott Wheeler, Founder) |
| Target Customer | E-commerce merchants on Shopify |
| Core Offering | Product recommendation engine via REST API and Shopify plugin |

Directed Edge delivers Amazon-style recommendations -- Related Products, Shopping Cart Recommendations, Product Bundles, Personalized Recommendations, Recently Viewed, and Transactional Email Recommendations -- to e-commerce stores, with half a million recommendations served per day through the Shopify ecosystem.

---

## 3. Problem and Market Opportunity

**The Problem**

E-commerce merchants want to increase average order value and conversion rates through product recommendations, but building Amazon-quality recommendation systems from scratch requires significant engineering resources unavailable to most small and mid-size merchants. Third-party recommendation services solve this by providing pre-built infrastructure.

**Market Size**

The e-commerce personalization market is large -- estimated at $5-10B globally -- but highly competitive. Shopify has over 2 million active merchants, providing a substantial addressable market for a Shopify-native recommendation plugin. However, Shopify itself has expanded its native analytics and recommendation capabilities, and many competing apps exist in the Shopify App Store.

---

## 4. Solution and Product

Directed Edge provides a comprehensive recommendation product for Shopify merchants:

- **Related Products**: Shows products related to the item currently viewed
- **Shopping Cart Recommendations**: Shows products related to items in cart
- **Product Bundles**: Shows two products that can be purchased together
- **Personalized Recommendations**: Tailored recommendations for returning customers
- **Top Products**: Bestseller lists
- **Recently Viewed**: Customer browsing history recommendations
- **Transactional Email Recommendations**: Product recommendations in order confirmation emails

Additional features include an advanced hand-picker for manual recommendation curation, business rules engine (written in Liquid template language), and CSV import/export for existing hand-picked recommendation data.

The product is well-featured and functional. The REST API with language bindings enables integration beyond Shopify, though the primary distribution is through the Shopify App Store.

---

## 5. Business Model and Unit Economics

**Revenue Model**: SaaS subscription pricing based on number of recommendations served or store size. Typical Shopify app pricing for recommendation engines ranges from $30-$300/month per merchant.

**Unit Economics**: With a 2-person team and a focused Shopify plugin, the business likely operates with very low overhead and can be profitable at relatively low ARR. The question is whether the business has sufficient scale and growth trajectory to be investable at a meaningful valuation.

**Half a Million Recommendations/Day**: This is an operational metric that demonstrates the product is live and generating usage. However, without knowing the number of active merchants and revenue per merchant, it is difficult to translate this into revenue estimates.

---

## 6. Traction and Validation

- **Half a million recommendations delivered per day** via the Shopify plugin
- **Shopify App Store presence** with a live, functional product
- **15+ years of operation** demonstrates survival and some degree of product-market fit
- **No job postings** -- the company is not hiring, suggesting stable or declining growth
- **No recent funding rounds** -- the company appears to be fully bootstrapped
- **No news coverage** -- very limited public information on revenue, growth, or customer count

The half-million-per-day recommendation volume is encouraging, but without knowing the number of active merchants, revenue, or growth trajectory, it is difficult to assess the business fully.

---

## 7. Team Assessment

**Scott Wheeler (Founder)** -- The sole named founder. No LinkedIn or Twitter profile available in the data, which limits the ability to assess background. With a 2-person team after 15+ years, the team has demonstrated sustainability but not scale.

**Assessment**: Limited information available on the team. The 2-person size after 15+ years suggests a lifestyle business rather than a growth-oriented venture. This does not diminish the founder's technical achievement in building a functioning recommendation system, but it limits the venture investment thesis.

---

## 8. Competitive Landscape

| Competitor | Approach | Status |
|---|---|---|
| Shopify Recommendations | Native Shopify feature | Free, built-in, significant headwind |
| LimeSpot | Shopify recommendation app | Well-funded, larger scale |
| Also Bought | Shopify recommendation app | Direct competitor in App Store |
| Rebuy Engine | Shopify personalization | Well-funded, broader feature set |
| Nosto | E-commerce personalization platform | Enterprise-focused, larger scale |
| Barilliance | Personalization platform | Enterprise, higher ACV |

The competitive landscape has deteriorated significantly since 2009. Shopify now offers native recommendation features, and the App Store has many competing apps with aggressive pricing and larger engineering teams. This is the primary risk factor for Directed Edge.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Shopify native recommendations compete directly | High | Business rules and hand-picker features offer differentiation |
| Competing Shopify apps with better resources | High | Longevity and stability may retain existing customers |
| 2-person team limits growth and feature velocity | High | Low overhead enables profitability at small scale |
| No visible growth or hiring signal | High | May indicate stable but not growing revenue base |
| AI-native recommendation systems emerging | Medium | Could obsolete rule-based recommendation approaches |

---

## 10. Investment Thesis

**Honest Assessment**: Directed Edge does not present a compelling venture investment opportunity in its current form. The company has operated for 15+ years without achieving venture-scale growth, the competitive landscape has intensified significantly, and the 2-person team with no hiring signals suggests the business has plateaued.

**Potential Value Scenarios**:
1. **Acqui-hire**: The technology and operational track record could be valuable to a larger e-commerce platform or recommendation company.
2. **Strategic acquisition**: A Shopify-focused SaaS consolidator could acquire the product to roll it into a larger portfolio.
3. **Pivot to AI-native recommendations**: A pivot to GPT-style or deep-learning recommendation approaches could revitalize the business, but requires significant investment.

**Comparable Valuations**: At typical SaaS multiples for small bootstrapped businesses (3-5x ARR), this is likely a small business transaction, not a venture investment.

---

## 11. Recommendation and Next Steps

**Recommendation**: Pass -- Not a Venture Investment

Directed Edge is a functioning, durable small business that has not scaled into a venture-backed company over 15 years. The competitive landscape has intensified, and there are no visible catalysts for a step-change in growth. The company may be valuable as an acquisition target for a strategic buyer, but does not meet the criteria for a venture investment.

---

## 10 Questions for Founders

1. **Revenue**: What is the current ARR and number of active paying merchants? What is the monthly revenue trend over the past 3 years?

2. **Growth Rate**: What has been the annual growth rate in recommendations served and in revenue over the past 5 years?

3. **Competitive Response**: How has the business been affected by Shopify releasing native recommendation features? What is the churn rate among existing customers?

4. **AI Integration**: Has the team explored incorporating LLM or deep learning approaches to modernize the recommendation engine? What would the roadmap look like?

5. **Customer Concentration**: What is the distribution of recommendations across merchants? Is there meaningful concentration with a small number of high-volume stores?

6. **Beyond Shopify**: Has the REST API been used by merchants on platforms other than Shopify? What is the split of revenue between Shopify and non-Shopify customers?

7. **Team Plans**: Is there an intention to grow the team? What would the business look like with additional engineering and marketing resources?

8. **Profitability**: Is the business currently profitable? What is the monthly burn rate and cash position?

9. **Exit Options**: Has the founder considered a strategic sale or merger with a larger Shopify app ecosystem company? What would an ideal outcome look like?

10. **AI Threat**: How is the team thinking about AI-native recommendation systems that can generate personalized recommendations from product descriptions without historical data?
