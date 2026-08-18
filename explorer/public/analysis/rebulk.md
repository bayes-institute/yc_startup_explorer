# Investment Memo: Rebulk
**Bulk Inventory Operating System | YC S25 | Olathe, KS**

---

## 1. Industry Reality and Underlying Pain

The bulk materials industry - animal feed, biomass, aggregates, sand, gravel, grain, wood chips, recycling, energy commodities - is one of the largest, most capital-intensive sectors in the global economy. It is also one of the most severely underserved by modern software.

The fundamental challenge is physical: bulk inventory does not come in boxes with barcodes. It sits in piles, bays, yards, truck beds, and railcars. Standard warehouse management systems and ERP inventory modules are built for SKU-based, unit-countable goods. They fail entirely when applied to a pile of feed corn that shrinks through moisture loss, a bay of sand that changes volume with every truckload out, or a railcar of biomass arriving at a transload terminal. The result is that inventory numbers in the system are perpetually wrong - sometimes by 5%, sometimes by 30%.

The operational consequences are severe and compounding. When you do not know what is actually on the ground, purchasing decisions are made on guesswork. Stockouts create emergency procurement events at premium prices. Excess stock ties up working capital. Shrink - whether from moisture loss, spillage, theft, or measurement error - accumulates invisibly until a physical audit reveals a painful gap. Delivery verification is impossible without an independent measurement, so short loads and paperwork errors go uncontested. For transload terminal operators, imprecise inventory tracking means demurrage disputes with railroads, missed storage billing, and hours spent on customer status calls that a portal could eliminate.

This problem has persisted because the technology required to solve it - affordable LiDAR, high-resolution cameras, computer vision capable of volumetric measurement, and cloud infrastructure to process and serve that data - only reached cost-effectiveness at scale in the last few years.

---

## 2. Why This Problem Deserves a Company Now

The enabling technology inflection is recent and specific. LiDAR sensors that cost tens of thousands of dollars a decade ago now cost hundreds. Computer vision models that required teams of ML engineers to build can now be trained and deployed by a small team on commodity cloud infrastructure. The cost of accurate volumetric measurement from cameras and LiDAR has dropped by two to three orders of magnitude in under a decade.

At the same time, the bulk materials sector is facing new pressure from customers demanding real-time visibility. Large agricultural companies, energy producers, and industrial manufacturers increasingly require their suppliers and logistics partners to provide digital tracking. The expectation of data-driven operations - standard in e-commerce and discrete manufacturing - is beginning to penetrate bulk commodities.

The addressable market is enormous. Distribution and logistics of bulk commodities represent trillions of dollars annually in North America alone. Feed mills, grain elevators, aggregate quarries, biomass terminals, and recycling facilities are not niche operations - they are foundational to food, energy, construction, and environmental infrastructure.

There is also a timing advantage: the incumbents in this space (Steelroads, RAILTRAC, legacy ERP modules) built their products for a different era. They are text-based, slow, and designed for data entry rather than data capture. A hardware-software integrated platform that captures ground truth autonomously is a fundamentally different product category, not just a feature upgrade.

---

## 3. What Customers Did Before

The status quo across bulk operations is a combination of:

- **Manual walk-out estimates**: A site manager walks the yard, eyeballs the pile, and enters a rough guess. These estimates are typically done weekly or monthly and are immediately stale.
- **Scale tickets and BOLs as sole record**: Weight is measured at the scale house when material moves. Between movements, inventory exists only as a running tally derived from subtracting outbound scale tickets from the last physical count. Drift accumulates relentlessly.
- **Spreadsheets and whiteboards**: Transload terminal operators tracked railcar placement, demurrage clocks, and customer inventory balances on whiteboards and Excel files. Customer status calls were handled manually, consuming hours of staff time per day.
- **Periodic physical audits**: To reconcile the book inventory with reality, operations shut down for a physical count - expensive, disruptive, and only revealing the damage after it has accumulated.
- **Demurrage disputes settled by memory**: Without a precise per-car clock, demurrage claims from railroads were accepted or disputed based on paper records and memory, often resulting in underbilling customers or overpaying railroads.

---

## 4. Product Mechanics

Rebulk has built an integrated hardware and software platform with four distinct but interoperating products:

