# Investment Memo: Gecko Robotics

**Batch:** W16 | **Stage:** Growth / Unicorn | **Location:** Pittsburgh, PA | **Team:** 230

---

## 1. Industry Reality and Underlying Pain

The world's critical infrastructure -- power plants, oil refineries, chemical facilities, naval vessels, water treatment plants, bridges, and pipelines -- is physically degrading while the workforce capable of inspecting it shrinks. The American Society of Civil Engineers grades US infrastructure D+. Industrial facilities operate under regulatory inspection mandates (OSHA, EPA, ASME, US Navy) requiring periodic measurement of wall thickness, corrosion levels, structural integrity, and weld quality.

The incumbent inspection model is manual: human inspectors enter confined spaces, work at height, or dive underwater to take point-based ultrasonic or visual measurements. This process is slow (a large boiler or tank may take weeks to inspect), dangerous (confined space entry kills dozens of US workers per year), and produces sparse, poorly structured data. A human inspector might take 1,000 thickness measurements on a structure that would benefit from 100,000. The resulting inspection report is a PDF -- a document that cannot be queried, trended, compared against physics models, or used to predict failure before it happens.

The cost of infrastructure failure is asymmetric: a corroded power plant tube that fails can cause an explosion or unplanned outage worth millions per day. A naval vessel with undetected hull degradation becomes a readiness risk. Yet the inspection data that would enable predictive maintenance does not exist in machine-readable form for most facilities.

---

## 2. Why This Problem Deserves a Company Now

Three enabling technologies converge to make this the right moment for a robotics-first approach. First, climbing, crawling, swimming, and flying robotic platforms have become reliable enough to operate in industrial environments. Gecko's robots can traverse vertical surfaces, operate inside tanks with hazardous atmospheres, inspect underwater hull sections, and cover complex geometries that humans access only with significant safety overhead.

Second, sensor miniaturization has progressed to the point where non-destructive testing (NDT) sensors -- phased-array ultrasound, electromagnetic acoustic transducers, eddy current arrays -- can be packaged into mobile robots covering orders of magnitude more surface area per inspection campaign than human technicians.

Third, AI applied to high-density data sets -- tens of millions of data points per structure rather than thousands -- enables predictive degradation modeling that was computationally infeasible with prior-generation tooling. The Cantilever operating platform represents Gecko's attempt to build this intelligence layer as a durable software moat on top of physical data collection.

The macro environment adds a fourth driver: US defense and energy infrastructure spending is at a generational high, with the CHIPS Act, IRA, and expanded Navy maintenance budgets creating large addressable customers with both the willingness to pay and the urgency to adopt better inspection methods.

---

## 3. What Customers Did Before

Before Gecko, infrastructure operators had three options: (1) Human inspection in scheduled shutdowns -- facilities took equipment offline, vented confined spaces, staged safety equipment, and sent inspectors with handheld UT probes. Coverage was limited by time and access; inspections happened on fixed schedules regardless of actual degradation rate. (2) Run-to-failure with sparse data -- corrosion rate models based on historical averages and limited manual measurements. Models were only as good as the data they were built on, which was insufficient. (3) Third-party NDT service firms (Mistras Group, Team Industrial Services, UTEX Scientific) -- these are the direct competitors Gecko has been displacing. They face the same structural limitations: human throughput and dangerous access requirements.

The Navy specifically had a dry-dock scheduling problem: a carrier or submarine requiring extensive hull inspection would occupy a dry-dock for weeks, displacing other vessels. Robotic inspection performable in-water significantly compresses this timeline.

---

## 4. Product Mechanics

Gecko operates as an integrated hardware-software system. **Physical Data Collection:** Multiple robot form factors -- wall-climbing robots (magnetic adhesion or vacuum systems for steel surfaces), crawling robots for horizontal surfaces, swimming/underwater drones for hull inspection, and aerial drones for visual survey. Each carries NDT sensor arrays collecting thickness measurements, corrosion mapping data, and structural imagery at high spatial density across large surface areas.

