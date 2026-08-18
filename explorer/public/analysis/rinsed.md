# Investment Memo: Rinsed

**Batch:** YC Winter 2021 (W21)
**Stage:** Series B (growth stage)
**Founded:** 2019
**Team Size:** 80
**Location:** New York City, NY
**Website:** rinsed.com
**Tagline:** Software to run car washes moving to a monthly subscription model
**Funding:** $12M Series A (May 2022), $20M Series B (April 2023)

---

## 1. Industry Reality and Underlying Pain

The U.S. car wash industry underwent a structural transformation in the 2010s and accelerated rapidly through the early 2020s: the shift from single-transaction washes to unlimited monthly membership programs. What was once a commodity service -- pay $10, get a wash -- became a recurring revenue business modeled after gym memberships and streaming services. Chains like Mister Car Wash, Magnolia Car Wash, and hundreds of regional operators discovered that locking in a customer at $20-$30 per month produced dramatically higher lifetime value, more predictable revenue, and better asset utilization than transactional pricing.

This model shift exposed a critical infrastructure gap. Car wash operators inherited Point of Sale (POS) systems -- DRB, Sonny's, NCS, Unitec -- that were designed to process single transactions, not manage recurring subscription relationships. These POS systems could charge a monthly fee, but they offered no tools for reducing churn, re-engaging lapsed members, understanding customer behavior, or selling upgrades online. The operators were running a subscription business on transactional software.

The result: high churn rates driven by failed credit card payments (passive churn) and lack of engagement (active churn), no visibility into which members were churning and why, no ability to run targeted promotions to members at risk of canceling, and no digital storefront for selling memberships online without requiring a physical visit. The gap between what the operators needed and what their existing software provided was the size of a CRM.

---

## 2. Why This Problem Deserves a Company Now

**The subscription car wash model has achieved mass adoption.** By 2021-2023, unlimited membership programs had become the dominant revenue model for professional car wash chains. This was not a trend to bet on -- it had already happened. The market needed software infrastructure to support a model already in production, which de-risked the timing thesis for Rinsed.

**The car wash industry was undergoing rapid consolidation.** Private equity capital flooded into car wash chains starting around 2019, creating multi-location operators who needed standardized, scalable software. Individual operators with 20+ locations cannot manage member relationships manually. The consolidation created urgency for a unified CRM that could work across sites and POS systems.

**General-purpose CRMs do not solve this problem.** Salesforce, HubSpot, and similar platforms have no native car wash POS integration. Building the integration, configuring subscription-specific workflows, and training a car wash operator on a generic enterprise CRM is not a workable solution for a regional chain whose core competency is washing cars.

---

## 3. What Customers Did Before

Before Rinsed, car wash operators managing subscription programs had few good options:

- Manual tracking of membership status in spreadsheets alongside POS exports
- Relying on the POS vendor's native reporting, limited to transaction data without behavioral segmentation
- Generic email marketing tools (Mailchimp, Constant Contact) that were not connected to the POS and required manual list exports
- No proactive churn detection -- operators discovered a member had churned only after the monthly charge failed
- No ability to sell memberships digitally; new members had to sign up in person at the wash
- Customer service for billing issues handled manually by site staff with limited visibility into account history

El Car Wash, a featured customer that grew from 7 to 20+ locations in South Florida, is representative: rapid location growth without subscription management infrastructure is operationally unsustainable and leaves significant revenue on the table through unmanaged churn.

---

## 4. Product Mechanics

Rinsed is a vertical CRM built specifically for car wash subscription businesses, with native integration into the major car wash POS systems:

**POS Integration Layer:** Rinsed connects directly to the operator's existing POS (DRB, Sonny's, NCS, and others) as a data source, ingesting transaction history, membership status, billing events, and visit frequency without requiring operators to replace their existing point of sale infrastructure.

