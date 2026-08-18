# Investment Memo: May Mobility

**Batch:** YC S17
**Stage:** Growth / Late-stage
**Category:** Autonomous Vehicles, Robotics, AI
**Location:** Ann Arbor, MI
**Team Size:** 260
**Founded:** 2017

---

## 1. Industry Reality and Underlying Pain

Public transit in the United States is in structural decline. Ridership on fixed-route bus and rail systems has stagnated or declined in most mid-size cities due to low frequency, poor reliability, and a fundamental mismatch between where routes go and where people need to be. The first-mile/last-mile gap -- the distance between a transit stop and someone's actual origin or destination -- remains the single largest barrier to public transit adoption outside dense urban cores.

Rural and suburban communities face an even starker reality. Transit agencies covering lower-density geographies struggle to justify the fixed costs of running traditional bus service on routes where average occupancy is in the single digits. Paratransit for elderly and disabled riders is chronically underfunded and operationally inefficient. Healthcare campuses, corporate parks, and airports face recurring transportation gaps that reduce employee access and operational efficiency.

The underlying labor problem compounds everything. Transit operators, shuttle drivers, and van operators are expensive, increasingly scarce, and represent the single largest cost line in any people-movement operation. The Bureau of Labor Statistics consistently identifies transportation occupations as facing severe supply shortages. Any technology that reduces or eliminates the driver cost while improving safety and reliability addresses the structural economics of the entire sector.

---

## 2. Why This Problem Deserves a Company Now

May Mobility was founded in 2017 when autonomous vehicle technology was entering a period of intense investment. Edwin Olson had direct experience on the DARPA Urban Challenge, and the company launched at a moment when sensor costs were falling sharply and compute was becoming sufficiently powerful for onboard real-time processing.

What has distinguished May Mobility from the wave of 2016-2019 AV startups that subsequently failed or pivoted is a deliberate choice to deploy in geo-fenced, lower-complexity environments -- campuses, planned communities, specific transit routes -- rather than attempting to solve full urban autonomous driving from day one. This pragmatic deployment strategy has produced over 300,000 real-world autonomous rides, a data and operational learning advantage that most competitors cannot match.

The core technical innovation -- Multi-Policy Decision Making (MPDM) -- is a reinforcement learning approach that generates real-time simulations of possible next states every 200 milliseconds. Unlike training-data-bounded systems, MPDM learns from its current environment continuously, addressing the fundamental brittleness problem of AV systems trained on historical data.

Strategic partnerships with Lyft (Atlanta launch), Uber, Grab (Southeast Asia), Toyota, NTT, and CaoCao (European expansion) suggest the company has crossed from technology demonstration to commercial deployment at scale.

---

## 3. What Customers Did Before

Transit agencies and municipal governments addressed first/last-mile gaps through fixed-route shuttle services operated by human drivers, often contracted to private operators at high per-hour cost. Reliability was variable, scheduling was inflexible, and scaling required proportional headcount increases.

Corporate campuses operated employer-sponsored shuttles with human drivers running on fixed schedules regardless of actual demand. These services are expensive and difficult to justify when headcount fluctuates or remote work reduces peak-day density.

Healthcare organizations used a combination of hospital employee shuttles, contracted van services, and ride-hail reimbursement for patients and staff. None of these options were cost-predictable, and all relied on an increasingly scarce pool of commercial drivers.

Airports contracted ground transportation services requiring continuous operator presence. Airside and landside shuttle operations are labor-intensive and subject to driver shortages.

The common thread across all prior solutions is a high and rising human labor cost, variable reliability, and inability to scale dynamically based on real-time demand.

---

## 4. Product Mechanics

May Mobility's core product is an autonomous vehicle software stack deploying MPDM on physical shuttle vehicles across multiple partner OEMs. The company operates a deployment model rather than selling vehicles outright: it partners with transit agencies, cities, corporate campuses, healthcare organizations, and airports to run autonomous shuttle services on defined routes or within geo-fenced areas.

