# Attain — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** San Francisco, CA | **Category:** Marketplace, Supply Chain, B2B, Food Tech
**Team:** 5 (Aamir Hudda - CEO; Joseph Yeh - CTO) | **Founded:** 2022 | **Website:** joinattain.com
**Data Confidence:** Medium — YC profile is detailed; crawled site reached only a login page, indicating product is behind an authenticated portal with no public-facing product content.

---

## Industry Reality and Underlying Pain

The convenience store sector in the United States is deeply fragmented and operationally intensive, fundamentally underserved by technology. Unlike large grocery chains that operate centralized procurement through sophisticated ERP systems and negotiated supplier contracts, independent convenience store owners run a multi-supplier procurement operation manually every single week. Attain's own description cites the average store owner working with 10-15 different suppliers per week. Each supplier relationship requires its own ordering cadence, minimum order quantities, payment terms, and often in-person or phone-based ordering through a sales representative who may or may not show up on schedule.

The pain compounds in several dimensions. First is the sheer time cost: spending hours each week coordinating with wholesalers, visiting cash-and-carry warehouses, or waiting for sales reps who may not even show up. A small business owner running a 24-hour convenience store already has constrained time; procurement should not be consuming a meaningful portion of their operational bandwidth. Second is the opacity of pricing. Wholesale pricing for convenience store goods is notoriously opaque — the same product can be priced differently across distributors, with volume discounts and promotional pricing locked inside sales rep relationships that are not transparently communicated. Store owners often lack the information to arbitrage between suppliers. Third is the inventory shortage problem: when a supplier runs out of a popular item, the store owner either discovers this at the point of ordering or receives short shipments without advance warning. Without visibility across multiple suppliers, finding an alternative source is a manual scramble that can mean a week-long stockout on a high-velocity SKU.

The geographic dimension matters here. In cities with large concentrations of independent convenience stores — particularly ethnic grocery-convenience hybrid formats in underserved neighborhoods — owners are often immigrant entrepreneurs who may face language barriers with sales reps and lack the network relationships that lead to better pricing or priority access during shortages. The operational burden is highest precisely where resources to manage it are most constrained.

## Why This Problem Deserves a Company Now

The enabling conditions for a marketplace aggregation play in convenience store procurement come from two directions. On the demand side, the COVID-19 pandemic accelerated the expectation among small business owners that digital tools should exist for their ordering workflows. The restaurant sector already saw this with platforms like Choco and Pepper attacking the restaurant-to-distributor ordering layer. Convenience stores are the logical adjacent vertical: similar fragmentation, similar multi-supplier relationships, similar appetite for a better digital experience.

On the supply side, distributors and wholesalers have increasingly recognized that their own sales force model is economically stressed. Maintaining sales representatives who call on independent stores is expensive per unit of revenue. A platform that aggregates order flow from many stores reduces the cost of sales for the distributor while theoretically improving fill rates and customer retention. The incentive alignment between the platform and the supply side is genuine, which matters for marketplace liquidity.

The timing in 2022 also coincided with supply chain disruptions that made inventory sourcing genuinely painful. Stores with single-supplier dependencies experienced stockouts, making the value of a platform that shows availability across multiple distributors more visible than in normal market conditions. Smartphone penetration among small business owners had also reached a level where managing procurement through a mobile app was no longer a stretch.

## What Customers Did Before

Before Attain, convenience store owners managed procurement through direct relationships with distributor sales reps, personal trips to cash-and-carry wholesale warehouses, phone and WhatsApp-based orders placed directly with small local distributors, and informal peer networks with other store owners to share leads on product availability. Sales reps provide a relationship-based service but their coverage is limited to their employer's catalog, and they have strong incentives to push margin-favorable products rather than what the store owner actually needs. There is no consolidated view of pricing across suppliers, and comparison shopping requires calling multiple representatives manually.

The pre-product cost is not just time. Carrying excess safety stock to avoid stockouts ties up working capital in a business where margins are typically 20-30% on the best categories. Stockouts on high-velocity items directly translate to lost revenue on walk-in customers who may not return. For thin-margin convenience retail, this is a meaningful financial hit that is invisible in the operator's P&L unless they are actively measuring lost sales.

## Product Mechanics

Based on available data, Attain operates as a web and mobile application through which store owners can browse and order inventory from multiple suppliers through a single interface. The app aggregates inventory availability and pricing across a network of connected suppliers and wholesalers. Store owners log into the Attain platform (the crawled site reached an authenticated login at app.joinattain.com), browse needed SKUs, compare availability and pricing across suppliers, and place consolidated orders. The platform routes orders to the appropriate suppliers for fulfillment.

The specific mechanics of supplier integration — whether through direct API connections, EDI, or manual catalog management — are not disclosed in public materials. Given the early stage of the company and the generally low technical sophistication of regional distributors, it is likely (inference) that early supplier onboarding required manual catalog management on the supplier side, with API connectivity coming as the platform matured. The product discovery feature referenced in their YC description suggests the platform also surfaces new SKUs that stores in similar demographics tend to carry, potentially acting as a merchandising intelligence layer on top of raw procurement functionality.

