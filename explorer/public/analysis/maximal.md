# Investment Memo: Maximal

**Batch:** YC S25
**Stage:** Pre-seed / Seed
**Category:** AI, Logistics, Supply Chain
**Location:** San Francisco, CA
**Team Size:** 3
**Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

The US full truckload (FTL) market moves approximately $400 billion in freight annually, yet the planning function at most carriers remains deeply manual. Dispatchers and load planners work across fragmented ERPs, email inboxes, and load boards, constantly balancing driver availability, Hours of Service (HOS) regulations, customer appointment windows, lane profitability, and equipment type against a real-time tide of shipper requests and spot rate fluctuations.

The core economic pain is revenue leakage through dead miles and underloaded trucks. Empty miles in truckload are estimated at 15-30% of total miles driven industry-wide. Even a modest improvement of 5 percentage points in loaded mile percentage translates directly to margin at a business where operating ratios average 90-97% for mid-size carriers. A single load planned 200 miles shorter or avoided as an empty backhaul can swing net income materially at scale.

Traditional Transportation Management Systems such as McLeod, TMW, and MercuryGate are transactional systems of record, not intelligence systems. They tell you what happened; they do not proactively recommend what to do next. The planning layer sits entirely in the head of experienced dispatchers, who often own driver relationships in ways that create operational fragility when they leave. That institutional knowledge is neither systematic nor transferable.

---

## 2. Why This Problem Deserves a Company Now

Two converging shifts make 2025 the right time to build an autonomous planning layer for FTL carriers.

First, large language models and agentic AI architectures have matured to the point where context-aware reasoning over heterogeneous, loosely-structured freight data is tractable. Carrier context is notoriously messy: driver preference notes in free text, customer quirks embedded in email threads, equipment constraints tracked in spreadsheets. Prior algorithmic approaches required rigorous data normalization that carriers could not practically achieve. Agents capable of reading across ERPs, communication channels, and documents unlock this latent structure.

Second, the freight market went through a brutal 2023-2024 cycle correction that squeezed carrier margins to the bone. Carriers that survived are structurally motivated to find revenue-per-mile improvement through technology rather than headcount. The cyclical pain has made buyers more receptive than during the freight boom of 2021-2022.

Transportation science provides the mathematical backbone that makes optimization tractable, but carriers have never had access to a team combining OR expertise with systems integration depth and domain empathy. Maximal's founding team is that combination.

---

## 3. What Customers Did Before

Before Maximal, FTL carriers relied on a patchwork of the following.

Experienced dispatchers working on intuition and relationships. Senior planners develop mental models of driver preferences, customer requirements, and lane economics over years. This works until those people leave or burn out.

Legacy TMS planning boards. Systems like McLeod or TMW offer Gantt-style load boards where dispatchers manually assign loads to drivers. The system surfaces data; humans do the reasoning.

Load boards such as DAT and Truckstop. Carriers find backhaul loads reactively and manually. A dispatcher might spend hours working load boards to find a suitable return load.

Basic lane analytics. Some carriers export TMS data into Excel or BI tools to identify unprofitable lanes, but this is retrospective and disconnected from live dispatch decisions.

Hiring more planners. Volume growth at carriers has historically been met by adding headcount rather than making existing planners more productive.

The status quo produces locally optimized decisions at best rather than fleet-wide holistic optimization.

---

## 4. Product Mechanics

Maximal is building an AI coworker that plugs into a carrier's existing ERP and communication stack without requiring rip-and-replace. The integration layer connects to TMS platforms, load boards (Bulkloads), ELD and telematics providers, and parking services (Truck Parking Club). By reading across these systems, Maximal's agents build a live context model of the fleet: driver location, HOS status, equipment type, customer appointment windows, lane history, and rate benchmarks.