The MPDM system runs continuous real-time simulations -- imagining multitudes of possible next states -- to make driving decisions that are safe, predictable, and reactive to novel situations. Unlike rules-based systems that fail on edge cases not covered by training data, MPDM generates emergent behaviors appropriate to each situation.

May Mobility operates a fleet operations model with a combined sensor stack including LiDAR, cameras, and radar. The company's 10 community deployments across the US and Japan demonstrate that the deployment model is repeatable across different geographies and use cases.

The Lyft partnership for Atlanta represents a meaningful evolution: routing May Mobility vehicles through the Lyft consumer ride-hail app adds a distribution channel that dramatically expands addressable demand beyond pre-arranged shuttle routes.

---

## 5. Key Wedge and Differentiation

MPDM technical differentiation: The real-time, on-board simulation approach running every 200 milliseconds represents a fundamentally different architecture from training-data-bounded systems. The ability to learn from the current environment continuously means May Mobility's vehicles improve with every operational mile, creating a compounding advantage over competitors using static models.

Operational deployment experience: 300,000+ rides across 10+ deployments gives May Mobility an operational playbook -- regulatory approval processes, community communication, route design, vehicle maintenance -- that cannot be replicated from a lab.

Strategic partner ecosystem: Partnerships with Toyota, NTT, Grab, Lyft, and Uber create a multi-vector go-to-market advantage. No single competitor has assembled a comparable coalition.

Pragmatic geo-fenced deployment strategy: By starting in lower-complexity environments rather than attempting full urban AV simultaneously, May Mobility has accumulated real commercial revenue and real operational data while competitors burned capital on technology that could not yet be safely deployed.

---

## 6. Customer Profile

May Mobility serves several distinct customer segments.

Transit agencies and cities seeking to augment existing public transit with autonomous first/last-mile solutions, motivated by cost reduction, equity for underserved areas, and sustainability goals.

Corporate campuses with 5,000+ employees seeking to reduce parking infrastructure costs, solve employee transportation gaps, and meet sustainability commitments.

Healthcare organizations managing campus transportation for staff, patients, and visitors at large medical centers.

Airports requiring landside ground transportation between terminals, parking facilities, and car rental lots.

Planned communities and real estate developers seeking to reduce parking requirements and offer transportation as an amenity.

The common profile is a large-scale property or district operator with recurring transportation costs and the institutional procurement capability to enter a multi-year service agreement.

---

## 7. Business Model and Pricing

May Mobility operates on a service model: customers pay for autonomous shuttle service rather than purchasing vehicles or software licenses. This is analogous to a transportation-as-a-service model where May Mobility bears the capital and operational cost of the vehicles and technology, and customers pay per ride, per hour, or under a fixed-service contract.

The Lyft and Uber partnerships introduce a variable revenue share component where consumer rides generate per-trip economics through the ride-hail platform. This creates a consumer-facing demand aggregation layer that can smooth utilization across previously underused operational capacity.

At 260 employees and multiple commercial deployments, May Mobility has the cost structure of a scaling operations company. The $105M raise from NTT and Toyota in November 2023 signals meaningful capital deployment for fleet expansion and operations.

Gross margins in the service model are constrained by vehicle depreciation, maintenance, insurance, and remote monitoring costs until the technology reaches full autonomy and the safety driver cost is eliminated entirely.

---

## 8. Competitive Landscape

Waymo (Alphabet) is the most technically advanced full-autonomy deployment, focused on fully driverless robotaxi service in Phoenix and San Francisco. Waymo's approach is high-complexity urban environments first; May Mobility's is geo-fenced structured environments first. These are partially complementary and partially competitive depending on use case.

Cruise (GM) was significantly setback by a 2023 safety incident and subsequent regulatory and leadership challenges. The competitive threat from Cruise has diminished materially.