## Key Wedge and Differentiation

Attain's key wedge is the aggregation of supply across multiple distributors into a single ordering interface — essentially a one-stop shop for convenience store procurement. The value proposition requires building both sides of a marketplace simultaneously: enough suppliers on the platform to give store owners meaningful choice, and enough store order volume to give suppliers a reason to integrate and honor platform pricing. This two-sided problem is solvable at the city level, which is likely how the company approached initial market penetration.

The moat, if it develops, comes from data. As order history accumulates across many stores, Attain can provide increasingly intelligent inventory recommendations — predicting when to reorder, suggesting quantities based on local demand patterns, and flagging when a supplier's price is out of line with market rates. That data layer is defensible in a way that a pure UI advantage is not. The specificity of the convenience store vertical — SKU catalog, ordering frequency, regulatory product categories like tobacco and lottery — also creates natural stickiness that a generic B2B procurement platform cannot easily replicate.

## Customer Profile

The buyer and user are the same person in most cases: the store owner-operator. For chains of independent stores under a single ownership structure, there may be a purchasing manager role, but the typical Attain customer is an individual who owns and operates one to three convenience stores. The decision to adopt the platform is a sole-proprietor decision, driven by frustration with existing ordering workflows. Evaluation is likely short — a demo or free trial that proves the time savings is probably sufficient to convert. Word of mouth through owner networks (ethnic business associations, neighborhood store clusters) is likely a meaningful acquisition channel, given the tight communities around independent convenience store ownership in urban markets.

## Business Model and Pricing

Attain's revenue model is not disclosed on its public website. The most likely structure (inference) for a marketplace in this vertical is a combination of supplier-side commission on order value (a take rate) and potentially a SaaS subscription fee from store owners for platform access. Marketplace take rates in B2B food distribution typically run 2-5% of GMV. Alternatively, Attain may charge suppliers a platform listing or integration fee and keep the service free for store owners to maximize supply-side adoption. Without access to pricing pages or investor materials, the specific model cannot be confirmed.

## Competitive Landscape

Attain operates in a space that has attracted several venture-backed competitors in adjacent verticals but no direct convenience-store-specific incumbents at the time of founding. The closest analogs are Choco (restaurant supply ordering, Europe-focused) and Pepper (restaurant procurement, US). In the convenience store space specifically, traditional distributor-owned software from McLane, Core-Mark, and Eby-Brown provides a partial solution, but these are single-supplier portals, not aggregators. The national distributors have every incentive to keep stores on proprietary portals rather than aggregate marketplaces that introduce price competition. B2B procurement platforms like Faire or Shopify B2B operate in adjacent spaces but are focused on branded goods and boutique retail rather than the consumables-heavy convenience store category.

## Expansion Path

The natural expansion from a multi-supplier ordering platform for convenience stores runs in three directions. First, geographic expansion: launching city by city, building the supplier network and store base in each market. Second, adjacent store types: the same fragmented multi-supplier procurement problem exists for small grocery stores, ethnic supermarkets, dollar stores, and bodegas. Third, financial services: once Attain has visibility into order flow and supplier relationships, offering working capital financing, payment terms, or inventory insurance becomes a natural product extension. Store owners with limited access to traditional banking are underserved by capital markets, and a platform with real transactional data is better positioned than a bank to underwrite those businesses. This embedded finance path is well-validated by other B2B marketplace companies and would substantially increase Attain's revenue per customer.

## What Is Missing from Public Data

The crawled website only reached an authenticated login screen, which means there is no public product information, pricing, or feature detail available. Key unknowns include: actual customer count and GMV processed to date, the specific supplier network size and geographic coverage, whether the company has raised beyond the YC batch, and the precise revenue model. It is also unclear whether Attain has pursued any distribution partnerships with specific regional distributors or convenience store associations.

## Founder Interview Questions

1. How many active stores are currently ordering through Attain each month, and what is the average monthly GMV per store?
2. How do you onboard a new supplier onto the platform — is it API-based, EDI, or manual catalog entry, and what is the typical integration timeline?
3. What has been the primary acquisition channel for store owners — direct sales, word of mouth, or distributor referrals?
4. Have any of the large national distributors (McLane, Core-Mark, Eby-Brown) actively resisted or attempted to compete with Attain's aggregation model?
5. What percentage of store owners who try the platform are still active after 90 days, and what is the primary churn reason for those who leave?
6. How do you handle situations where the same SKU is available from multiple distributors at materially different prices — do you surface this comparison transparently to store owners?
7. What is your take rate or revenue model per transaction, and how does it differ between supplier types?
8. Are you seeing any interest from larger multi-store convenience chains, or is the sweet spot firmly in single-store independent owner-operators?
9. What is the roadmap for financial services products like working capital or payment terms for store owners?
10. Given that you are a team of five, what are the one or two things that would unlock the ability to expand to a new city, and what is preventing that expansion today?
