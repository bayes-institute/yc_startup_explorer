# BeGo — VC Analyst Investment Memo

**YC Batch:** W20 | **Location:** San Francisco, CA | **Category:** Digital Freight Brokerage / AI Logistics / Mexico-US Cross-Border
**Team:** 65 (Jasiel Cardenas, CEO; Ivan Cardenas, CTO — brothers) | **Founded:** 2019 | **Website:** http://www.bego.ai
**Data Confidence:** Low-Medium — YC profile provides the core business description and founding team background; no website content was crawled, no revenue or customer data is publicly available. The W20 batch and 65-person team size suggest meaningful traction exists.

---

## Industry Reality and Underlying Pain

Freight trucking between the United States and Mexico is one of the most operationally complex and inefficient trade corridors in North America. Surface freight between the two countries represents over $800 billion in annual trade value, with trucks carrying approximately 70% of all US-Mexico trade by value. The US-Mexico land freight corridor is uniquely complex: trucks crossing the border encounter dual regulatory regimes, customs clearance on both sides, carrier authority requirements that differ between countries (US and Mexican carriers cannot operate freely on both sides of the border — most shipments require transloading or drayage at the border), and a highly fragmented carrier base that includes hundreds of small trucking operators on the Mexican side who lack the technology infrastructure common among US carriers.

The specific inefficiency BeGo targets — empty miles, dead-heading, and empty return trips — is endemic to freight markets where demand is geographically asymmetric and truckers cannot easily find backhaul freight to fill their return trip. In US-Mexico trucking this is particularly acute: northbound cargo from Mexico (manufactured goods, produce) and southbound cargo to Mexico (raw materials, finished goods) may not match in volume or timing at any given border crossing. The result is that roughly 40% of trucks on the corridor travel with empty trailers at some point in their journey, according to BeGo's own description. This is economically wasteful for truckers (who earn nothing on empty miles while incurring fuel and driver costs), environmentally damaging (unnecessary emissions), and a systemic capacity inefficiency that constrains trade volumes.

Traditional freight brokerage in this corridor relied on phone calls, WhatsApp messages, and personal relationships between freight brokers and carrier dispatchers. A shipper needing to move goods from Mexico City to Dallas would contact a broker, who would work their network of trucking contacts to find available capacity, negotiate rates by phone, coordinate handoffs at the border, and manage the documentation flow manually. This process is slow (days to book a shipment that should take hours), opaque (no real-time visibility into truck locations or delivery status), and inefficient at matching supply and demand across the full corridor.

## Why This Problem Deserves a Company Now