**Membership Growth Tools:** An online storefront and digital enrollment flow allowing operators to sell memberships on their website without requiring an in-person visit -- a critical capability for reducing friction in new member acquisition.

**Churn Reduction Automation:** Automated workflows that detect at-risk signals (declining visit frequency, failed payment attempts) and trigger personalized email and SMS outreach before the member cancels. Proactive churn prevention rather than reactive win-back.

**Customer Communication:** Automated email and text messaging campaigns segmented by membership tier, visit behavior, location, and lifecycle stage. All driven by POS-sourced data without manual list management.

**Reporting and Analytics:** Multi-location dashboards giving operators visibility into membership counts, churn rates, revenue per member, and location-level performance across their portfolio.

The key architectural insight is that Rinsed does not replace the POS -- it augments it. This reduces implementation risk and sales friction dramatically: operators keep the system they know and add a layer of CRM capability on top.

---

## 5. Key Wedge and Differentiation

The wedge is POS integration specificity. Rinsed built the connectors to DRB, Sonny's, NCS, and other car wash POS systems that no general-purpose CRM vendor has built. This integration is not trivial -- car wash POS systems are legacy infrastructure with proprietary data models, and building reliable bi-directional sync requires sustained engineering investment and vendor cooperation.

This creates a two-sided moat: the integrations are difficult for generic CRM vendors to replicate without dedicated investment in a niche market they do not serve, and the deep workflow familiarity with car wash operations makes Rinsed's product more useful than a configured generic CRM would be even if the integrations existed.

The brand reputation in a relationship-driven industry (car wash multi-site operators are a relatively small community that talks to each other) acts as a compounding distribution advantage. El Car Wash's endorsement -- "Rinsed has been instrumental as El Car Wash has grown from 7 to 20+ locations" -- is the kind of social proof that drives inbound at trade shows and industry events.

---

## 6. Customer Profile

**Primary customer:** Multi-location car wash operators (typically 5-50+ locations) running unlimited membership programs. The economic buyer is typically the owner or COO of the operating company, often backed by private equity with an explicit target for membership revenue growth.

**Secondary customer:** Single-location operators with ambitions to grow a membership base who want professional-grade tools from the start.

The car wash industry in the U.S. includes approximately 60,000 car washes, of which a growing proportion are express exterior conveyor washes running membership programs -- the segment Rinsed targets. The express conveyor segment is estimated at roughly 15,000-20,000 locations and growing rapidly through new builds and conversions. Multi-location chain operators represent a smaller but more concentrated and higher-ACV customer segment.

---

## 7. Business Model and Pricing

Rinsed operates on a SaaS subscription model, though specific pricing tiers are not publicly disclosed. Given the team size of 80 and the $32M raised across two funding rounds, the company is at meaningful scale. Inferred pricing likely falls in the range of $300-$1,000+ per month per location, with multi-location discounts and potentially usage-based components tied to membership volume.

Revenue model advantages: high retention (switching a CRM is painful; migrating customer history and retraining staff is a genuine barrier), natural expansion revenue as customers add locations, and upsell opportunities as the product adds capabilities (loyalty programs, review management, advanced analytics).

The $20M Series B in April 2023 suggests the company had demonstrated strong product-market fit and was deploying capital into sales and marketing expansion to capture market share before the industry further consolidates.

---

## 8. Competitive Landscape

