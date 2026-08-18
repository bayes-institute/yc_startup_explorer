# Coulomb AI -- VC Investment Memo

**Batch:** S21 | **Founded:** 2021 | **Location:** Bengaluru, India | **Team:** 10 | **Stage:** Active

---

## 1. Industry Reality and Underlying Pain

The global transition to electric vehicles is fundamentally a battery transition. Batteries represent 30-40% of an EV's cost, are the primary determinant of range and reliability, and degrade in ways that are poorly understood outside of laboratory conditions. For fleet operators -- logistics companies, ride-sharing platforms, public transit authorities, EV leasing businesses -- battery failure and unexpected degradation are not theoretical risks but operational realities that translate directly into downtime, emergency replacement costs, and broken service-level agreements with customers.

The core problem is opacity. A battery management system (BMS) embedded in a vehicle collects data, but that data is typically siloed within the vehicle's onboard computer, exported sporadically, or aggregated in ways that obscure cell-level health signals. Fleet operators are essentially flying blind: they know a battery exists, they know it has a state of charge reading, but they have limited visibility into the factors driving degradation, the expected remaining useful life of each pack, or which batteries in a fleet of thousands are approaching failure threshold.

Battery manufacturers face a parallel problem. They test under controlled laboratory conditions and set warranty terms based on simulated degradation curves. When batteries underperform in the field, manufacturers have no real-time feedback mechanism to understand whether the issue is a manufacturing defect, an unusual usage pattern, a charging infrastructure problem, or a thermal management failure. This results in conservative warranty terms, expensive warranty claims, and slow product iteration cycles.

---

## 2. Why This Problem Deserves a Company Now

The EV fleet market is at the inflection point where operators have accumulated enough vehicles -- and enough field data -- to have a meaningful problem, but not yet enough tooling to solve it. A logistics operator running 50 vehicles managed battery issues ad hoc; a logistics operator running 5,000 vehicles needs a systematic platform.

Three factors make this the right moment. First, BMS hardware has improved to the point where cell-level telemetry is routinely available and transmittable over cellular or cloud connectivity. The raw data exists in quantities that were not accessible five years ago. Second, machine learning techniques for time-series anomaly detection, remaining useful life estimation, and predictive maintenance have matured to the point where they can be applied to battery telemetry with commercially useful accuracy. Third, EV fleet adoption has accelerated in India, Southeast Asia, and Europe to a scale where per-battery economics justify a software subscription.

Coulomb AI sits at the intersection of data infrastructure, ML modeling, and EV operational management -- three capabilities that are rare in combination and difficult to build from scratch.

---

## 3. What Customers Did Before

Fleet operators historically managed battery health through:

- **OEM-provided telematics dashboards.** Vehicle manufacturers provide basic telematics portals that show state of charge and basic health indicators but do not perform predictive analytics, fleet-level aggregation, or cross-manufacturer comparisons.
- **Manual inspection cycles.** Maintenance teams conduct periodic physical inspections and load tests, which are expensive, time-consuming, and fail to catch gradual degradation between inspection windows.
- **Reactive replacement.** Most fleets replace batteries after failure or when performance degrades below an operational threshold -- an approach that maximizes unplanned downtime and incurs emergency procurement costs.
- **Spreadsheet-based tracking.** Smaller operators maintained manual logs of battery performance metrics, which provided historical records but no predictive capability.

Battery manufacturers relied on post-mortem analysis of returned warranty units and limited field data collected through dealer service networks -- feedback loops with months or years of lag.

---

## 4. Product Mechanics

Coulomb AI operates a cloud-based Battery Observability Platform with three core product modules:

**Battery Observability Platform:** Ingests real-time streaming telemetry from vehicle BMS systems. ML models trained on billions of data points predict battery parameters, detect anomalies before they become failures, and surface root-cause diagnostics at both pack and cell level. Dynamic threshold alerting adapts to individual battery behavior patterns rather than applying static thresholds, reducing false positive alert rates. Fleet-level reporting shows aggregate replacement cost savings and warranty claim impact.

**Battery Health Assessment:** Automated analysis of historical and real-time data to assess state of health, remaining useful life, and fitness for second-life applications. Generates usage certificates that can be used to certify batteries for repurposing (e.g., stationary energy storage) rather than disposal. This creates a second-life monetization pathway for fleet operators and directly addresses the raw material supply chain challenge for battery recyclers.

**Battery Manufacturer Module:** Provides manufacturers with continuous field performance feedback on deployed products, enabling real-time product improvement rather than relying on laboratory testing alone. Supports warranty risk quantification, vendor assessment, and quality control feedback loops from field to production.

The digital twin capability -- maintaining a software model of each physical battery in the fleet -- is the technical foundation that enables financial risk assessment at the individual battery level and informs CAPEX and OPEX planning.

---

## 5. Key Wedge and Differentiation

The primary wedge is fleet operators who have crossed a scale threshold (hundreds to thousands of batteries) where the economics of manual monitoring break down. At that scale, even a modest improvement in unplanned downtime reduction or warranty capture justifies a software subscription.

The technical differentiation claim is the ML model training corpus: models trained on billions of data points from real-world battery deployments, rather than laboratory simulations. This is meaningful because battery degradation in the field is driven by factors -- fast charging behavior, temperature exposure, depth of discharge patterns, load variability -- that laboratory testing does not fully replicate. A model trained on field data from diverse use cases (different vehicle types, geographies, climate conditions) should outperform a laboratory-calibrated model on real-world prediction accuracy.

The second-life pathway is a strategic differentiator. Most monitoring platforms provide data to prevent failure. Coulomb AI provides certification for second life, which adds direct revenue value to battery assets that would otherwise be scrapped. This aligns Coulomb AI with the emerging battery circular economy -- a space attracting significant regulatory attention and capital in the EU and India.

