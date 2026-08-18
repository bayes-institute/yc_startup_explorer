# Mars Auto — VC Investment Memo

**Batch:** W19 (Winter 2019) | **Stage:** Growth | **Location:** Seoul, South Korea + U.S. operations
**Team Size:** 15 (10 engineers) | **Raised:** $13M | **Status:** Active, cash-positive trucking operations

---

## 1. Industry Reality and Underlying Pain

Long-haul trucking moves approximately 70% of all U.S. freight by tonnage and employs 3.5 million drivers. The driver shortage is structural and worsening — the ATA estimates a deficit exceeding 80,000 drivers, projected to reach 160,000 within a decade. South Korea faces the same constraint from an aging workforce and shrinking labor pool. Driver compensation and fuel together account for 60–70% of variable operating cost for carriers. A human driver is federally limited to 11 hours of driving in a 14-hour on-duty window; an autonomous truck in supervised operation faces no equivalent ceiling. Long-haul highway corridors — high mileage, predictable road geometry, large economic payloads — represent the maximum leverage point for automation. The "middle-mile" segment (depot-to-depot, interstate corridor freight) is particularly well-suited: routes are repetitive, traffic density is lower than urban environments, and per-trip economic value is large enough to justify the technology cost.

## 2. Why This Problem Deserves a Company Now

The AV trucking industry spent 2016–2022 misallocating billions of dollars. TuSimple collapsed amid governance and regulatory crises. Embark shut down. Waymo Via was discontinued. The failure mode was consistent: HD-map-dependent architectures that broke when map data diverged from road reality, built by organizations rewarding fundraising credibility over engineering production. The field has been reset; incumbents have retreated; and a production system operating today can move into the vacuum. What changed technologically is the maturation of end-to-end learned driving models — trained directly on human demonstration data, without hand-crafted rules or pre-mapped corridors — that generalize across routes and geographies. Mars Auto built this architecture in 2019, before it became mainstream, and has been iterating in live freight operations since 2022. The operational data advantage compounds every mile.


## 3. What Customers Did Before

Carriers had no viable automation alternative. Workarounds included: aggressively bidding up driver compensation to attract and retain scarce talent; contracting through freight brokers at elevated spot-market rates during shortage periods; accepting service delays as a cost of doing business; and investing in route optimization software that improved scheduling efficiency without addressing the underlying driver supply constraint. Some large shippers shifted volume to rail, accepting longer transit times. None of these substitutes solved the core problem: insufficient supply of drivers willing to spend weeks on the road at wages the industry could sustain.

## 4. Product Mechanics

Mars Auto operates Class-8 trucks equipped with seven cameras. The system is vision-only and end-to-end: raw camera input feeds directly into a learned neural driving model that produces control outputs, with no HD map dependency, no explicit object detection pipeline in the control path, and no hand-written rule-based logic layer. The full training pipeline — data collection, filtering, labeling, synthesis, model training, validation, and deployment — is automated and runs continuously. Every production mile feeds back into the same driving model, creating a self-reinforcing data flywheel. Over 1.2 million autonomous miles have been logged to date. A model trained exclusively on Korean driving data worked in the U.S. immediately upon launch in 2024, requiring no route-specific retraining — a striking validation of the architecture's cross-geography generalization. Current operations are supervised (safety driver present). Fully unmanned commercial deployment is targeted for 2028. Enterprise partners include Korea Post, Lotte Global Logistics, Emart24, Hyundai Mobis, CJ Logistics, and the Republic of Korea Army.


## 5. Key Wedge and Differentiation

Three factors distinguish Mars Auto from prior autonomous trucking attempts:

**Map-free generalization.** Systems like TuSimple required expensive pre-mapping of each corridor and broke in construction zones or unmapped roads. Mars Auto's vision-only model operates on roads it has never seen — validated by the zero-shot Korea-to-U.S. transfer. Adding a new lane requires driving it, not mapping it. The system's robustness floor is set by training data quality, not by map currency.

**Capital efficiency as technical proof.** With $13M raised and 10 engineers, Mars Auto has accumulated 1.2M+ autonomous miles and achieved cash-positive freight operations. Competitors burned 50–100x more capital for less proven results. This efficiency is evidence that the architecture does not require capital-disguised complexity.

**Korea as a compounding testbed.** Operating in Korea provides advantages few Western AV companies had: the world's fastest 4G/5G network infrastructure (enabling high-bandwidth telemetry), four-season road conditions, and a regulatory environment that permitted commercial freight operations years before U.S. equivalents. The Korean data flywheel has been running since 2022 and compounds every quarter.

## 6. Customer Profile

Current customers are Korean and U.S. freight carriers and logistics operators facing driver availability pressure on long-haul lanes. Enterprise partners — Korea Post, CJ Logistics, Lotte Global Logistics — are large, creditworthy counterparties with significant fleet scale. In the U.S., Mars Auto targets the "middle-mile" segment: carrier-retailer relationships with repetitive, high-volume lane structures. The economic buyer is typically a VP of Operations or Chief Supply Chain Officer. The decision is made on cost-per-mile, service reliability, and regulatory compliance — all quantifiable. The revenue model during supervised operations is freight delivery (per-mile or per-load), not a software license, which lowers the initial adoption threshold and aligns incentives with freight performance.


## 7. Business Model and Pricing

