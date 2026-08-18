# Investment Memo: Manifold Freight

**Batch:** W24 | **Stage:** Seed ($1.9M raised) | **Team:** 2 founders, 5 total | **Location:** Seattle, WA
**Website:** https://www.manifoldfreight.com/ | **Category:** Freight Logistics / AI Automation

---

## 1. Industry Reality and Underlying Pain

The spot freight market in the United States is a $100 billion-plus industry characterized by extreme fragmentation, time-sensitive pricing, and manual operational processes that have not fundamentally changed since the internet arrived. Spot freight -- loads that are tendered and awarded outside of long-term contract agreements -- requires carriers and brokers to monitor multiple shipper portals simultaneously, respond to load opportunities faster than competitors, and price each load accurately against current market conditions, lane history, and capacity availability.

The operational reality for most freight brokers and carriers is that a team of dispatch and pricing staff manually monitors a set of shipper portals throughout the day, quoting on loads they see, missing loads they do not. The volume problem is acute: a midsize freight broker might have 15-20 active shipper portals, each posting loads continuously throughout the business day and into evenings. No human team can be simultaneously present across all portals with the attention quality required to price and bid competitively. Manifold estimates that the average broker misses 274 loads per day -- not because of poor strategy but because of a fundamental human bandwidth constraint.

Email RFQs compound the problem. A significant portion of spot load opportunities arrive via email from shipper procurement teams, not through portals. These emails land in an inbox that may contain hundreds of other messages, get read late or not at all, and require the same manual extraction and quoting process as portal loads. The arbitrage opportunity -- missed loads that competitors win not because they priced better but because they responded faster -- is enormous.

---

## 2. Why This Problem Deserves a Company Now

The timing is right for three interconnected reasons.

First, LLM-based email parsing has crossed the accuracy threshold required for commercial deployment in freight email workflows. Manifold's AI can read a freight email, determine whether it is a spot opportunity, and extract load details from any format -- body prose, embedded tables, images, attachments -- with sufficient accuracy to be commercially useful. This was not feasible with rule-based parsing or earlier ML approaches given the format diversity of freight emails.

Second, the spot freight market experienced significant volatility in 2022-2024, which intensified the competitive pressure on margin management. When rates are tight, the difference between winning a load at a good margin and missing it or taking it at a bad margin is the difference between a good quarter and a bad one. This volatility increased broker and carrier appetite for technology that improves win rates and margin discipline simultaneously.

Third, the founding team has direct domain credibility that removes the cold-start problem in freight technology sales. Both Oliver Jones (CEO) and Andrew Huff (CTO) spent years at Convoy, the digital freight brokerage, in engineering leadership roles. They built the internal automation tools that Convoy used to process over 10,000 weekly shipments. They understand the freight data model, the shipper portal ecosystem, the margin dynamics, and the operational workflows at a level that typical enterprise software founders do not.

---

## 3. What Customers Did Before

**Manual portal monitoring.** Pricing teams logged into each shipper portal individually, checked for new loads, and quoted manually. The team's coverage was limited by headcount and working hours. Loads posted outside business hours or across too many portals simultaneously were missed.

**Internal portal aggregation tools.** Some larger brokers and carriers built or purchased internal tools that aggregate portal loads into a single view. These exist but are typically limited to portals and do not handle email RFQs, lack automated bidding capability, and do not provide the pricing intelligence layer.

**Convoy-style internal automation.** The operational model Manifold's founders built at Convoy -- automated monitoring, systematic pricing, volume operations -- was available only to Convoy and similar well-funded digital freight brokerages. The technology advantage was proprietary. Manifold is productizing that advantage for the broader market.

**Hiring more pricing staff.** The most common response to missing loads was adding headcount. This scales poorly: each additional headcount monitors a fixed number of additional portals, the marginal cost is high, and there is an upper bound on how many concurrent portals any individual can effectively monitor.

---

## 4. Product Mechanics

Manifold is a freight operations platform with three integrated components: load aggregation, pricing tools, and automation.

**Spot Bidding (Manual and Automated):** A unified dashboard that pulls load opportunities from every connected shipper portal and email inbox in real time. Manual bidding tools allow the pricing team to quote faster and with better market data than portal-by-portal workflows. Auto-bid rules submit quotes 24/7 against the customer's pricing rules once those rules are configured and validated.

