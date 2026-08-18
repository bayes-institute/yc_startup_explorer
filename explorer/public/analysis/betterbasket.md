# BetterBasket — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** Retail AI / Grocery Pricing / Analytics / B2B SaaS
**Team:** 5 (Leon Zhang, CEO; Vagelis Viskadouros, CTO) | **Founded:** 2023 | **Website:** http://www.betterbasket.com
**Data Confidence:** Medium — website describes product clearly (Athena AI agent for grocery pricing); YC launch and news coverage (FMI Midwinter 2026, NRF 2026) confirms market presence; no customer count, ARR, or detailed pricing publicly available.

---

## Industry Reality and Underlying Pain

Grocery retail pricing is one of the most operationally complex optimization problems in consumer commerce. A mid-sized regional grocery chain carries 20,000–50,000 SKUs across multiple store formats, and each SKU needs a price that simultaneously achieves revenue targets, maintains competitive positioning against local and national competitors, clears perishable inventory before spoilage, manages category-level margin targets set by category managers and buyers, and complies with regulations around promotional pricing and loss leaders. Add to this the reality that grocery is a high-frequency, comparison-sensitive category: consumers notice when their favorite cereal or milk goes up by 10 cents, compare prices between chains, and switch based on price perception as much as actual price differences.

The structural problem is that grocery pricing has historically been managed by human category managers using a combination of intuition, competitive pricing data pulled from third-party services (like Nielsen or IRI), and spreadsheet-based analysis. A category manager responsible for, say, dairy products at a regional chain might review competitive prices weekly, manually adjust a subset of high-visibility SKUs, and make promotion decisions for the upcoming circular based on trade spending from CPG brands. This process captures a fraction of the pricing opportunities available and is systematically late: by the time a human has analyzed competitive data, built a recommendation, sought approval, and pushed prices to the POS system, the market conditions may have already shifted.

The grocery competitive environment has also intensified dramatically. Amazon's acquisition of Whole Foods in 2017 and the subsequent rollout of Amazon Prime grocery benefits created algorithmic pricing pressure that traditional grocers cannot match with manual processes. Walmart's and Kroger's advanced data science teams give large chains analytical capability that mid-market regional grocers lack. DoorDash, Instacart, and Gopuff have made price comparison instantaneous and cross-retailer. The result is that the regional and independent grocery operators — who constitute the majority of grocery retail by store count — are at a structural analytical disadvantage relative to the large nationals.

## Why This Problem Deserves a Company Now

The timing is driven by AI becoming capable of handling the specific combination of data types, constraints, and decision complexity that grocery pricing requires. Rule-based pricing engines have existed for years — tools that automatically apply margin floors, competitive match rules, or promotional pricing calculations — but they are configuration-heavy, require manual rule maintenance, and cannot reason about the full context of a pricing decision (competitive environment, promotional calendar, inventory position, elasticity by demographic). Large language models combined with structured data analytics can now operate as genuine pricing reasoning agents: interpreting pricing data, explaining tradeoffs, generating recommendations, and executing changes across large SKU sets with natural language interfaces.

Leon Zhang's background at Uber Eats and PIMCO — combining marketplace pricing and quantitative finance — gives BetterBasket credibility in algorithmic pricing. Vagelis Viskadouros's data science background from Uber Eats provides the ML expertise. The team's shared experience at a marketplace that did dynamic pricing at scale (Uber Eats prices delivery fees based on surge, distance, restaurant demand) translates directly to grocery dynamic pricing.

The appearances at FMI Midwinter 2026 (the Food Marketing Institute's annual conference, a major gathering of grocery industry executives) and NRF 2026 (the National Retail Federation's flagship retail technology show) indicate that BetterBasket has established enough market presence to be featured at the industry's most prominent forums after only two years — a strong signal of product traction and market validation.

## What Customers Did Before

