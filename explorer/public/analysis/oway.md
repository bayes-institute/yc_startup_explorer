# Investment Memo: Oway

**Batch:** S24 | **Status:** Active | **Team:** 16 | **Location:** San Francisco, CA
**Website:** https://www.shipoway.com | **Industries:** Supply Chain, AI, Infrastructure, B2B, API
**Funding:** $4M seed (August 2025, per TechCrunch) | **YC Partner:** Jared Friedman

---

## 1. Industry Reality and Underlying Pain

American freight is a study in deliberate inefficiency. Every year, roughly half of all truck space in the United States moves empty or underloaded. Carriers haul goods from origin to destination and then deadhead -- drive empty -- back. The economics of this waste are staggering: the US freight market is approximately $800 billion annually, meaning hundreds of billions of dollars of transport capacity is generated, burned on fuel and driver hours, and delivered as zero value.

The specific segment Oway targets is LTL (Less Than Truckload): shipments of 1 to 12 pallets that do not fill a full trailer. Traditional LTL is structurally expensive because carriers build hub-and-spoke networks -- freight is consolidated at regional terminals, transferred multiple times across the country, and delivered through a reverse hub-and-spoke to destination. Every terminal touch adds cost, time, and damage risk. The average LTL shipment changes hands 3-5 times. Damage rates in LTL are 5-10x higher than full truckload. Transit times are longer and less predictable.

The incumbents -- Old Dominion, XPO, FedEx Freight, ABF Freight, Estes -- have built their businesses around this terminal network model. It is capital intensive, operationally complex, and delivers a mediocre product at high cost because the alternative -- direct freight delivery -- has historically been impossible to coordinate at scale. No mechanism existed to match a shipper needing to move 3 pallets from Chicago to Atlanta with a truck already going from Chicago to Atlanta with available space.

---

## 2. Why This Problem Deserves a Company Now

The enabling conditions for Oway's model have only recently converged:

**ELD (Electronic Logging Device) mandates:** The FMCSA's ELD mandate (fully enforced from 2019) means every commercial truck operating in the US now transmits real-time GPS and hours-of-service data. For the first time in history, there is a live, comprehensive, machine-readable signal of where every truck is, where it is going, and whether it has available capacity. This is the foundational data layer Oway's model requires.

**API-first logistics ecosystem:** Modern TMS (Transportation Management Systems), ERP integrations, and logistics APIs have matured to the point where freight matching, quoting, and booking can be automated programmatically. Oway's Shipper API and Carrier API are building on infrastructure that simply did not exist at production quality a decade ago.

**AI for route optimization:** The multi-stop routing problem -- determining which trucks to offer which shipments, at what price, with what delivery window impact -- is computationally complex. Modern AI and optimization algorithms can solve it at scale and speed that legacy dispatch software cannot.

**Gig-economy trust infrastructure:** Insurance, identity verification, payment rails, and real-time tracking that make the platform operationally viable are now commodity infrastructure, not bespoke build-outs.

The $4M seed round in August 2025, TechCrunch and FreightWaves coverage, and YC Demo Day recognition (one of nine standout companies) validate that the market sees the timing as right.

---

## 3. What Customers Did Before

Shippers with LTL freight had limited options:

**Traditional LTL carriers (Old Dominion, XPO, FedEx Freight):** Terminal-to-terminal multi-touch networks. High cost (typically $200-$800 per pallet depending on lanes and weight), high damage rates (5-10x FTL), longer transit times (2-5 days for regional, longer for cross-country), and unpredictable scheduling. Minimum charges apply; classification disputes and reclassifications add hidden costs.

**Freight brokers (Uber Freight, Convoy, Echo Global):** Brokers aggregate carriers and negotiate rates. They improve price but not the fundamental structural problem: most brokered LTL still moves through terminal networks. Brokers take 10-20% margins on transactions that are already expensive.

**Partial truckload (volume LTL):** For larger shipments (8-12 pallets), shippers sometimes negotiate directly with carriers for partial loads. This is manual, relationship-dependent, and non-repeatable.

**Consolidation services (3PLs):** Third-party logistics providers aggregate multiple shippers' freight into consolidated shipments. Adds handling, extends transit times, requires volume commitments.

None of these options addressed the fundamental inefficiency: matching freight to already-moving trucks in real time, bypassing terminal networks entirely. Shippers accepted the status quo because no better product existed at scale.

---

## 4. Product Mechanics

Oway operates a two-sided marketplace with an AI matching and routing engine:

**Shipper side:** Businesses submit LTL freight (1-12 pallets) through Oway's website or API. Oway provides same-day quotes, same-day pickups at no extra charge, and guarantees no backcharges or reclassifications (a major pain point with traditional LTL). Promised savings: up to 50% reduction in annual freight spend. No contracts required.

The Shipper API supports: quote requests and retrieval, shipment creation/confirmation/cancellation, real-time tracking by order number, document retrieval (BOL, delivery documents), appointment management and proof of delivery, and itemized invoicing.