**Data Processing and Ingestion:** Raw sensor data from a campaign is processed and georeferenced to the physical geometry of the inspected asset. The result is a spatially indexed, high-resolution map of current physical state -- not a PDF report but a queryable data layer.

**Cantilever Operating Platform:** Gecko's software interface for asset owners. It provides: (1) visualization of inspection data overlaid on asset geometry, (2) trending of degradation over time as successive inspection campaigns are ingested, (3) AI-assisted anomaly detection flagging regions exceeding threshold degradation rates, (4) remaining life estimation and maintenance planning, (5) regulatory compliance reporting generation. Designed to become the system of record for a facility's physical condition over its operational lifetime.

---

## 5. Key Wedge and Differentiation

The primary wedge is data quality and density. A customer who runs one Gecko campaign has more machine-readable structural data about their asset than accumulated in decades of manual inspections. This advantage compounds: each successive campaign adds a new time-layer to the trend dataset, making Gecko's models more accurate and switching costs higher.

The secondary wedge is safety and access. Robots eliminate the need for human confined space entry in many inspection scenarios, removing OSHA compliance risk, reducing insurance liability, and enabling inspection of assets previously too dangerous to inspect thoroughly.

The tertiary wedge is Cantilever. If Cantilever becomes the authoritative system of record for a facility's structural condition (integrated with ERP, maintenance management, and regulatory compliance workflows), it creates a multi-year contractual relationship that is not simply a service contract but a data infrastructure relationship.

The US Navy relationship is a significant credibility anchor. A Bloomberg-reported 2026 Navy contract and prior Columbia-class submarine inspection work validate the technology for demanding, regulated, high-visibility use cases.

---

## 6. Customer Profile

Gecko serves asset-intensive operators in regulated industries: (1) Oil and gas -- refineries, storage terminals, pipelines, offshore platforms. Inspection is mandated by API standards, and corrosion-related failures have catastrophic financial and environmental consequences. (2) Power generation -- coal, natural gas, and nuclear plants with boilers, heat exchangers, and pressure vessels requiring periodic NDT inspection. (3) US Navy and defense -- ship hull inspection, submarine maintenance, naval infrastructure. A Bloomberg-reported 2026 Navy contract and prior Columbia-class submarine inspection work demonstrate this relationship. (4) Chemical and petrochemical processing -- high-consequence facilities with stringent regulatory inspection schedules. (5) Water and wastewater infrastructure -- aging steel infrastructure requiring corrosion assessment.

Buyers are typically reliability engineers, asset integrity managers, and plant maintenance directors. For the Navy, procurement goes through standard defense contracting channels.

---

## 7. Business Model and Pricing

Gecko operates a services-plus-software business model. **Inspection Services:** Robot deployment campaigns sold as project-based engagements. Pricing scales with asset complexity, surface area, sensor type, and mobilization logistics. This is the primary revenue source and the wedge into new accounts. **Cantilever Software Subscriptions:** Ongoing access to the software platform -- data storage, visualization, trending, reporting -- sold as a recurring license layered on top of inspection service relationships. This converts project-based revenue into recurring revenue. **Data and Analysis Services:** Premium analysis, custom regulatory reporting, predictive modeling outputs, and CMMS/ERP integrations may be priced separately.

The company raised 25M in June 2025 crossing a B+ valuation. The dual revenue model (hardware-enabled services + SaaS) is the right structure for robotics companies that have successfully avoided the pure hardware trap.

---

## 8. Competitive Landscape

Mistras Group, Team Industrial Services, and UTEX Scientific are incumbent human-performed NDT service firms with existing customer relationships but the structural limitation of human throughput and access requirements -- the direct competitors Gecko displaces. NDT equipment manufacturers (Eddyfi, Olympus NDT) supply sensors to inspection firms but do not operate robots or manage data platforms. Aerial drone competitors (Flyability, Percepto) address visual inspection of above-ground assets but lack structural NDT capability. Underwater inspection companies (Nauticus Robotics, Saab Seaeye) are more specialized. Large industrial digitization firms (Aker Solutions, Accenture Industry X) build digital twin software but do not deploy their own robots.

