# Investment Memo: Recurrency
**ERP Automation Platform for Distributors | YC S20 | San Francisco**

---

## 1. Industry Reality and Underlying Pain

Distribution is the invisible backbone of the U.S. economy - a multi-trillion dollar industry that moves goods between manufacturers and end customers across thousands of product categories and supply chain configurations. Industrial distributors, HVAC distributors, electrical distributors, food service distributors, janitorial and sanitation distributors, and hundreds of other distribution verticals collectively process trillions of dollars in annual transactions.

Despite this scale, distribution operations are characterized by a profound technology deficit. The ERP systems that run distributors - Epicor, Prophet 21, SAP Business One, NetSuite, Infor, Microsoft Dynamics - are largely unchanged in their core architecture from the 1990s. They are designed to record what happened, not to help operations staff make better decisions in real time. Their interfaces are notoriously slow (many ERP users wait 10-30 seconds for screen refreshes), their search and navigation is unintuitive, and the workflow automation capabilities are either nonexistent or require expensive customization.

The result is that distribution operations run largely on human judgment applied to incomplete information, executed through slow software. Inside sales reps spend their days managing reactive order taking rather than proactively selling. Purchasing managers review replenishment needs line by line in spreadsheets exported from the ERP. Pricing decisions are made on outdated price books without awareness of real-time market conditions, inventory positions, or customer-specific margin targets. Demand forecasting is a spreadsheet exercise performed by the most experienced buyer in the warehouse, largely based on intuition and historical eyeballing.

The cost of this inefficiency compounds at scale. A missed upsell on an order is not noticed. A stockout on a high-velocity item means a lost sale and potentially a lost customer. A slow-moving SKU that was over-ordered ties up working capital for months. An inside sales team running blind closes a fraction of the revenue it could.

---

## 2. Why This Problem Deserves a Company Now

The distribution ERP market has a specific structural characteristic that creates the opportunity: the installed base is enormous, deeply embedded, and completely resistant to rip-and-replace. Replacing an ERP at a $200M distributor is a 2-3 year, $5-10M project with high failure rates and massive operational disruption. Almost no distributor will do it willingly. But not replacing it means continuing to operate on software that was designed before smartphones existed.

This creates a structural gap: the need for automation and intelligence in distribution operations is acute, but the path to satisfying that need cannot require displacing the existing ERP. Any solution must layer on top of the system of record, read and write to it, and deliver value without requiring the customer to change how their core systems work.

AI and machine learning capabilities have matured to the point where demand forecasting, intelligent sales recommendations, and dynamic pricing can be delivered with meaningful accuracy on the structured transactional data that ERPs already contain. ERPs are actually rich in exactly the data that ML models need: years of order history, customer purchasing patterns, seasonal demand signals, supplier lead time variability, and margin data. The data exists; the intelligence layer to act on it was missing.

The third enabling factor is deployment time. Recurrency claims production deployment in as little as one day - a radical reduction from the months required to implement traditional ERP add-on modules. This is only possible because the product does not change the ERP; it reads from it and writes back through existing APIs or database connections.

---

## 3. What Customers Did Before

Distribution operations teams managed critical planning and sales decisions through a combination of:

**Manual spreadsheet forecasting**: The most experienced buyer or purchasing manager would export order history from the ERP, build custom Excel models with seasonal adjustment factors, and create replenishment plans. This process consumed enormous time, was locked in one person's head, and was immediately stale on publication.

**ERP-native reorder points**: Most ERP systems support simple min/max reorder points. These are set manually (once, by someone, years ago) and remain static regardless of demand variability, seasonal patterns, or supplier lead time changes. The result is systematic stockouts on high-velocity items and overstocking on slow movers.

**Inside sales running blind**: Sales reps in distribution typically work on inbound orders from regular customers. Without a recommendation engine, they have no visibility into what a customer usually buys but did not order this week, what complementary products are frequently purchased together, or which customers are showing declining order frequency that signals churn risk. They take the order and move on.

**Static price books**: Pricing in distribution is notoriously manual. Price books are updated quarterly or annually. Margin visibility is available only after the fact through reports. Sales reps who want to negotiate often have no real-time visibility into the margin impact of a discount.

**Reactive inventory management**: When a stockout occurs, it is discovered by a customer calling in to place an order that cannot be fulfilled. Emergency procurement at spot prices follows. The pattern repeats indefinitely because the underlying forecasting did not improve.

---

## 4. Product Mechanics

Recurrency is positioned as an ERP automation platform that layers on top of the customer's existing ERP without replacing it. The key product capabilities include:

**Demand Forecasting and Inventory Planning**: Machine learning models trained on the customer's historical order data, supplier lead times, and seasonal patterns generate forward-looking demand forecasts at the item-location-time level. These forecasts drive automated replenishment recommendations that purchasing managers review and approve. The goal is to move from reviewing every item every week to reviewing only the exceptions.