**Bulk Inventory System**: Cameras and LiDAR sensors installed at storage sites continuously capture volumetric data. Computer vision models process this data to generate accurate mass measurements, updating inventory records in near-real time. The system maintains a measured inventory number alongside the book inventory number, making shrink and discrepancies visible as they occur. Drone capture is available as a complementary service for large open sites.

**Transload Operating System**: Software layer for rail-served transload terminals. Manages railcars from arrival through placement, transfer, and departure. BOLs, scale tickets, demurrage tracking, and customer reporting all run on one connected record. Customer portals eliminate status calls. Billing is generated from work already tracked, eliminating end-of-month reconstruction.

**Track and Trace**: Railcar visibility using Class I railroad trace data. Live ETAs, delay alerts, and a timeline record that settles demurrage disputes. Covers the car from release through placement.

**Switch Planning**: AI-automated rail yard management. Generates switch lists to move every car where it needs to be in the minimum number of moves. Live yard map updated as cars move.

The integration architecture is a key design choice: all four products share a single operating record. Measurement data from the Bulk Inventory System informs delivery verification in the Transload OS, railcar ETAs from Track and Trace feed the switch planning algorithm, and everything that happens operationally feeds directly to billing-ready records.

---

## 5. Key Wedge and Differentiation

The primary wedge is the **measured inventory number** - a verifiable ground-truth figure that sits next to and eventually replaces the estimated book inventory. This single capability creates immediate, quantifiable value: customers can directly calculate the dollar value of shrink they are now catching, short loads they are now disputing, and emergency procurement events they are now avoiding.

The hardware-software integration is a significant moat. Rebulk is not just software overlaid on existing sensor data - it installs its own sensing infrastructure, controlling data quality and freshness. This is a higher barrier to entry than pure software competitors and creates a stickier installation.

The one-record architecture - where operational data, inventory measurement, railcar tracking, and billing all read from the same source - is a structural advantage over point-solution competitors. Each additional product module deepens the integration and raises switching costs.

Rebulk also has meaningful credential in early traction: working with one of the largest agricultural companies in North America and with Charm Industrial (a Series B carbon removal company), and operating a live installation at Venezia Transport. In a relationship-driven industry where references matter enormously, early enterprise deployments create disproportionate sales leverage.

---

## 6. Customer Profile

**Core segment**: Operations and logistics managers at bulk material handlers - feed mills, grain elevators, biomass and carbon removal terminals, aggregate and mining sites, recycling and waste facilities, wood and paper operations, and industrial storage yards.

**Named customer evidence**:
- **Venezia Transport**: Bulk carrier and transload operator. Director of Operations cites reduction in time spent chasing information and manual data entry.
- **One of the largest agricultural companies in North America**: Unnamed but significant credibility signal for enterprise readiness.
- **Charm Industrial**: Series B carbon removal company. Validates that the Bulk Inventory System applies to biomass and carbon removal applications, an emerging and well-funded sector.

**Buyer persona**: Director of Operations, VP of Logistics, Plant Manager. Decision driven by operational pain and P&L impact (shrink recovery, billing accuracy), not technology sophistication.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. Based on the hardware-software integration model and comparable industrial IoT companies:

- **Hardware as a service or upfront hardware cost**: LiDAR and camera installations represent capital expenditure that Rebulk must either absorb (hardware-as-a-service subscription) or pass through to customers.
- **Software subscription**: Annual or multi-year SaaS contracts for the Transload OS, Track and Trace, and Switch Planning modules.
- **Services revenue**: Drone capture and deployment services are listed as distinct service offerings, suggesting a services revenue stream alongside software.
- **Expected deal sizes**: Given the operational complexity and enterprise customer profile, contracts likely range from $30K-$200K+ ARR depending on site count and module selection.

The integrated multi-product architecture enables meaningful expansion revenue: customers typically start with one product and expand into additional modules as value is demonstrated. The shared operating record makes each additional module substantially easier to onboard.

---

## 8. Competitive Landscape

**Steelroads**: Incumbent rail and transload operations software. Legacy product, text-based interface, designed for data entry rather than data capture. Rebulk is positioned as a direct alternative.

**RAILTRAC**: Another legacy rail operations platform. Similar limitations to Steelroads in terms of real-time measurement and modern UX.

**Drones-as-a-service (DroneDeploy, Propeller Aero)**: Provide aerial volumetric measurement but as a periodic service (weekly or monthly drone flights), not continuous real-time measurement. No integration with transload operations or billing.