Gecko's integrated vertical -- robots + data + software -- is its primary competitive barrier. Competitors who bring only one capability cannot replicate the data density advantage the full stack produces.

---

## 9. Expansion Path

1. More asset types: expand robot form factor portfolio to address new geometries -- bridges, tunnels, dams, wind turbine towers, aircraft fuselages, nuclear containment structures.
2. Geographic expansion: international oil and gas operators (Middle East contract already reported), European industrial facilities, LNG infrastructure globally.
3. Fixed sensor networks: deploy continuous monitoring sensors at the most critical inspection points on high-value assets, creating real-time condition monitoring layered on top of periodic inspection campaigns.
4. Defense expansion: beyond hull inspection, opportunity in submarine pressure hull assessment, aircraft maintenance, weapons storage facilities, and other defense infrastructure.
5. Cantilever as an industry platform: if Cantilever becomes the industry standard for asset integrity data management, it could accommodate inspection data from third-party providers, becoming a platform business.
6. Predictive maintenance monetization: selling AI-generated maintenance recommendations priced on uptime outcomes rather than inspection campaign fees.

---

## 10. What Is Missing from Public Data

No public revenue disclosure. With 230 employees and 25M raised at B+ valuation, the implied revenue base is material, but gross margin on robotics-enabled services (heavy field service labor, equipment depreciation, logistics) is typically lower than pure SaaS. The split between services revenue and Cantilever SaaS revenue, and respective margins, are not disclosed. Robot deployment scale, utilization rate, and capex per robot are not public. Cantilever penetration rate and subscription pricing are not disclosed. The full value of the Navy contract is not public. Whether Gecko retains rights to use customer inspection data (with anonymization) to improve AI models is a key question for long-term data moat assessment.

---

## 11. Founder Interview Questions

1. What is the current ARR breakdown between inspection services revenue and Cantilever SaaS subscription revenue, and what is the gross margin profile of each -- specifically, how does field service labor and robot capex affect blended gross margin?

2. The Cantilever platform is the long-term software moat, but it requires repeated inspection campaigns to accumulate trending data -- what fraction of your inspection customers have converted to multi-year Cantilever relationships, and what is the annual contract value relative to the initial inspection engagement?

3. You are operating in a services business where field execution quality determines whether the data product is valuable -- how do you maintain inspection quality and robot reliability as you scale to 230 employees across geographically distributed deployment teams?

4. The Navy represents a significant contract but also a concentrated customer risk and a long government sales cycle -- what is the revenue concentration from defense customers, and what is the go-to-market strategy for accelerating commercial industrial sales in parallel?

5. Fixed sensor networks for continuous monitoring represent a potential product direction that would fundamentally change your business model -- is that on the roadmap, and how do you think about the pricing and deployment model relative to periodic inspection campaigns?

6. AI-based degradation prediction requires sufficient historical data to build accurate models -- at what data density and time depth does your AI analysis become meaningfully better than human-estimated degradation rates, and how many customer assets have crossed that threshold?

7. The Middle East oil contract suggests international expansion is underway -- what is the operating model for international deployments (local partners, owned subsidiaries, robot shipping logistics), and what is the margin profile relative to US work?

8. Your robots operate in hazardous environments -- what is your incident rate, and how do you handle a scenario where a robot failure causes damage to a customer asset or disrupts a production environment?

9. NDT service firms (Mistras, Team Industrial) have existing customer relationships and could theoretically acquire robotic inspection capabilities through M&A -- how are you defending against that scenario?

10. With 25M raised and a B+ valuation, what is the path to profitability or the next significant funding milestone, and is the company on a trajectory toward an IPO or a strategic acquisition?