The planning engine runs continuous optimization across possible load assignments to generate holistically optimized load plans. Rather than solving for a single dispatcher's queue, it reasons across the entire fleet simultaneously, finding pairings and sequences that maximize revenue-per-loaded-mile fleet-wide.

The output is presented as actionable dispatch recommendations that a planner reviews and accepts, building trust incrementally before full autonomy is granted. The system learns from corrections, customizing its model to the idiosyncrasies of each fleet. Every deployment is molded to the specific carrier's operational DNA.

White-glove implementation ensures messy data and existing tool complexity are absorbed by Maximal's team. This is a deliberate design choice that builds trust in a conservative industry.

---

## 5. Key Wedge and Differentiation

Operational context depth: By integrating into ERP and communication channels simultaneously rather than just structured TMS data, Maximal captures the unstructured knowledge that competitors miss. A dispatcher's email thread about a recurring customer preference becomes training signal.

Founding team's unfair insight: Leeds Rising grew up in a 3PL family business, PM-ed last-mile delivery in the UK, and engineered throughput optimization under Amazon's Kiva Robotics at BOS3. Derek Ye was a tech lead at Amazon and founding engineer at an a16z-backed company (Arpeggi Labs). The combination of operations research depth and personal freight-industry proximity is rare.

Carrier-specific custom model moat: Each deployed custom model trained on a specific carrier's history, preferences, and constraints creates switching costs that generic route optimization tools cannot match. Over time, Maximal accumulates fleet-specific intelligence that would take a competitor months to rebuild.

High-leverage economic proposition: Revenue-per-mile improvement is directly measurable, auditable, and flows straight to carrier bottom lines. The ROI case is crisp and justifiable to a CFO.

---

## 6. Customer Profile

The initial target customer is a mid-size FTL carrier with 50-500 power units, running dry van, reefer, flatbed, or specialized equipment. The presence of Home Depot and Walmart logos on the Maximal homepage suggests either carrier customers serving these shippers or direct fleet relationships, either of which signals meaningful enterprise validation for a company founded in 2025.

CMAC Transportation appearing as a named reference customer is a promising early signal. CMAC operates as a Canadian-headquartered carrier with North American lanes, suggesting the product is already in live deployment rather than pilot.

Decision-makers at target accounts are VP of Operations, Director of Dispatch, or COO. The purchase is operational technology, not IT infrastructure, which means the champion owns the planning team's productivity and the company's operating ratio. The economic buyer and technical champion are often the same person at carriers this size, shortening the sales cycle.

---

## 7. Business Model and Pricing

Maximal's pricing model is not explicitly disclosed, but market structure and product characteristics suggest a recurring SaaS arrangement likely priced per truck or per load with a setup and implementation component. The White Glove Implementation framing confirms early deployments are high-touch, consistent with selling into an industry skeptical of technology vendors who do not understand trucking's operational realities.

A per-truck SaaS model is standard in fleet technology comparable to ELD and TMS pricing. Carriers with 100 trucks paying $200-500 per truck per month yield $240K-$600K ARR per customer. A concentration of 10-20 mid-size carriers at this pricing reaches $2.4M-$12M ARR, a reasonable seed-to-Series A milestone range.

The 24/7 engineering and solutions team support model positions Maximal as a managed service as much as a software platform, appropriate for an industry where implementation success determines whether an AI recommendation engine gets trusted.

---

## 8. Competitive Landscape

Legacy TMS vendors such as McLeod, TMW/Trimble, and MercuryGate are entrenched in carrier workflows but not built for agentic AI reasoning. Optimization is bolted on rather than native, and slow innovation cycles create an opening.

Digital freight brokers such as Convoy and Transfix focused on the shipper side and brokerage model, not on carrier planning intelligence. Most have struggled or pivoted.

Optimization point solutions such as Optym and Descartes offer operations research-based load and driver optimization but require extensive data integration work and lack the agentic, context-aware layer. Enterprise sales cycles and IT-heavy deployments limit reach into mid-market carriers.