Before AI pricing agents, grocery retailers managed pricing through a combination of third-party competitive intelligence tools and manual category management workflows. The dominant competitive intelligence providers — Proagrica, Wiser, Intelligence Node, and Profitero — aggregate competitor prices from web scraping and provide dashboards showing competitive position. These tools tell the category manager where prices stand relative to competitors but do not generate recommendations or execute changes.

Category managers used this competitive data alongside their proprietary POS (point-of-sale) sales data, promotional planning tools, and trade spending databases to make manual pricing decisions. The typical workflow involved weekly category reviews, periodic competitive price matching on top sellers, and monthly promotional planning cycles coordinated with CPG brand trade spend commitments. The process was skilled and difficult to replace but fundamentally limited in scale: a category manager could make meaningful pricing decisions across perhaps 500–1,000 SKUs in their category per week; their category might contain 5,000–10,000 SKUs.

The consequence was systematic under-optimization: prices on long-tail SKUs were rarely reviewed, competitive mismatches on secondary items went unaddressed, and promotion optimization was constrained by analyst bandwidth rather than data signals.

## Product Mechanics

BetterBasket's product centers on Athena, an AI agent for grocery pricing teams. Based on the website, Athena accepts natural language queries ("Which of my dairy items are priced above market?"), analyzes the relevant pricing and competitive data, explains the reasoning, projects the revenue or margin impact of potential changes, and executes price changes across thousands of SKUs in the retailer's POS system. The agent interface eliminates the need to build Excel models or run separate analytical queries — a category manager can ask Athena a question and receive a recommendation with supporting analysis, then approve the change with a single action.

The core data inputs are: the retailer's own POS sales data, competitive pricing data (from web scraping or syndicated sources), inventory levels (to flag SKUs with excess stock that should be cleared via promotion), promotional calendars (to prevent conflicts between promoted and competitive prices), and margin targets by category. The output is price recommendations with impact projections, price change execution to the POS system, and reporting on the outcomes of price changes against baseline.

The "agentic" framing — Athena acts autonomously rather than just surfacing dashboards — is the key product positioning distinction from traditional pricing analytics tools. A passive dashboard requires a human to interpret and act; an active agent interprets, recommends, and can execute, reducing the human judgment burden to approvals rather than analysis.

## Key Wedge and Differentiation

BetterBasket's primary differentiation is the natural language interface to pricing operations — the ability to ask a pricing question in plain English and receive a reasoned answer with an executable recommendation. This collapses the gap between analytical capability and operational execution that has historically required a data science team to bridge. A regional grocery chain with one category manager per department but no dedicated data science function gains analytical capability that was previously only available to retailers with 50-person analytics teams.

The projected impact display — showing revenue and margin effects of price changes before they are executed — is a critical trust-building feature for grocery buyers who are accountable for margin performance. A tool that says "change this price and you'll earn an estimated $47,000 more this month" is more likely to be acted on than one that says "this item is priced above market."

## Customer Profile

BetterBasket's target customer is a grocery retailer with significant SKU complexity and without the in-house analytical resources of national chains. Regional grocery chains (20–200 stores), independent grocery operators (co-ops, specialty grocers, ethnic food retailers), and wholesale club operators are the core ICP. Company size ranges from mid-market ($100M–$1B annual revenue) to enterprise ($1B+ revenue but below the scale of Kroger or Walmart where proprietary analytics teams are already built).

The buyer is the VP of Merchandising, Director of Category Management, or the CFO who controls pricing strategy and margin targets. The user is the category manager who interacts with Athena daily to make pricing decisions. In a typical regional grocery chain, both the buyer and user may be the same person — a department head who owns both strategy and execution.

## Business Model and Pricing

BetterBasket is a B2B SaaS company with subscription pricing, likely based on gross merchandising value (GMV) managed on the platform or the number of SKUs under management. (Inference — no pricing is publicly disclosed.) Retail pricing analytics companies in comparable categories price between 0.01%–0.1% of GMV annually; for a chain with $500M in annual grocery sales, this would imply $50,000–$500,000 per year in software spend. The ROI case is made on margin improvement: if BetterBasket's pricing optimization improves gross margin by 0.5 percentage points on a $500M chain, that's $2.5M in additional gross profit — a clear positive ROI on any software pricing in the market range.