**Car wash POS vendors (DRB, Sonny's, NCS):** The most natural adjacent competitor. POS vendors have begun adding basic CRM functionality, but their core competency is transaction processing rather than membership lifecycle management. Rinsed's position is that it can be more sophisticated on CRM than any POS vendor will invest to be, while integrating with whatever POS the operator prefers. The risk is that DRB or Sonny's builds a good enough CRM natively and bundles it with the POS contract.

**Generic CRM and marketing automation (HubSpot, Klaviyo, ActiveCampaign):** Technically capable but require significant configuration and lack native POS integration. Not a practical choice for most car wash operators.

**Mister Car Wash and large chains (in-house):** The very largest chains (Mister Car Wash with 400+ locations) likely have in-house or custom software. But they are not Rinsed's target -- regional chains of 5-50 locations are.

**Other vertical SaaS for automotive services (Tekion, DealerSocket):** Focused on automotive dealership workflows, not car washes. Different vertical.

The main risk is POS vendor bundling. If DRB (now Vontier / Driivz after acquisitions) decides the CRM is a feature rather than a product and bundles it at low marginal cost with a POS contract renewal, Rinsed faces significant displacement risk.

---

## 9. Expansion Path

**Geographic expansion:** The unlimited membership model is proliferating in Europe and Australia. Rinsed's playbook could transfer to international car wash operators with multi-location membership programs and POS system fragmentation.

**Expansion to adjacent vehicle care verticals:** The recurring membership model is spreading into oil change chains (Jiffy Lube), tire and wheel services, and automotive detailing. The CRM requirements are analogous, and Rinsed's expertise in vehicle service subscription management is transferable with new POS integrations.

**Loyalty and rewards platform:** Adding a native loyalty program layer would increase member engagement and deepen the platform's value. Points programs, visit milestones, referral rewards, and tier upgrades are all natural extensions of the existing CRM data model.

**AI-driven personalization:** Using visit frequency, wash type, and payment behavior data to personalize messaging, predict churn with greater accuracy, and recommend optimal membership tier for each customer is a natural AI layer on top of the existing data infrastructure.

**Marketplace / supplier connectivity:** Connecting operators to chemical suppliers, equipment vendors, and financing providers through the platform could create a marketplace revenue layer alongside SaaS.

---

## 10. What Is Missing from Public Data

- ARR and revenue growth rate are not disclosed; given the $32M raised and 80-person team, ARR is likely in the $10M-$30M range but this is speculative
- Customer count and average ACV are not public -- it is unclear whether Rinsed has 50 or 500 paying operators
- Churn metrics for Rinsed's own customer base (operator-level retention) are not available
- The depth of POS integrations -- specifically which POS systems are fully integrated versus partially supported -- is not detailed publicly
- Whether Rinsed has begun to expand beyond car washes into adjacent vehicle service categories is not indicated
- Competitive response from DRB or other POS vendors to Rinsed's growth is not tracked publicly
- Unit economics (CAC, LTV, payback period) at the current scale are unknown

---

## 11. Founder Interview Questions

1. Car wash POS vendors -- particularly DRB, which has significant market share -- have made acquisitions and are building software stacks around their hardware. What is your current relationship with DRB, and what happens to Rinsed if DRB bundles a CRM into its standard contract?

2. You raised a $20M Series B in April 2023. What are the key milestones you committed to investors, and where does the business stand against those milestones today?

3. The unlimited membership model is the core use case -- but not every car wash operator has converted to subscriptions. What proportion of your prospects are still transactional, and what is your strategy for selling to or waiting for them?

4. Walk me through the typical sales cycle: who is the buyer, how do they find you, what does the decision process look like, how long from first contact to signed contract, and what is the average ACV?

5. Operator-level churn -- how often do you lose a paying customer and why? What is the leading indicator that a customer is at risk of leaving?

6. El Car Wash grew from 7 to 20+ locations while using Rinsed. How does your revenue model capture that expansion -- do you charge per location, per member, or on a flat enterprise basis?

7. The team is 80 people. What is the split between product/engineering, sales, customer success, and operations? Where are you investing the next tranche of capital?

8. International expansion: are any of your existing customers operating internationally, and have you had inbound from non-U.S. operators?

9. AI capabilities are increasingly expected from vertical SaaS. What AI-native features are in your product roadmap, and is any capability live today beyond basic automation?

10. Given that you are now a Series B company with significant scale, what does the path to profitability or a liquidity event look like? Are you optimizing for growth or cash flow efficiency in the current environment?