---

## 6. Customer Profile

The primary customer segments are:

- **EV fleet operators:** Logistics and delivery companies, ride-sharing platforms, public transit authorities, e-bike and e-scooter fleets, and EV leasing businesses. The economic case is strongest for operators with 200+ vehicles where manual monitoring is impractical.
- **Battery manufacturers (OEMs and tier-1 suppliers):** Companies that need field performance data to improve product design, set warranty terms, and reduce warranty claim exposure.
- **Battery recyclers and second-life integrators:** Companies that aggregate end-of-first-life batteries for repurposing, who need certified health assessments to value and grade incoming battery inventory.

Geographic focus appears to be India initially (Bengaluru HQ), which is rational given India's aggressive EV adoption targets, the scale of the domestic two- and three-wheeler EV market, and the presence of large domestic EV manufacturers (Ola Electric, Ather, TVS).

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The likely model is a SaaS subscription with per-battery-per-month pricing, possibly tiered by fleet size or module (basic observability versus full predictive analytics plus health assessment). Battery health assessment reports are likely a separate deliverable that could be priced per assessment or included in higher-tier subscriptions.

The second-life certification capability potentially unlocks a transactions-adjacent revenue stream if Coulomb AI can participate in the battery residual value marketplace. This is a longer-term opportunity but could be structurally significant as the second-life battery market grows.

Eight open job postings at time of scrape suggests active hiring, consistent with a company that has established initial revenue and is scaling.

---

## 8. Competitive Landscape

- **OEM telematics platforms (Rivian, BYD, CATL-affiliated tools):** Manufacturer-native monitoring limited to their own battery chemistries and architectures. Cannot aggregate across manufacturers. No predictive analytics depth.
- **Voltaiq:** US-based battery intelligence platform serving battery manufacturers and automotive OEMs. More focused on R&D and manufacturing quality than fleet operations.
- **Electra Vehicles:** AI-powered battery management optimization. Focuses on BMS-level optimization (charging protocol) rather than observability and fleet monitoring.
- **TWAICE:** Germany-based battery analytics for manufacturers and fleet operators. Potential direct competitor in the European market.
- **Grid-scale analytics platforms (Stem, Fluence):** Adjacent in the energy storage space but not focused on mobile EV fleets.

Coulomb AI's geographic positioning in India and emerging markets may provide a near-term defensible market without direct competitive pressure from better-capitalized Western incumbents.

---

## 9. Expansion Path

The natural expansion sequence:

1. **Fleet operator consolidation in India:** Build a dominant position among Indian EV fleet operators (commercial vehicles, three-wheelers, buses) where the combination of scale, heat stress, and charging infrastructure variability creates the most acute battery management challenges.
2. **Battery manufacturer partnerships:** Use fleet data to offer manufacturers a continuous product feedback loop, potentially transitioning manufacturer relationships from one-time assessments to ongoing data subscriptions.
3. **Southeast Asia and Middle East:** Adjacent geographies with rapid EV adoption and limited local tooling alternatives.
4. **Second-life marketplace:** As the battery second-life market matures, Coulomb AI's health certification capability positions it as a trust layer for battery asset transactions -- a potentially large market as millions of EV batteries reach end-of-first-life over the next decade.
5. **Stationary storage integration:** As EV batteries are repurposed for grid-scale or commercial storage applications, the observability platform can extend to monitor second-life assets in new deployment contexts.

---

## 10. What Is Missing from Public Data

- Revenue, customer count, and fleet size under management are not disclosed.
- No fundraising history is mentioned beyond the YC batch; no Crunchbase data was linked.
- The specific ML model architecture, training data provenance, and prediction accuracy metrics are not publicly documented.
- Customer names are not disclosed; it is unclear whether current customers are fleet operators, manufacturers, or both.
- The current state of BMS integration -- whether Coulomb AI integrates directly with vehicle telematics or relies on customer-provided data exports -- is unclear and significantly affects the product's data freshness and reliability.
- Competitive positioning relative to TWAICE, Voltaiq, and Indian domestic competitors is not addressed in public materials.
- The regulatory and data privacy framework for handling fleet telemetry data in India is not discussed.

---

## 11. Founder Interview Questions

1. What is your current fleet size under management in terms of total batteries monitored, and what is the breakdown between fleet operator customers and battery manufacturer customers?
2. How does Coulomb AI acquire battery telemetry data -- direct BMS API integration, cellular modem hardware, or customer-provided data export -- and how does this affect data latency and reliability?
3. You claim ML models trained on billions of data points: what is the composition of that training data, which battery chemistries and geographies are represented, and how does model accuracy degrade outside the training distribution?
4. What does a typical fleet operator customer look like -- fleet size, vehicle type, geography -- and what is the fully-loaded annual contract value?
5. The second-life battery certification is an interesting differentiator. Have you closed any transactions where your health certificate was the basis for a battery asset sale or repurposing deal, and what was the economic value of that certification?
6. CATL and other large battery manufacturers have the data and engineering resources to build observability internally. What prevents them from displacing you for their own customers?
7. India's EV market is growing fast but also fragmented across dozens of vehicle manufacturers with different BMS architectures. How do you manage integration diversity, and what is your most common integration pattern?
8. What is your path to customers outside India -- do you see the product as global, and if so, which market do you enter next and why?
9. Describe the hardest battery failure prediction you have made: what was the warning horizon, how confident was the model, and what happened?
10. Your team of ten is split between how many engineers, data scientists, and commercial roles, and what is the next critical hire that unlocks the next growth phase?