The FMI and NRF presences suggest enterprise-scale conversations are happening, and the company is positioning itself as a strategic partner rather than a point tool.

## Competitive Landscape

The grocery pricing software market is segmented between legacy analytics vendors and AI-native challengers. Legacy vendors include Revionics (now Aptos), Danavation (digital shelf labels and pricing), and Nielsen/NielsenIQ's pricing advisory services — established but not AI-native in their core pricing intelligence. Mid-market competitors include Wiser Solutions, Profitero, and Intelligence Node, which provide competitive intelligence but not AI-driven recommendation and execution. AI-native challengers include Pricemoov (European, similar agentic pricing for retail), Sympraxis, and Crisp (which focuses more on CPG analytics than retailer pricing).

The specific grocery focus — as opposed to general retail pricing — is a deliberate niche choice that allows BetterBasket to build grocery-specific features (perishable inventory dynamics, private label positioning, promotional funding from CPG trade deals) that general retail pricing tools handle poorly.

## Expansion Path

The natural expansion from grocery pricing is into adjacent retail pricing optimization: drug stores (similar SKU complexity, strong private label economics), convenience stores (high-velocity, perishable-heavy assortments), and specialty food retail. Geographically, the EU grocery market — fragmented, regional chain–dominated, with strong private label competition — represents a significant expansion opportunity.

Product expansion within grocery could include: promotional planning optimization (extending Athena's scope from everyday pricing to promotional pricing decisions), private label pricing strategy (where margins are highest and brand equity decisions are most complex), and category profitability analytics (going beyond individual SKU pricing to category contribution analysis that supports buyer negotiations with CPG brands).

## What Is Missing from Public Data

Revenue and customer count are not disclosed. The specific technical integration with POS systems — which POS vendors are supported, how long integration takes, and what data is required — is not described publicly. The performance results from existing customers (margin improvement, revenue lift) are not published. The competitive win rate against established pricing analytics vendors like Revionics is not known. The FMI and NRF appearances suggest significant customer conversations but not necessarily closed contracts.

## Founder Interview Questions

1. How many grocery retail customers are currently live on BetterBasket, and what is your current ARR?

2. The FMI Midwinter 2026 and NRF 2026 appearances suggest high-level engagement with grocery executives — are these translating into enterprise contracts, and what does a typical sales cycle look like from first contact to production deployment?

3. Grocery POS system integration is the technical foundation of any pricing tool — which POS systems do you currently integrate with, and how long does a typical integration take for a new customer?

4. Athena's ability to "push price changes across thousands of SKUs" requires write access to the retailer's pricing systems — how do customers feel about granting an AI agent permission to change prices, and how do you handle the guardrails and approval workflows?

5. What is the typical margin improvement or revenue lift that BetterBasket delivers in the first 90 days of deployment, and do you have signed customer case studies that quantify this?

6. Your backgrounds are at Uber Eats and PIMCO — dynamic marketplace pricing and quantitative finance. What specific lessons from those domains have informed BetterBasket's pricing methodology, and where have the grocery analogies broken down?

7. Revionics (now Aptos) has been the dominant grocery pricing optimization vendor for over a decade — in competitive evaluations, where specifically does BetterBasket win, and what is the profile of a customer who chooses you over Revionics?

8. How does Athena handle the trade spending dynamics of grocery pricing — CPG brands fund promotional discounts, which affects which items can be price-reduced and when — and does the system model this as an input?

9. What is the pricing model — percentage of GMV, per-store subscription, or per-SKU managed — and what is the average contract value for a regional grocery chain customer?

10. Grocery retailers are notoriously relationship-driven and slow-moving in technology adoption — what is your primary customer acquisition channel, and how did the FMI and NRF appearances affect your pipeline?