**Intelligent Sales Recommendations**: Inside sales reps see recommended products for each customer based on purchasing history, what similar customers buy, and what the specific customer is likely to need based on pattern analysis. This converts reactive order-taking into a proactive sales assist without requiring sales reps to develop expertise in thousands of SKUs.

**Dynamic Pricing**: Real-time margin visibility and price optimization at the point of sale. Reps see margin impact as they quote, and pricing rules can be dynamically adjusted based on inventory levels, customer segment, and competitive conditions.

**Mission Control Dashboard**: A unified operational view of the distribution business - inventory health, purchasing alerts, sales opportunities, and performance metrics - in a fast, modern interface that contrasts sharply with the slow, legacy ERP screens.

**Full ERP integration**: Recurrency integrates directly with the customer's legacy ERP as the system of record. Orders, inventory adjustments, and pricing updates flow back to the ERP. The customer does not change how the ERP works - they add intelligence on top.

The positioning has evolved: the current website emphasizes AI-Powered Inventory Management and specifically inventory intelligence - stop stockouts, free up cash, review only what matters. This suggests the inventory planning and forecasting capability is the primary value driver.

---

## 5. Key Wedge and Differentiation

The core wedge is **ERP overlay without displacement** - delivering the intelligence that modern ERP systems cannot provide without requiring customers to change their system of record. This dramatically lowers the sales barrier (no 3-year IT project, no operational risk), shortens the sales cycle, and enables deployment measured in days rather than months.

The one-day deployment claim is a significant differentiator in enterprise software, where implementation timelines typically stretch into quarters. If accurate, it enables a land-and-expand motion: get a single module live quickly, prove value on a narrow use case, then expand to additional modules.

The focus on the distribution vertical rather than horizontal ERP automation is itself a differentiation strategy. Distribution has specific characteristics - high SKU counts, complex pricing structures, seasonal demand patterns, supplier lead time variability - that generic demand forecasting tools do not handle well. Vertical-specific modeling assumptions, pre-built integrations with distribution ERPs (Epicor, P21), and domain expertise in distribution workflows create compounding advantages over horizontal competitors.

The $22M Series A (February 2023) from institutional investors signals that the company has demonstrated meaningful revenue and customer traction at the point of institutional validation.

---

## 6. Customer Profile

**Primary buyer**: Operations-focused executives at mid-market wholesale distributors. Titles include VP of Operations, VP of Purchasing, Director of Supply Chain, and CEO/CFO at smaller distributors where these functions roll up to the top.

**Secondary buyer**: Inside sales leadership (VP of Sales, Sales Manager) interested in the sales recommendation and dynamic pricing capabilities.

**Company characteristics**: Distributors with $20M-$500M in annual revenue, 2-20 physical locations, 5,000-100,000 active SKUs, and legacy ERPs (Epicor, Prophet 21, NetSuite, Infor) that are entrenched and not being replaced. Industries include industrial supplies, HVAC, electrical, plumbing, food service, janitorial/sanitation, building materials.

**Why this profile**: These companies are large enough to have complex inventory and pricing challenges that create material dollar value from automation, but small enough to move quickly. Their IT budgets are not large enough to afford enterprise ERP consulting engagements that could theoretically address the same problems, but they have P&L accountability for inventory shrink and stockout costs that make the business case for Recurrency straightforward.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but based on the positioning and comparable vertical SaaS companies:

- **SaaS subscription model**: Annual contracts priced by module, likely with a base platform fee plus per-user or per-location components.
- **Expected ACV range**: Given the mid-market distributor profile and operational criticality, ACVs likely range from $30K-$200K depending on company size, number of locations, and modules deployed.
- **Implementation and professional services**: The one-day deployment claim is aspirational for simple integrations; more complex ERP environments likely require implementation services.
- **Expansion revenue**: Starting with inventory planning and expanding to sales recommendations and dynamic pricing creates natural land-and-expand dynamics within each customer.

**Series A context**: A $22M Series A in February 2023 from a 50-person team suggests the company was post-product-market-fit with meaningful ARR at the time of the raise. Based on typical Series A economics, ARR at time of raise was likely in the $3M-$10M range.

---

## 8. Competitive Landscape

**Legacy ERP vendors** (Epicor, Prophet 21, NetSuite, Infor): The existing system of record. They are adding AI features incrementally but these are typically bolted on and lack the depth of purpose-built solutions.

**Blue Yonder / Kinaxis / o9 Solutions**: Enterprise-grade supply chain planning platforms. Excellent products but designed for Fortune 500 companies with seven-figure software budgets and dedicated IT teams. Not competitive in the mid-market distributor segment.