**Trimble and Topcon**: Industrial survey and measurement tools designed for construction and mining. High-precision but designed for periodic measurement campaigns, not operational inventory management.

**Custom solutions**: Some large operators have attempted to build internal sensor-based measurement systems. These are expensive, slow, and typically abandoned.

Rebulk's integrated, always-on measurement with end-to-end operational software is a genuinely new product category in this space. The most relevant competition is the customer's current practice (manual estimates) rather than a comparable software vendor.

---

## 9. Expansion Path

**Near-term geographic expansion**: Bulk operations are concentrated in commodity corridors - grain belt, Gulf Coast, Pacific Northwest, Midwest industrial corridor. Winning reference customers in each major geography unlocks regional word-of-mouth.

**Vertical depth**: The seven listed industries (animal feed, biomass, aggregates, energy, recycling, wood, agricultural storage) each have distinct measurement challenges, regulatory requirements, and buyer communities. Warren's background at Milk Moovement gives depth in agricultural supply chains that creates a repeatable playbook.

**Platform expansion**: The operating system for bulk assets vision extends beyond inventory tracking to procurement, logistics, and planning. With a reliable measurement layer, Rebulk could build demand forecasting (predict when a site will run out based on measured consumption rates) and procurement automation (trigger purchase orders when days of cover drop below threshold).

**International**: Bulk material handling is a global industry. Canada, Australia, Brazil, and Southeast Asia all have large-scale bulk commodity operations with the same measurement problem.

**Data network effects**: Aggregated measurement data across many sites creates benchmarks (typical shrink rates by commodity, typical demurrage rates by railroad) that would be valuable as analytics products.

---

## 10. What Is Missing from Public Data

- **Hardware economics**: What does it cost to install and maintain a LiDAR/camera system at a single site? What is the gross margin on hardware versus software? This is the most critical unknown for the business model.
- **Revenue and ARR**: The company is pre-Series A (YC S25 implies very early stage) so revenue may be early, but enterprise customer claims suggest some contract value.
- **Measurement accuracy claims**: What is the actual volumetric measurement accuracy in field conditions? How does performance vary by material type, weather, and pile geometry?
- **Named enterprise customer**: The one of the largest agricultural companies in North America claim is significant but unverifiable without a name.
- **Sales cycle length**: Industrial B2B with hardware installation implies long sales cycles. What is the average time from first contact to go-live?
- **Installation complexity**: How long does it take to install and calibrate the sensor hardware at a new site, and what is the cost per site deployment?
- **Churn and retention**: Whether early customers renew and expand or churn after a pilot is critical and unknown.

---

## 11. Founder Interview Questions

1. What is the typical cost to instrument a single site with cameras and LiDAR, and what is your gross margin on the hardware component versus the software subscription? How do you think about whether to own the hardware or have customers purchase it?

2. You claim one of the largest agricultural companies in North America as a customer - can you share the scope of that deployment, what they are measuring, and what quantifiable impact you have demonstrated so far?

3. What is the measurement accuracy of the Bulk Inventory System in field conditions - specifically, what percentage error do you achieve on bulk piles of different materials (fine vs. coarse, wet vs. dry) and how does that compare to manual estimates?

4. Warren, your background at Milk Moovement gave you deep domain context in agricultural supply chains. How much of your customer pipeline today came from that network, and how are you building sales channels beyond founder relationships?

5. The Transload OS and Bulk Inventory System are quite different products - one is pure software and one requires hardware installation. How do you sequence the product portfolio in a single customer sale, and which product do you lead with?

6. How do you handle the railroad data integration for Track and Trace? Getting reliable, real-time data from Class I railroads is notoriously difficult - what are the technical constraints and how do you manage data reliability?

7. What does a typical deployment look like from signed contract to live system? How many site visits, how much equipment installation, how much customer configuration work?

8. Who do you compete with most often in a live evaluation, and what is the most common reason you lose a deal?

9. The industries you serve - feed, biomass, aggregates, energy - have very different regulatory and safety environments. Are you building vertically deep solutions for each, or is the core platform largely industry-agnostic with light configuration?

10. As you build the operating system for bulk assets, what does the five-year vision look like - is it a platform with third-party developers building on top, a vertically integrated suite that owns more of the value chain, or something else?
