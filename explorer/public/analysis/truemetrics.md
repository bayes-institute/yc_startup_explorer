# truemetrics — Investment Memo

**Batch:** S23 | **Stage:** Seed / Post-YC | **Location:** Berlin, Germany | **Team:** 5 | **Website:** truemetrics.io

---

## 1. Industry Reality and Underlying Pain

Last-mile delivery is the single most expensive and operationally inefficient segment of the global logistics chain. It accounts for roughly 53% of total shipping costs and is the primary determinant of on-time delivery performance, fuel burn, and courier utilization. Yet the last meters — from the parked vehicle to the customer's actual door — receive almost no systematic attention from mapping or navigation infrastructure.

Google Maps, HERE, and every major navigation platform can route a courier to a street address with excellent precision. They uniformly fail at what happens next: which parking bay is closest to the entrance, which entrance of a multi-building complex is the correct one, which code is needed to access the loading dock, or which stairwell leads to apartment 4B in a labyrinthine residential complex. The result is couriers circling blocks, parking illegally, entering wrong buildings, and making multiple attempts to find a door that is already technically at the right coordinates. In high-density European cities with intricate building footprints, mixed-use complexes, and restricted parking, this problem is acute.

The economic cost compounds across tens of millions of daily deliveries. Even 30 seconds lost per delivery across a fleet of 10,000 drivers translates to more than 80,000 driver-hours wasted per year — a direct labor cost that falls entirely on carriers and is invisible to their customers.

---

## 2. Why This Problem Deserves a Company Now

Two enabling conditions make truemetrics viable now when it was not before. First, smartphone penetration among delivery couriers is universal and handheld devices are already the primary operational tool — barcode scanning, proof-of-delivery capture, route management all run on the device couriers already carry. Passive sensor collection (GPS, accelerometer, gyroscope, compass) is available at essentially zero marginal cost per delivery. Second, machine learning applied to sensor fusion data has matured to the point where precise behavioral inference — detecting when a courier parks, walks to a door, presses an intercom, enters a building — can be extracted from commodity smartphone signals without specialized hardware.

The data asset is network-effects-driven: each delivery generates signal that improves the next. No competitor without a large installed base of active couriers can match the data density of a well-adopted platform. The window for establishing this data moat is time-bounded — once one player captures the major carriers in a region, the structural advantage compounds.

---

## 3. What Customers Did Before

Before truemetrics, logistics companies had no systematic solution to the last-meters problem. Couriers relied on institutional memory, informal notes shared among colleagues, driver-to-driver communication, and trial and error. Some carriers maintained informal spreadsheets of known difficult addresses that were manually updated and rarely shared systematically. Larger enterprises occasionally embedded address-level notes in their delivery management systems, but these were text annotations rather than structured, actionable navigation data.

The cost was accepted as a structural feature of the business — last-mile inefficiency was a known quantity baked into unit economics and not treated as a solvable engineering problem. Route optimization software focused on the between-stop routing problem and largely ignored the within-stop access problem, in part because no data source for it existed.

---

## 4. Product Mechanics

truemetrics operates a smartphone SDK model. The SDK is embedded into the carrier's existing handheld application. During every delivery, the SDK passively collects sensor data — GPS coordinates, accelerometer readings, compass bearing, and other signals — as the courier moves from vehicle to delivery point. No explicit courier action is required; data collection is automatic.

Machine learning models process this sensor stream to extract behavioral signatures: the deceleration and stop pattern associated with parking, the walking trajectory from vehicle to entrance, the pause pattern associated with door access (intercom press, key entry, buzzer wait). By aggregating and cross-validating these signatures across hundreds of deliveries to the same address, truemetrics builds a high-confidence map of parking positions and entrance locations — data that no map provider has because no map provider has instrumented this behavioral signal at scale.

The output is structured data served back into the carrier's navigation or delivery management interface: park in this zone, use the side entrance, ring apartment intercom. This guidance is presented to couriers at the moment of need, reducing access time and failed delivery attempts.

The company cites a validated 32.7-second reduction per delivery with GLS, a major European logistics operator. At scale, this translates to meaningful labor savings and improved on-time delivery rates.

---

## 5. Key Wedge and Differentiation

The primary wedge is proprietary sensor-derived ground truth data on building access that cannot be purchased, licensed, or easily replicated. This data does not exist in any commercial mapping dataset; it can only be generated by instrumenting active delivery fleets. Every delivery truemetrics processes improves data quality and coverage, creating a flywheel that becomes more valuable with scale and more difficult for late entrants to match.

The SDK distribution model aligns incentives well: carriers integrate once, and data collection is ongoing without requiring any change in courier behavior. The entry barrier for competitors is not the algorithm — sensor fusion ML is reasonably well understood — but the cold-start data problem. Building a dataset dense enough to be useful requires a large, active fleet, which requires carrier partnerships, which require a proven product, creating a classic chicken-and-egg that truemetrics has already navigated with GLS.

Differentiation vs. mapping incumbents: Google Maps, HERE, and TomTom have data breadth but not behavioral depth at the sub-address level. Their business models are not oriented around building proprietary courier-behavior datasets; they build road and POI maps.

---

## 6. Customer Profile

**Primary Customer:** Large and mid-size parcel and express carriers operating in European markets with high-density urban environments — companies like GLS, DHL, DPD, Hermes/Evri, PostNL, and their equivalents. These carriers operate fleets of thousands to tens of thousands of couriers making millions of deliveries daily.