Zoox (Amazon) is focused on purpose-built vehicles for dense urban environments, with a capital-intensive approach and longer time to deployment.

May Mobility's position is defensible in the geo-fenced transit and campus shuttle use case, where its operational experience and MPDM technical approach create meaningful differentiation from competitors who have not deployed at comparable scale.

---

## 9. Expansion Path

Geographic expansion: From 10 US and Japan deployments to Southeast Asia via Grab and Europe via CaoCao. Each new geography adds operational complexity but also diversifies revenue and builds the data advantage.

Use case expansion: From campus and city shuttles to ride-hail integration through Lyft and Uber, healthcare transport, and potentially airport operations.

Full driverless operations: Moving from safety-driver-assisted to fully driverless operations is the most significant unit economics inflection point. Eliminating the safety driver cost is the difference between a business that can scale and one that cannot.

Technology licensing: As the MPDM platform matures, licensing the software stack to OEMs or transit operators who want to operate their own AV fleets is a potentially high-margin revenue stream without proportional capital requirements.

---

## 10. What Is Missing from Public Data

Revenue figures and unit economics: May Mobility does not disclose revenue, gross margin, or per-ride economics. Understanding whether the service model is approaching profitability or requires continued capital subsidy is critical.

Safety driver status: Whether vehicles currently operate with or without safety drivers, and on what routes, is not clearly disclosed. The economics of the business differ dramatically depending on the answer.

Path to full driverless: The 2023 target for fully driverless operations was stated in 2022. Current status and revised timeline are unclear.

Regulatory approvals: The regulatory landscape for AV deployment varies dramatically by jurisdiction. The status of approvals in each deployment geography affects expansion velocity.

Customer contract structure: Whether city and campus contracts are multi-year with guaranteed minimums or shorter-term with renewal risk affects revenue visibility.

Competitive dynamics with Waymo in Atlanta: As Waymo expands aggressively through the Lyft partnership in the same Atlanta market, understanding how May Mobility differentiates is essential.

---

## 11. Founder Interview Questions

1. What is the current status of fully driverless operations -- on what routes and in what geographies are you operating without a safety driver, and what is the regulatory and technical timeline to extend this to all deployments?

2. You share the Atlanta market with Waymo via Lyft -- how do you think about competing for consumer rides against a competitor with more capital and potentially more mature full-autonomy technology, and what is your differentiated value proposition to a Lyft user choosing between the two options?

3. Walk me through the unit economics of a single deployed vehicle over its operational life -- including vehicle cost, maintenance, insurance, remote monitoring, and software amortization -- and at what daily utilization rate does a vehicle become contribution-margin positive?

4. The Grab and CaoCao partnerships signal Southeast Asia and European expansion -- what is the specific operational and regulatory playbook for entering a new geography, and how long does it typically take from partnership announcement to first revenue-generating ride?

5. How does MPDM's continuous on-board learning interact with fleet-wide knowledge sharing -- when one vehicle encounters a novel situation and learns from it, how quickly does that learning propagate to the rest of the fleet?

6. You have raised significant capital from strategic investors including Toyota and NTT -- how does the relationship with Toyota shape your vehicle platform choices, and does it create any constraints on your ability to deploy on competing OEM hardware?

7. What is your current revenue run rate and how has it grown year-over-year over the past three years, and when do you project reaching a point where operational cash flows cover ongoing operations without additional fundraising?

8. The planned community and corporate campus segments have experienced significant disruption from remote and hybrid work -- how have utilization rates on campus deployments changed since 2020, and how have you adapted your service model to variable demand?

9. What is your current miles-per-intervention rate, how does this compare to Waymo's published figures, and what is the target rate at which you consider operations sufficiently safe for fully driverless deployment?

10. What does the path to Series C or later capital look like -- are you tracking toward a revenue-based growth round, an IPO in the next 2-3 years, or a strategic acquisition by one of your OEM or platform partners?