The timing for a digital freight brokerage in the US-Mexico corridor has been accelerating since 2019 (BeGo's founding year) and has been dramatically accelerated by nearshoring. As US companies restructure supply chains away from China following 2018 tariffs and COVID-era disruptions, Mexico has become the primary beneficiary: manufacturing investment in northern Mexican states has grown significantly, and Mexico surpassed China as the US's largest trading partner in 2023. The freight volume on the US-Mexico corridor is growing substantially faster than infrastructure and carrier capacity can accommodate organically, creating demand for intelligent load matching to squeeze more throughput from existing capacity.

The ML opportunity is real: routing optimization, demand forecasting by origin-destination pair, dynamic pricing, and backhaul matching are all tractable machine learning problems given sufficient transaction volume. The two founders are credibly positioned — Jasiel brings 10+ years of direct industry experience (the domain knowledge to understand what matches are valuable and what relationships matter), while Ivan's background as a Tesla engineer means genuine ML and product competence. The 65-person team suggests the company has been executing for several years since the 2020 YC batch.

The banking-as-a-service industry tag in the YC profile is also interesting — it suggests BeGo may have expanded into freight financing, which is a natural adjacent product in a market where carriers are often small operators with cash flow constraints waiting 30–90 days for freight payment.

## What Customers Did Before

Shippers in the US-Mexico corridor historically used traditional freight brokers: firms like Echo Global Logistics, XPO Logistics, or regional Mexico-US specialists that maintained carrier networks through personal relationships. These brokers charged 15–25% margins on freight transactions and provided limited visibility into shipment status. For smaller shippers, the alternative was direct relationships with a handful of trusted carriers, which limited access to capacity during peak periods and provided no pricing leverage.

Carriers — particularly the small Mexican trucking operators who make up most of the carrier base — had even less access to systematic load matching. A truck completing a southbound delivery might spend a day or more working the phone with broker contacts trying to find northbound freight rather than driving empty. Freight exchanges like DAT and Truckstop.com exist in the US market but have limited coverage of Mexican carriers and Mexico-origin freight.

## Product Mechanics

BeGo operates as a digital freight marketplace with ML-driven load matching, focused on the US-Mexico cross-border corridor. The platform connects shippers with verified trucking capacity on both sides of the border, handling the matching, booking, and visibility layer that traditional brokers provide manually. The ML components — reducing empty returns, deadheads, and optimizing backhaul matching — represent the technical differentiation: a system that can predict which loads are likely to appear at specific border crossings at specific times allows the platform to pre-position carrier capacity rather than reactively matching supply and demand after a load is tendered.

The banking-as-a-service tag suggests BeGo has added freight financing capabilities — either offering carriers early payment on receivables (factoring, which is common in freight) or providing credit to shippers for freight costs. This is a natural expansion for a freight marketplace with transaction data: BeGo can underwrite carrier creditworthiness based on transaction history in ways that a bank without logistics data cannot.

The 65-person team at a freight startup of this age suggests significant operational headcount: freight operations require human account managers handling exceptions, carrier relationships, and cross-border documentation, even with strong ML tooling. This is consistent with digital freight brokerages like Convoy (which also had hundreds of employees) that combine technology with operations.

## Key Wedge and Differentiation

BeGo's differentiation in the US-Mexico corridor is the combination of domain expertise (Jasiel's 10+ years in the industry) and ML capability (Ivan's engineering background) applied to a corridor that traditional US digital freight brokerages have underserved. Convoy, Transfix, and Uber Freight all optimized for US domestic trucking and have had limited penetration in cross-border Mexico traffic because the regulatory complexity, carrier base fragmentation, and customs documentation requirements are genuinely different problems that require specialized solutions.

The corridor specificity is both the moat and the constraint: BeGo builds deep expertise and carrier relationships in a specific geographic market that is growing fast and poorly served by US incumbents, while remaining exposed to any larger player that decides to invest in Mexico cross-border capabilities.

## Customer Profile

BeGo serves two sides of the marketplace. On the shipper side, the target customer is a company moving goods between Mexico and the US — manufacturers with facilities in Mexico shipping finished goods north, importers sourcing from Mexican suppliers, and US distributors shipping southbound. Company sizes range from mid-market importers to enterprise shippers. On the carrier side, the customers are trucking companies and independent operators — primarily smaller Mexican carriers who lack sophisticated load matching access.

The buyer on the shipper side is a logistics manager or supply chain director who controls freight spend and can evaluate BeGo against traditional brokers on price, reliability, and visibility. For smaller shippers, the decision maker is often the owner-operator directly.

## Business Model and Pricing

Digital freight brokerages generate revenue on the spread between what shippers pay and what carriers receive — a take rate typically in the 10–20% range of gross freight value. With scale and data advantage, the best digital brokerages earn take rates at lower percentages by reducing broker overhead while maintaining margin through pricing optimization.

The banking-as-a-service component suggests additional revenue from carrier financing (factoring fees, interest income) which is a recurring, high-margin revenue stream layered on top of the transaction take rate.

## Competitive Landscape

BeGo competes with traditional cross-border freight brokers (large regional players with established carrier networks), US digital freight brokerages attempting to expand cross-border (Convoy acquired before fully penetrating the market; Transfix has had limited Mexico presence), and Mexican digital freight startups (Flete, Nuvocargo — which is also YC-backed) serving similar corridors. The most direct competitor in the YC portfolio context is Nuvocargo, which also targets US-Mexico freight digital brokerage.

The 65-person team and 6-year operating history suggest BeGo has established meaningful carrier and shipper relationships that newer entrants would find difficult to replicate quickly.

## Expansion Path

The natural expansion from load matching is into the full freight management stack: real-time tracking and visibility (GPS integration with carrier fleets), customs documentation automation (a major pain point in cross-border trade), and deeper freight financing. Geographic expansion from the US-Mexico corridor to US-Canada or intra-Mexico trucking markets would leverage the platform and carrier relationship infrastructure.

The ML capabilities built for load matching can be extended to freight rate prediction, demand forecasting for shippers planning shipments, and carrier performance scoring that improves placement quality over time.

## What Is Missing from Public Data

Revenue, GMV (gross freight value), and customer count are not publicly disclosed. The specific ML capabilities and their performance relative to traditional load matching are not documented. The banking-as-a-service product details — whether this is factoring, credit lines, or something else — are not described publicly. The company has no significant press coverage in recent years, making it difficult to assess current growth trajectory. No funding rounds beyond the YC batch are disclosed.

## Founder Interview Questions

1. What is your current monthly GMV and take rate, and how has the business scaled since the W20 batch?

2. You describe using ML to reduce empty returns — what is the specific model output, how does it differ from a traditional load board, and what measurable reduction in empty miles have you achieved for carriers on your platform?

3. The banking-as-a-service industry tag suggests you've added financial products — what specific financial services do you offer, to whom, and what percentage of revenue comes from financing versus freight brokerage?

4. Nuvocargo (also YC-backed) targets similar US-Mexico freight digital brokerage — how do you differentiate from them in practice, and where do you specifically win or lose competitive evaluations?

5. With 65 people, you have significant headcount — what is the operational versus engineering breakdown, and what is the operational cost per transaction that technology improvements are aimed at reducing?

6. US nearshoring from Mexico has been a macro tailwind — how much of your growth in the past 24 months is attributable to nearshoring trade volume growth versus market share gains?

7. Cross-border trucking involves dual regulatory regimes, transloading at the border, and complex customs documentation — which of these complexity layers have you automated, and which still require significant human intervention?

8. What is your carrier acquisition strategy — how do you bring Mexican carriers onto the platform, and what do you offer them beyond load matching that retains them on BeGo versus traditional brokers?

9. What is your unit economics profile — contribution margin per load at current scale, and what does the path to profitability look like?

10. You have been operating since 2019 — what have you learned about the Mexico-US freight market that is not obvious from the outside, and what assumptions you started with have been proven wrong?