**Secondary Customer:** Grocery delivery, pharmacy delivery, and B2B last-mile operators facing similar last-meters challenges in urban environments — particularly in markets where same-day and scheduled delivery commitments make per-stop efficiency critical.

**Buyer:** Head of Operations, VP Logistics Technology, or Chief Operations Officer at the carrier. Integration projects require IT/engineering engagement.

**Geography:** Initially Germany and Western Europe, where carrier density is high and urban complexity is severe.

---

## 7. Business Model and Pricing

truemetrics is likely priced on a SaaS model with per-delivery, per-driver, or per-location pricing. The specific pricing details are not publicly disclosed, but the natural models for this type of data infrastructure are:

- **Per-delivery fee:** Aligns directly with carrier value received. Scales with carrier growth.
- **Per-active-driver per-month:** Predictable for carrier budgeting, simple to contract.
- **Data licensing / API fee:** For carriers who want to consume the entrance database through their own UI rather than the SDK.

The unit economics for carriers are highly favorable — if truemetrics saves 32.7 seconds per delivery and a driver makes 80–120 deliveries per day at a fully-loaded hourly cost of approximately 30 euros, the daily savings per driver is significant. This creates large headroom for truemetrics to capture value through pricing while still delivering clear ROI.

---

## 8. Competitive Landscape

**Route optimization software** (Routific, OptimoRoute, Circuit, LogiNext): These solve the between-stop problem and are largely complementary to truemetrics. They do not collect or serve sub-address behavioral data.

**Mapping platforms** (Google Maps, HERE, TomTom): As noted, these lack behavioral micro-data at the sub-address level. Google has courier data and ML capability but not the specific sensor collection instrumentation for courier behavior. HERE Maps has a logistics vertical but similarly lacks this data layer.

**Carrier internal data teams:** Large carriers like DHL have substantial data engineering capabilities and could theoretically attempt to build a similar system internally. The risk is real but limited by the cross-carrier data aggregation advantage: truemetrics data from GLS deliveries to an address benefits all carriers delivering to that address.

**Niche startups:** No obvious direct competitor has been identified at significant scale in the European market.

---

## 9. Expansion Path

**Geographic expansion:** The core model is geographically portable. European markets — UK, France, Netherlands, Poland, Nordics — are natural extensions after Germany. The US market has its own sub-address complexity (gated communities, apartment complexes, strip malls) and represents a significant TAM expansion.

**Data tier expansion:** The entry product is parking plus entrance. Adjacent data layers include: intercom codes, door access instructions, parking garage access, building-specific delivery instructions (loading dock hours, receiver contact), and recipient availability patterns.

**B2B delivery:** Commercial delivery to office buildings, industrial parks, and retail locations has similar access complexity to residential. B2B delivery frequency per address is higher, amplifying the value of accurate access data.

**Integration as standard:** If truemetrics data becomes standard infrastructure embedded in Delivery Management Systems and route optimization platforms, the company could transition from direct carrier contracts to API-based data licensing — a much higher-margin model with lower CAC.

---

## 10. What Is Missing from Public Data

- **Revenue and commercial traction beyond GLS:** GLS is cited as a reference customer, but the number of active carrier relationships, ARR, and pipeline are unknown.
- **Data coverage density:** How densely mapped is the current coverage area? Many addresses may have only 1–3 historical deliveries, insufficient to achieve high-confidence entrance mapping.
- **SDK adoption and integration complexity:** Enterprise carrier IT integrations are notoriously slow. The time from signed contract to active data collection at meaningful courier scale is an important operational variable.
- **Pricing and unit economics:** No pricing data is public. Whether truemetrics has achieved pricing that supports venture-scale returns vs. a high-value niche data business is unclear.
- **Founder go-to-market background:** Neither founder has a logistics industry background. Enterprise carrier sales in Europe is a long-cycle, relationship-driven process.
- **Competitive response from HERE:** HERE Technologies has deep ties to European carriers and an active logistics vertical. Their potential to build or acquire a similar capability is a risk.

---

## 11. Founder Interview Questions

1. Walk us through your GLS engagement — was this a paid production contract from day one, how many couriers are active, what is the geographic coverage, and what metrics have they shared with you about operational impact?

2. What does your current carrier pipeline look like in terms of number of deals, stage, and expected time to close? How long does a typical enterprise carrier integration take from signed contract to active data collection?

3. What is your pricing model and what does a typical annual contract value look like? How did you arrive at that pricing relative to the value you are delivering?

4. The data flywheel depends on address-level delivery density. What percentage of your current coverage area has enough deliveries to generate high-confidence entrance data, and what is your strategy for handling cold-start addresses?

5. How do you handle data quality degradation — building renovations, new entrances, changed access codes? What is the update cycle for your entrance database?

6. Google Maps and HERE both have large logistics verticals. Have they approached you about the data or tried to build competing products? What makes you confident they will not prioritize this layer?

7. Your founders have sensor fusion and software backgrounds. Who is running your carrier sales motion, and what is your CAC and average sales cycle for a new carrier customer?

8. How do you think about data ownership and privacy? Couriers are generating behavioral data continuously — what are the GDPR implications and how are carriers managing consent and data governance?

9. What is your net revenue retention with GLS, and are there expansion revenue opportunities you have identified within that relationship?

10. If this business works in parcel delivery, what is your thesis on adjacent verticals — grocery, B2B, or emergency services — and what would need to be true to pursue them?