**Streamline / Netstock / EazyStock**: ERP inventory optimization add-ons focused on distribution. Direct competitors in the forecasting and replenishment space. More narrowly focused than Recurrency's full-platform ambition.

**Salesforce / HubSpot**: CRM platforms that could theoretically be extended to handle distribution-specific sales recommendations, but are not built for the ERP-integrated, SKU-specific workflow of distribution inside sales.

**Custom analytics**: Larger distributors may hire data teams to build internal forecasting and recommendation tools. This is expensive, slow, and typically produces results that are inferior to purpose-built ML in production.

Recurrency's primary competitive risk is from ERP vendors who add meaningful AI capabilities to their core products. If Epicor or Prophet 21 ships a credible demand forecasting module, the overlay model becomes less compelling. The counterargument is that ERP vendors have been adding analytics modules for decades without solving the underlying problem.

---

## 9. Expansion Path

**Vertical depth within distribution**: Each distribution sub-vertical (HVAC, electrical, food service, industrial) has specific characteristics - regulatory requirements, demand seasonality, product complexity, customer concentration - that create opportunities for vertical-specific product features.

**Geographic expansion**: Distribution is a domestic-first market in most countries, but the mid-market distributor problem is global. Expansion to Canada, the UK, Australia, and Western Europe represents large addressable markets with similar ERP landscapes.

**Additional ERP integrations**: Each new ERP integration expands the addressable market. The company's S20 batch vintage and current 50-person team suggest the integration library is already reasonably broad.

**Platform expansion**: As AI capabilities mature, the platform could expand from inventory and sales automation to broader operational automation - supplier relationship management, logistics optimization, customer churn prediction, and financial forecasting. Each expansion increases the revenue per customer and the switching cost.

**Marketplace model**: With deep integrations to distribution ERPs and a customer base of mid-market distributors, Recurrency could become a platform through which vertical-specific SaaS applications are discovered and deployed - similar to Salesforce AppExchange but built specifically for distribution.

---

## 10. What Is Missing from Public Data

- **ARR and growth rate**: No public revenue figures. The $22M Series A in 2023 is the last public financing event; the current revenue and growth rate are unknown.
- **Customer count and logo disclosure**: No named customers disclosed in public materials. For a company at Series A with a 50-person team, the customer base could range from 20 to 200+ depending on ACV and GTM motion.
- **ERP coverage**: Which specific ERP systems does Recurrency integrate with today, and how broad is the coverage? The integration breadth determines the accessible market.
- **Competitive win rates**: The distribution ERP add-on space is becoming more crowded. How does Recurrency perform in competitive evaluations against Netstock, Streamline, or ERP-native modules?
- **Churn and expansion metrics**: NRR is the critical metric for a SaaS platform with land-and-expand dynamics. Not disclosed.
- **Post-Series A milestones**: The Series A was in February 2023. What has been accomplished in the 2+ years since, and is there a Series B in process or planned?
- **One-day deployment claim verification**: The "as little as one day" deployment claim is extraordinary for ERP integration. What percentage of actual deployments achieve this, and what is the median implementation timeline?

---

## 11. Founder Interview Questions

1. It has been over two years since the $22M Series A. Can you share the ARR at the time of the raise and where you are today? What has been the growth trajectory, and are you planning a Series B?

2. The "one day to production" deployment claim is striking for an ERP integration product. What percentage of actual customer implementations go live within a week, and what is the median implementation timeline in practice?

3. Which ERP systems does Recurrency integrate with today, and which has the largest installed base in your customer pipeline? Are there ERPs you have deliberately chosen not to integrate with?

4. The inventory management positioning on the current website is narrower than the original ERP automation platform framing. Has the product strategy narrowed to lead with inventory intelligence, and if so, what drove that focus?

5. Demand forecasting in distribution is not a new concept - why have Netstock, EazyStock, and Streamline not solved this problem already, and what specifically does Recurrency do that they cannot?

6. ERP vendors (Epicor, Prophet 21) are adding AI capabilities to their core products. How do you think about the risk that your primary moat - deep ERP integration and distribution-specific ML - is built on platforms whose vendors could foreclose you by shipping competing features?

7. What does your ideal customer profile look like in practice - what revenue size, ERP system, and number of locations characterize your best customers, and what are the leading indicators that a prospect will be a successful deployment?

8. What is your NRR today, and what are the primary expansion levers - do customers expand by adding locations, additional modules (sales recommendations, dynamic pricing), or by upgrading based on usage volume?

9. Distribution is a highly relationship-driven industry where trust and references matter enormously. What is your customer acquisition channel mix - direct outbound, channel partners, ERP vendor partnerships, or inbound - and which has proven most cost-effective?

10. If you could add one capability to the platform that you do not have today, what would it be, and why is it not already built?