**Email RFQ handling:** Manifold connects to the customer's email inbox. Every incoming email is evaluated by a first AI layer for spot opportunity detection. If identified as a spot load, a second AI layer extracts all load details from any format -- body, tables, images, attachments. The load surfaces in the Manifold queue alongside portal loads. Responses go out from the customer's own email address, and the full thread remains intact in the customer's inbox.

**Tender Acceptance Automation:** For contracted freight, Manifold applies margin and lane rules to automatically accept profitable tenders and reject money-losing ones. Rejected tenders can be automatically routed to spot where rates are higher. Driver ETA updates are sent to customers automatically.

**RFP and Contract Pricing:** When customers bid on long-term freight contracts, Manifold uses bid history and lane performance data to generate rate recommendations and profitability models, enabling data-driven contract bidding.

**Console (internal AI assistant):** Natural language interface for the pricing team to query lane performance, get pricing recommendations grounded in actual bid history, adjust rules, and draft RFP responses.

**Manny (customer-facing AI):** An AI that negotiates spot loads with shippers on the broker's behalf, sends proactive driver ETA updates, and handles routine customer inquiries autonomously.

The product follows a three-phase adoption model: start with manual bidding tools to build lane history and confidence, configure pricing rules based on that history, then enable automated quoting to scale volume.

---

## 5. Key Wedge and Differentiation

The initial wedge is comprehensiveness: Manifold covers every portal and every email inbox simultaneously, something no human team can do. The value proposition is not "quote faster on loads you already see" but "see every load that is available and quote on all of them." This is a step change in coverage rather than a marginal improvement.

The differentiation compounds through data network effects. Every bid submitted through Manifold -- win or loss -- feeds the pricing intelligence layer. A broker using Manifold for six months has a structured dataset of lane performance, win rates by rate point, and market rate trends that no competitor operating manually can match. This data advantage improves pricing accuracy over time and makes the platform more valuable the longer it is used.

The three-phase adoption model is also a meaningful differentiator. By starting with manual bidding tools that the pricing team immediately values ("customers consistently rate as their favorite feature"), Manifold avoids the black-box resistance that pricing automation typically encounters. Teams build trust in the system before handing it autonomy.

The founders' Convoy background is operationally differentiated. They have personally built and operated the type of automation Manifold sells, which gives them credibility with buyer-side operators and the ability to design the product around how freight pricing teams actually work rather than how an outsider assumes they work.

---

## 6. Customer Profile

**Freight brokers:** Companies that connect shippers with carriers, earning a margin on the difference. Manifold helps brokers cover more shipper portals, quote on more loads, and price more accurately. The value proposition is directly revenue-additive: more loads quoted equals more loads won equals more gross profit.

**Truckload carriers:** Companies that own trucks and haul freight. Carriers use Manifold to find and bid on spot loads that fill empty capacity, directly reducing empty miles (deadhead) and improving revenue per truck per day.

**Asset-based brokers:** Companies that both broker freight and operate their own trucks, combining elements of both use cases above.

The ideal customer size appears to be mid-market: large enough to have multiple active shipper portals and an email inbox with meaningful RFQ volume, but small enough that manual operations are genuinely constraining. Early-stage very small carriers (single trucks) are too small; large enterprise brokers may have already built internal tooling.

Customer names from the website imagery include Stonearch Logistics, Artur Express, Fleetline, Premier 1, Tanager, EOS Trucking, and Sage Freight -- indicating the current customer base is in the small-to-midsize freight company range.

---

## 7. Business Model and Pricing

Manifold raises $1.9M in seed financing (reported May 2024, GeekWire) and had $5,100 in monthly revenue at launch in early 2024. Specific pricing is not publicly listed on the website.

The likely pricing model for this type of freight operations software is per-seat or per-company SaaS, potentially with usage-based components tied to load volume or portal connections. Given the direct revenue impact (more loads quoted and won), pricing anchored to a percentage of revenue uplift or a flat platform fee with a clear ROI calculator would be consistent with the ROI calculator tool available on the website.

The 21-day onboarding guarantee ("in the product, using it, and getting value within 21 days of kickoff") signals that the company is committed to demonstrating value quickly, which supports the use of ROI-based pricing conversations rather than feature-based.

---

## 8. Competitive Landscape

**DAT Solutions and Truckstop.com:** Load boards that aggregate spot freight opportunities. These provide visibility into available loads but are not bidding and automation platforms -- they show you loads, they do not automatically quote on them. They are complements to Manifold in the short term but could extend their platforms.

**Echo Global Logistics technology platform:** Large broker's internal tooling. Not commercially available.