Mars Auto currently operates as a technology-enabled freight carrier: trucks haul commercial cargo for carriers and shippers, generating per-mile or per-load revenue. "Cash-positive trucking operations" is stated publicly but not quantified. The long-term model is expected to evolve toward autonomous miles as a service (AMaaS) — charging carriers a per-mile fee that undercuts a fully-loaded human driver cost while retaining margin — or software stack licensing to OEMs and fleet operators. Unit economics improve as the safety driver is ultimately removed — the single transformational inflection in the cost structure. Until that moment, the business is a capital-intensive, margin-constrained freight operator; after it, the model approaches infrastructure economics.

## 8. Competitive Landscape

The autonomous trucking field has contracted significantly. Key comparables:

- **Aurora Innovation (NASDAQ: AUR):** Most direct competitor on U.S. long-haul. Substantially more capital, established partnerships with Peterbilt and FedEx, HD-map dependent architecture, and heavier public-company overhead. Aurora has not achieved cash-positive freight operations at Mars Auto's efficiency level.
- **Gatik:** Focuses on fixed-route short-haul middle-mile (Walmart, Loblaw). Different segment — not open-road long-haul autonomy.
- **Plus.ai:** ADAS and driver-assist for trucking, not full autonomy. Different risk/return profile.
- **Kodiak Robotics:** U.S.-focused, dual military-commercial play. Smaller public profile.
- **TuSimple/Hydron:** Retreated from U.S. operations amid governance crises, technology partner disputes, and regulatory pressure. Left a large technology and relationship vacuum.

Mars Auto's primary threat is Aurora. Aurora has more capital and U.S. infrastructure; Mars Auto has more production miles per dollar raised, a more generalizable (map-free) architecture, and Korean logistics relationships that no Western competitor holds.


## 9. Expansion Path

The logical sequence from current position:

1. Expand U.S. middle-mile lane count on proven corridor types while accumulating U.S.-specific training data at scale.
2. Progress from supervised to fully driverless on select proven U.S. and Korean lanes by 2028, beginning with lowest-complexity corridor profiles.
3. Transition business model from freight carrier to AMaaS — selling autonomous freight miles to carriers at a per-mile price below fully-loaded human-driver cost.
4. License the driving stack to OEMs and large fleet operators seeking a white-label autonomy layer, capturing recurring software revenue.
5. Expand to Japan, Southeast Asia, and Europe — geographies with high freight density, structural driver shortages, and receptive regulatory environments.

The data flywheel is the strategic compounding mechanism: more production miles improve the model, which enables driverless regulatory approval, which removes the safety driver cost, which dramatically improves unit economics, which funds further fleet deployment.

## 10. What Is Missing from Public Data

- Revenue figures: "cash-positive trucking operations" is stated but the revenue quantum, MRR trajectory, and per-truck contribution margin are not disclosed.
- Safety record: rate and severity of autonomous incidents across 1.2M miles is not public; critical for regulatory approval timelines and insurance underwriting.
- U.S. regulatory pathway: which specific FMCSA exemptions or rulemaking proceedings Mars Auto is engaged with, and the gating milestones for driverless approval.
- Fleet size: number of trucks currently operating is not stated.
- Founding team depth: Ilsu Park's background is limited to a LinkedIn URL; team composition below him is opaque.
- Capital structure: $13M raised across what rounds, at what valuations, with what dilution?
- U.S. carrier contract structure: paying freight customers, pilots, or cost-sharing arrangements?
- Long-term model decision: freight operations vs. tech licensing to OEMs.


## 11. Founder Interview Questions

1. You describe cash-positive trucking operations on $13M raised — what is your current monthly freight revenue, and what is the fully-loaded cost per autonomous mile including safety driver compensation, insurance, and hardware amortization?

2. The Korea-to-U.S. zero-shot transfer is a striking technical claim. What specifically transferred without retraining, where did the model require adaptation to U.S. conditions, and what does this imply about your expansion playbook for additional geographies?

3. What is your specific regulatory pathway to fully driverless commercial freight in both Korea and the U.S.? Which FMCSA exemptions or rulemaking proceedings are you actively engaged with, and what are the gating milestones on the 2028 timeline?

4. Walk me through what happens when your vision-only model encounters a novel construction zone, an emergency vehicle, or an interchange configuration it has never seen — what are the failure modes, how are they detected, and how does the safety driver handoff work?

5. With 15 total employees and 10 engineers, where does your team need to grow first as you scale from dozens to hundreds of trucks — data infrastructure, safety operations, regulatory affairs, or customer success?

6. Your Korean partners include Korea Post, Lotte Global Logistics, and the Republic of Korea Army. Are these revenue-generating freight contracts or development pilots? What are the renewal dynamics, and how concentrated is your freight revenue across these counterparties?

7. Aurora has substantially more capital and established U.S. carrier relationships. Where specifically do you have a durable technical or operational advantage over them, and how does that advantage compound as both companies scale their fleets?

8. What does the path to fully unmanned commercial operations look like in concrete terms by 2028 — what are the three biggest technical risks remaining, and how confident are you in that timeline given regulatory unpredictability?

9. What are your modeled per-truck unit economics at full autonomy with the safety driver removed — cost per mile, revenue per mile, and contribution margin — and how does that compare to a fully-loaded human driver cost on the same lane today?

10. TuSimple and Embark both had carrier relationships and capital before failing. What did they get wrong that you have specifically avoided in your technical and commercial architecture, and how are your current contracts structured to survive a multi-year ramp to driverless operations?