**Carrier side:** Carriers (trucking companies) register their fleets on Oway's free platform ("Juno"). They connect their ELD systems (Samsara, Motive, Geotab, Garmin, Omnitracs, Rand McNally, J.J. Keller, BigRoad, Gorilla Safety, and 249+ more via Terminal integration). Oway's multi-stop algorithm identifies when a carrier's truck has available capacity on a headhaul or backhaul, and offers matching freight shipments. Carriers can accept or reject offers with no minimum pickups and no hidden fees. Promised economics: up to 30% more revenue per lane.

The Carrier API supports: offer listing/acceptance/rejection, bundle management (multiple shipments grouped for efficiency), shipment lifecycle (pickup confirmation, GPS tracking, exception reporting, delivery confirmation), document management (POD, signatures), and lane/coverage data submission.

**The intelligence layer:** Every shipment adds data to Oway's live model of freight capacity, pricing, routes, facilities, and industrial efficiency. This positions each transaction as both a revenue event and a training event for a growing proprietary dataset.

---

## 5. Key Wedge and Differentiation

Oway's core wedge is direct-haul LTL: moving freight on trucks already traveling in the right direction, bypassing terminal networks entirely. This creates three simultaneous advantages over traditional LTL:

**Cost:** Eliminating terminal handling removes the cost of multiple consolidation/deconsolidation cycles. Direct delivery reduces the number of parties who need to be paid. Up to 50% savings claimed -- even a 20-30% savings would be a compelling economic case.

**Damage reduction:** Every terminal touch is a damage event. Direct haul with 1-2 handling events versus 3-5 in traditional LTL means dramatically lower damage rates. Damage cost is a major hidden expense in LTL that shippers systematically underestimate.

**Transit time:** Direct routing is faster than terminal-to-terminal hub-and-spoke for medium-distance lanes. Same-day pickup is a genuine differentiator that legacy carriers cannot match structurally.

The ELD integration network is a genuine technical moat. Integrating with 250+ ELD providers through Terminal is a non-trivial engineering effort; Oway has done this work and it creates a real-time carrier visibility layer that competitors would need to rebuild. Carriers who have already connected their fleets to Juno have low switching costs but positive incentives to stay (more offers = more revenue).

The API-first architecture positions Oway as infrastructure rather than a marketplace. Shippers who integrate Oway's API into their TMS or ERP system treat Oway as a freight rail -- low friction, high stickiness. This is the "programmable infrastructure" framing in the company description: building the equivalent of Stripe for freight execution.

---

## 6. Customer Profile

**Shippers:** Small to mid-market businesses with regular LTL freight needs -- consumer goods brands, food and beverage companies, e-commerce operations, industrial suppliers, distributors. The Vybes case study (a beverage brand) suggests initial traction with consumer packaged goods. The 1-12 pallet range targets businesses too small for FTL but large enough to ship regularly. Key qualifier: shippers who are already dissatisfied with traditional LTL cost, damage rates, or transit time unpredictability.

**Carriers:** Established trucking companies (some incorporated since the 1920s, per the website) with regular freight lanes who have available capacity on existing routes. These are not independent owner-operators chasing gig work -- they are fleets with established headhaul commitments looking to monetize backhaul and empty space. This distinction matters: these are more reliable, professional operators than a pure gig driver pool.

**API customers / Platform partners:** Software platforms (TMS vendors, 3PL software, e-commerce platforms) that can integrate Oway's API to offer freight booking as a native feature. This is a B2B2B motion that multiplies distribution without proportional sales effort.

The two-sided nature of the marketplace means customer acquisition on one side enables acquisition on the other. The company's 16-person team suggests an early-stage marketplace still in the process of achieving density on both sides across geographic lanes.

---

## 7. Business Model and Pricing

Oway's business model is a freight marketplace with per-shipment economics:

**Shipper revenue:** Oway charges shippers for freight services. The pricing is quoted in real-time based on lane, weight, dimensions, and available capacity. Oway captures a spread between what it charges shippers and what it pays carriers. At up to 50% savings versus traditional LTL for shippers, and up to 30% more revenue versus current utilization for carriers, there is meaningful room for Oway to capture margin in the middle.

Freight brokerage typically earns 10-20% gross margins on transaction value. If Oway operates at the high end of margin due to efficiency advantages (no terminal costs, direct matching), and if the average LTL shipment costs $300-$600, each transaction generates $30-$120 of gross profit.

**API / Platform partnerships:** Potential SaaS or per-call API pricing for software platform integrations that use Oway as freight infrastructure. This is a higher-margin revenue stream than per-shipment brokerage.

The $4M seed round likely provides 12-18 months of runway for a 16-person team, suggesting the company is in late-seed/Series A preparation stage and needs to demonstrate lane density and gross margin before raising further.

---

## 8. Competitive Landscape

**Traditional LTL carriers (Old Dominion, XPO, FedEx Freight, ABF, Estes):** Combined revenue in the hundreds of billions. Structural moats in physical terminal networks and carrier relationships. Vulnerability: terminal cost structure makes them inherently uncompetitive on cost for the lanes and shipment profiles Oway targets.