Spot market platforms such as Emerge and Loadsmart focus on shipper-carrier matching, not fleet planning intelligence.

In-house carrier tech teams at the largest fleets build proprietary tools. Mid-size carriers cannot fund this, creating the white space Maximal targets.

Maximal's differentiation is the combination of deep integration, agentic reasoning rather than rule-based optimization, and carrier-specific custom models.

---

## 9. Expansion Path

Product depth: Load planning is the wedge, but logical adjacent products are dynamic pricing to help carriers bid loads more accurately in the spot market, driver scheduling and HOS optimization, and proactive customer communication. Each deepens Maximal's hold on the carrier's operational workflow.

Equipment type breadth: The website includes dry van, reefer, flatbed, dry bulk, and liquid bulk imagery, suggesting an intentional strategy to expand beyond dry van into specialized freight where equipment constraints add complexity that makes planning even more valuable.

Asset-light carriers and brokers: Once proven with asset-based carriers, the optimization engine applies to non-asset carriers and freight brokers managing carrier capacity, expanding the addressable market to the broader $800B+ US freight market.

International expansion: Canada is likely first given the CMAC relationship, followed by Mexico as nearshoring increases FTL lane density on the US-Mexico corridor.

---

## 10. What Is Missing from Public Data

Actual revenue and contract count: Whether CMAC and others are paying customers, pilots, or reference letters is unclear. Commercial traction stage relative to YC S25 demo day timing matters enormously.

Customer-reported ROI: Revenue-per-mile improvement numbers are not publicly disclosed. Even rough range data such as 3-8% improvement would validate or stress-test the economic case.

Integration complexity: How much custom engineering is required per carrier deployment? If Maximal needs 60+ days to integrate with each TMS variant, the sales cycle and unit economics diverge from typical SaaS.

Pricing and contract terms: Per-truck, per-load, or outcome-based pricing is undisclosed. Outcome-based pricing would be compelling but introduces cash flow volatility.

Team composition: A 3-person team is executing across product, engineering, sales, and implementation simultaneously. The identity and role of the third team member is unknown.

Retention data: Early retention data from the first live carrier is the most important forward indicator available.

---

## 11. Founder Interview Questions

1. Walk me through the exact workflow change Maximal creates for a dispatcher on day one -- what does their screen look like before and after, and how long does it typically take for them to trust the system enough to act on a recommendation without second-guessing it?

2. CMAC appears to be an early customer -- what quantified improvement in revenue-per-mile or empty mile percentage have you measured in the live deployment, and how long did it take to see that signal emerge?

3. The integration layer is a significant technical bet -- how many TMS systems have you fully integrated so far, and what is the typical time-to-value from contract signature to first optimized load plan?

4. Your positioning is no rip-and-replace, but at some point carriers may want Maximal to replace their TMS entirely -- how do you think about the tension between being a layer on top of legacy systems versus becoming the system of record?

5. How does your custom model for each carrier actually get built -- is it from historical load data, from dispatcher corrections during a supervised period, or some combination -- and what is the minimum data history needed to produce better-than-human planning recommendations?

6. What prevents McLeod or Trimble from building a native AI planning layer that captures your value proposition -- what is your durable moat in 36 months if incumbents add agentic planning features to existing TMS?

7. Who is the third member of your current team, what is their background, and what are your next three hires -- what functions are you most underinvested in today?

8. The load board and spot market integrations suggest you are touching pricing decisions as well as planning decisions -- are you moving toward helping carriers bid on loads dynamically, and if so, how does that change Maximal's own pricing model?

9. Carriers vary enormously in operational sophistication -- what is the minimum TMS maturity or data quality you need to deploy successfully, and have you walked away from any potential customers because they fell below that threshold?

10. If you raise a seed round, what does the 18-month milestone look like in terms of ARR, number of truck equivalents under management, and proof points that would make a Series A thesis legible to a growth investor?