**Greenscreens.ai:** An AI-based freight rate prediction tool. Focuses on pricing intelligence rather than the comprehensive load aggregation and automation that Manifold offers. Potentially complementary.

**McLeod Software and TMW:** Legacy TMS (transportation management systems) that have some bidding and portal integration capabilities but are not designed for automated spot bidding. These are infrastructure that Manifold integrates alongside rather than replaces.

**Loadsmart and Transplace (Uber Freight):** Digital freight brokerages that have built internal automation. These are competitive to Manifold's customers (they have the technology advantage Manifold is selling) but are not direct software competitors.

**Turvo, project44:** Freight visibility and collaboration platforms focused on in-transit tracking rather than load acquisition and pricing.

The spot bidding automation space for brokers and carriers specifically is relatively uncrowded. Manifold's timing appears to be early in the market formation.

---

## 9. Expansion Path

**Product depth within the spot bidding workflow:** The current platform covers manual bidding, automated bidding, email RFQs, and tender acceptance. Near-term expansions include full autonomous email negotiation (Manny, currently in selective rollout) and RFP tools for contract bidding season.

**Customer segment expansion:** Moving up-market from small-midsize carriers and brokers toward mid-large brokers that have higher load volumes and therefore higher ROI potential from automation. This likely requires enhanced enterprise features (audit logs, team permissions, API access).

**Data product:** As Manifold accumulates bid data across a customer network, it builds a view of spot market rate trends and win rates that has standalone value as a market intelligence product -- similar to what DAT Data or Truckstop provide but based on actual bid outcomes rather than posted rates.

**International freight:** The US spot freight market is the obvious initial focus, but cross-border freight (US-Mexico, US-Canada) and European road freight have analogous problems. This is a medium-term expansion opportunity.

**Manny expansion:** The customer-facing AI that autonomously negotiates with shippers is in early rollout. Full deployment of autonomous outbound negotiation would meaningfully increase the average revenue per customer by enabling 24/7 negotiation capacity.

---

## 10. What Is Missing from Public Data

Current MRR and ARR post-launch are not disclosed; the $5,100 MRR at launch figure is from early 2024 and the current revenue trajectory is unknown. Customer count is not disclosed. The pricing model is not listed publicly, making it difficult to model revenue potential per customer. Specific portal integrations -- which of the 18+ portals mentioned in the website are fully automated versus requiring manual interaction -- are not detailed. Churn data and net revenue retention are not available. The composition of the team beyond the two founders (the company has 5 employees) is not described. Andrew Huff's specific role at Convoy (engineering manager is mentioned) and the nature of the automation he built there -- which is the primary technical credibility claim -- would benefit from more detail.

---

## 11. Founder Interview Questions

1. What is your current MRR and customer count, and what does the revenue growth curve look like from the $5,100 MRR at your initial launch through today?

2. The website shows 18 shipper portals in the "loads missed" illustration -- how many of these portals do you support with full automation today versus partial automation or read-only aggregation, and what is the roadmap for expanding portal coverage?

3. The three-phase adoption model (manual to rules to automated) is pedagogically sound, but how long does the typical customer take to progress from phase one to phase three, and what percentage of your current customer base has actually enabled automated quoting?

4. Manny, the customer-facing AI for autonomous negotiation, is described as in selective rollout -- how is it performing in terms of win rate and margin compared to manual negotiation, and what has prevented full deployment?

5. You both came from Convoy, which went bankrupt in 2023 despite significant technology investment -- what lessons from Convoy's failure have most directly shaped how you are building Manifold's business model and go-to-market?

6. The ROI calculator implies a specific revenue uplift per customer -- what is the average measured lift in load win rate that customers see after deploying Manifold, and how does that vary between the manual bidding phase and the automated bidding phase?

7. Portal integrations require ongoing maintenance as shippers change their portal interfaces -- what does your technical infrastructure look like for maintaining portal scraping stability, and how significant is this maintenance burden relative to your engineering capacity?

8. The spot freight market is cyclical -- in a soft market with excess capacity and depressed rates, how does Manifold's value proposition change, and have you already seen a market cycle test of customer retention through a soft period?

9. The $1.9M seed round gives you limited runway for a B2B SaaS company with an enterprise sales motion -- what is your path to the next financing event, what are the specific milestones investors expect, and do you have line of sight to those milestones on current trajectory?

10. Wex, Echo, and the large TMS vendors have existing relationships with your target customers and distribution advantages -- what is your go-to-market strategy for acquiring new customers, and what has been your most effective customer acquisition channel so far?