**Uber Freight:** $1B+ revenue, significant carrier network. However, primarily focused on full truckload brokerage, not LTL. Has moved into LTL but through traditional consolidation approaches, not direct-haul matching.

**Convoy:** Closed operations in 2023 after raising $900M -- a cautionary tale about freight marketplace unit economics at scale. Key lesson: the Convoy collapse was primarily about FTL spot market commoditization, not the LTL direct-haul model Oway is pursuing.

**Transfix, Loadsmart, Echo Global:** Primarily FTL-focused freight brokers with some LTL capability. Not the same model.

**Flexport:** Supply chain platform with freight brokerage. More internationally oriented, full-stack supply chain management.

Oway's clearest competitive position: no well-funded, at-scale company is doing ELD-integrated, AI-matched, direct-haul LTL as a primary product. The direct-haul approach is genuinely differentiated from incumbent models.

---

## 9. Expansion Path

Near-term expansion within current focus:

1. **Geographic lane density:** The marketplace model requires density -- enough carriers with available capacity on enough lanes to offer reliable coverage to shippers. The initial expansion path is deepening coverage within existing markets before expanding nationally.
2. **API distribution:** Each TMS, ERP, or e-commerce platform that integrates Oway's API multiplies shipper reach without proportional cost. Winning one mid-market TMS partner could add hundreds of shipper customers.
3. **Carrier bundle optimization:** The bundle concept (grouping multiple shipments for a single carrier across a route) increases per-truck revenue and improves carrier economics simultaneously.

Medium-term intelligence platform:

4. **Freight data product:** The aggregate dataset of lane pricing, capacity utilization, transit times, and carrier performance is intrinsically valuable to shippers, logistics planners, and supply chain software vendors.
5. **International freight:** Cross-border US-Canada and US-Mexico freight is a natural adjacent market.
6. **Autonomous supply chains:** The company explicitly cites robotics and physical AI as downstream beneficiaries. As autonomous trucking matures, an AI-managed capacity index becomes the matching layer for autonomous vehicle deployment.
7. **Enterprise shippers:** Moving up-market to enterprise shippers with $10M+ annual freight spend increases transaction volume and enables longer-term contracts for revenue predictability.

---

## 10. What Is Missing from Public Data

- Gross margin: The most important unknown. Whether Oway can sustain higher margins through efficiency advantages or whether competitive pressure compresses margins toward commodity brokerage is not determinable from public data.
- Lane coverage and fill rate: How many lanes does Oway currently cover? What is the percentage of shipper quote requests that result in a match (fill rate)? Low fill rates create shipper attrition.
- Revenue and growth rate: No disclosed GMV, revenue, or shipment volume. The $4M seed suggests early-stage; specific scale is unknown.
- Carrier quality and retention: Churn rate and carrier satisfaction data are unavailable.
- Damage and claims rates: One of Oway's key value propositions is lower damage rates. Whether this holds at scale requires data.
- Vybes case study detail: The case study file was empty at time of crawl -- no specific outcomes or economics documented.
- Founder background depth: CEO Phillip Nadjafov is a 2nd-time founder (prev. Isotrex), engineer and designer. Team composition beyond the founder is not well-documented publicly.

---

## 11. Founder Interview Questions

1. What is your current GMV run rate, average shipment value, and gross margin per shipment? Is your gross margin higher or lower than traditional freight brokerage, and what structural factors account for the difference?

2. Lane density is the marketplace's core challenge. What is your current geographic coverage -- how many lanes can you reliably cover -- and what is your fill rate (percentage of quote requests that result in a completed match) today?

3. Convoy raised $900M and failed. What specifically about their model failed that yours avoids, and how does your direct-haul approach protect you from the spot market commoditization that destroyed Convoy's economics?

4. The ELD integration through Terminal is a meaningful technical differentiation. How sticky is that integration -- once a carrier connects their fleet to Juno, what is their retention rate, and what are the main reasons carriers disconnect?

5. You describe building "the intelligence and execution layer for the physical economy." That is a very large vision for a 16-person team with $4M raised. What are the specific milestones -- lane coverage, GMV, carrier count -- that you need to hit before the intelligence layer becomes a genuine product rather than a roadmap aspiration?

6. The shipper API enables programmatic freight booking. Which TMS or ERP platforms are you integrating with or have interest from, and what is the typical sales cycle to win an API partnership versus a direct shipper customer?

7. Your carrier model targets established fleets, not gig independent owner-operators. How do you handle the tension between carrier schedule predictability (carriers want to protect their primary headhaul commitments) and shipper reliability expectations (shippers need confidence the truck will actually show up)?

8. Damage claims are a major source of hidden cost in LTL. What is your current damage claim rate, how does it compare to traditional LTL incumbents, and what is your claims resolution process?

9. The Jared Friedman YC partnership suggests strong YC network support. How much of your current shipper and carrier pipeline has come through the YC network, and what does your sales motion look like for winning customers outside that network?

10. If your vision is realized -- Oway as the intelligence layer for the physical economy with data on pricing, routes, facilities, and industrial efficiency -- what is the mechanism by which you capture value from that data asset versus it being replicated by better-funded logistics platforms?
