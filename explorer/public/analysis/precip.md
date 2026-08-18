# Precip -- Investment Memo

**Batch:** W24 | **Stage:** Seed | **Team:** 3 | **Location:** Ann Arbor, MI
**Tagline:** High precision AI weather models

---

## 1. Industry Reality and Underlying Pain

Rain is one of the most operationally significant weather variables in the physical economy -- and it is among the least accurately measured at scale. A farmer needs to know whether a field received 0.5 inches or 1.5 inches of rain in the past 48 hours to make an irrigation or chemical application decision. A construction contractor deploying heavy equipment needs to know whether a specific work site received enough precipitation to make the ground impassable. A logistics operator routing a fleet needs to know which roads had flooding-level events overnight.

The fundamental problem is that official weather data is built for forecasting, not observation. NOAA and their equivalents produce forecasts -- models predicting what will happen -- and their historical actuals are often the last forecast values before the event could be measured, not observed post-event measurements. The result is that historical precipitation data from standard sources is frequently a forecast-of-record rather than a measurement-of-record.

Rain gauges exist to measure actual precipitation -- but they are sparse. In the United States, there are roughly 10,000 quality rain gauges covering 3.8 million square miles. That is one gauge per 380 square miles on average. Rainfall varies at sub-mile resolution, particularly in convective events. A gauge in one county seat cannot reliably tell a farmer 15 miles away what fell on their specific field.

---

## 2. Why This Problem Deserves a Company Now

Three enabling conditions create the current window:

- **Machine learning matured for geospatial data fusion.** Combining radar returns, satellite observations, and sparse gauge networks into a coherent high-resolution rainfall estimate requires the kind of multi-source ensemble modeling that only became computationally tractable and API-deliverable at consumer price points in the past 4-5 years.
- **Radar network density reached useful resolution.** The US NEXRAD network's 180 Doppler radar stations, when processed with modern ML calibration, can estimate rainfall at sub-kilometer resolution -- sufficient to differentiate conditions across adjacent fields.
- **Commercial demand for precision weather exploded.** Climate volatility has increased weather-related operational risk. Simultaneously, the precision agriculture revolution created a buyer class willing to pay for hyperlocal weather data as an input to decision systems.

Precip's founder Jesse Vollmar is a repeat YC founder who built FarmLogs (YC W12) into the most popular farm management software in the US and raised $37M from Sam Altman and Drive Capital. He has direct, first-hand knowledge of where weather data gaps created pain for agricultural customers -- a rare combination of domain credibility and startup execution experience.

---

## 3. What Customers Did Before

Businesses that needed hyperlocal precipitation data prior to Precip had four imperfect options:

1. **NOAA HRRR (High Resolution Rapid Refresh):** Free, publicly available, but based on forecast model output rather than observations. Precip benchmarking shows 60% lower accuracy than their observation-based approach.
2. **Commercial weather APIs from companies like Tomorrow.io or DTN:** Grid-based data at 1-10km resolution, but still largely model-based; expensive enterprise contracts; data quality varies significantly by geography.
3. **Install physical rain gauges:** Accurate at the gauge location, but expensive to install and maintain, fail in ice and wind events, and cannot be scaled to cover many locations without prohibitive cost.
4. **Use nothing:** Many small and mid-size agricultural operations simply guess based on what they saw or experienced, leading to suboptimal agronomic decisions and operational inefficiencies.

For the heavy-truck-in-muddy-field use case mentioned in Precip's own description, a customer was previously either calling field workers to check conditions manually or using inaccurate forecast-based data -- neither is operationally reliable.

---

## 4. Product Mechanics

Precip's core product is an observation-based precipitation data API with an accompanying consumer mobile app.

**Data pipeline:**
- Ingests 180 US Doppler radar stations (NOAA NEXRAD), satellite data, and quality-controlled rain gauge networks
- Incorporates Rainbow AI nowcast data and Open-Meteo forecast data as additional inputs
- Runs ML ensemble models that fuse sources into hourly precipitation estimates at 0.6-1.2km resolution
- Applies post-processing to account for wind turbulence effects on measurements (which introduce 2-10% error in gauge readings)
- Produces site-specific rainfall accumulation estimates for any queried coordinate -- not a grid interpolation

**Coverage:** United States, Canada, and portions of Mexico; other regions available on request.

**API product:** RESTful API delivering historical hourly precipitation estimates for any lat/lng coordinate and comparison to historical climate normals -- designed for integration into agricultural software, construction management tools, fleet management systems, and insurance models.

**Consumer mobile app:** A highly rated app for viewing rain and snow totals at any location -- serves as a distribution channel and product validation surface.

**Pricing:** Two-tier model -- pay-per-use via x402 stablecoin protocol and enterprise subscription plans at contact-for-pricing. The stablecoin payment option targets developer and API-native customers who want low-friction access.

---

## 5. Key Wedge and Differentiation

The core wedge is **observation-based data at gauge-level accuracy without the cost of gauge deployment**. Precip provides the measurement quality of a physical rain gauge for any coordinate, without requiring one to be installed there.

The benchmarking data shows:
- 60% better accuracy than NOAA HRRR on mean absolute error
- 275% better rainfall detection (Critical Success Index) than HRRR

Differentiation vectors:
- **Observation vs. forecast:** Every major competitor is delivering modified forecast output as actuals. Precip delivers post-event observation-based estimates.
- **Resolution:** 0.6-1.2km is finer than most commercial offerings, which sit at 1-10km grids.
- **Gauge-network calibration:** Using tens of thousands of gauges as ground truth for model calibration produces accuracy that radar alone cannot achieve.
- **Founder domain authority:** Jesse Vollmar's agricultural network from FarmLogs provides a warm introduction channel to the exact customer segment with the most acute pain.

---

## 6. Customer Profile

**Primary ICP -- Agriculture:** Farmers, agronomists, and agricultural software companies that need historical and near-real-time precipitation data as inputs to irrigation scheduling, chemical application timing, field access decisions, and yield modeling. The founder's FarmLogs background gives Precip direct access to this segment.

**Secondary ICP -- Construction and infrastructure:** Equipment operators, project managers, and site superintendents managing ground conditions for heavy machinery. Knowing whether a site received 2 inches of rain in the past 24 hours determines whether concrete pours, excavation, or heavy vehicle movement is feasible.

**Tertiary ICP -- Insurance and risk:** Crop insurance underwriters, reinsurers, and parametric insurance providers that settle claims based on weather events need accurate historical precipitation records to adjudicate losses fairly.

**Quaternary ICP -- Logistics and utilities:** Fleet operators routing vehicles through areas with flooding risk; utility companies assessing weather-related damage exposure; stormwater management systems needing actual precipitation inputs.

**Consumer app users:** Individual users who want accurate rain totals -- gardeners, outdoor enthusiasts, homeowners, hobby farmers -- who provide word-of-mouth referral and validation for the B2B product.

---

## 7. Business Model and Pricing

**Pay-per-use via x402 stablecoin:** Enables any developer globally to query the API without a credit card or enterprise contract -- paying per API call in stablecoin. This lowers the barrier to trial and supports a developer-led growth motion.

**Subscription plans:** Contact-for-pricing enterprise subscriptions for higher-volume users -- agricultural software companies, insurance providers, large fleets -- who need reliable volume commitments and SLAs.

**Margin structure:** The primary costs are compute (running the ML ensemble models at scale), data licensing (third-party feeds), and storage (historical datasets). As query volume scales, these costs spread favorably. The product is fundamentally a software margin business -- no gauge hardware, no field operations.

The dual-pricing model is smart: it captures developer and small-business demand without an enterprise sales motion while maintaining a path to large contract value with precision ag software companies and insurance providers.

---

## 8. Competitive Landscape

| Competitor | Gap vs. Precip |
|---|---|
| NOAA and government data | Free but forecast-based, not observation-based; API complexity high; no commercial SLA |
| Tomorrow.io | Broad weather API; forecasting-focused; expensive enterprise; not observation-specialized |
| DTN (Telvent) | Strong agricultural weather data; established competitor; expensive; not observation-native |
| The Weather Company (IBM) | Scale and brand but forecast-model based; grid resolution coarser than Precip |
| aWhere | Agri-weather focused; older technology; acquired, less innovation velocity |
| Understory | IoT sensor network approach; ground-level sensors; different data model |

The most dangerous competitor is DTN, which has deep relationships in agriculture and commodities. However, DTN's core product is forecast-based and their historical data offering is built on similar interpolation approaches to NOAA -- meaning Precip's observation-based differentiation, if defensible, creates a meaningful accuracy gap.

---

## 9. Expansion Path

**Phase 1 (Current):** Establish US coverage, prove accuracy claims with enterprise customers in agriculture and construction, build API distribution via x402 and direct sales.

**Phase 2:** Expand to additional weather variables -- temperature, humidity, solar radiation, wind -- using the same observation-and-calibration methodology. Rain is the entry point; a full microclimate API is the destination.

**Phase 3:** International expansion, beginning with Canada (already covered), then Europe (EUMETNET radar network), Australia (drought-sensitive agricultural market), and eventually emerging markets with high agricultural stakes.

**Phase 4:** Vertical-specific products. Rather than selling raw API, package the data into decision-support tools -- field access scores for construction, irrigation need scores for agriculture, route risk scores for logistics -- that command higher prices and deeper integration.

**Phase 5:** Parametric insurance product or white-label data for insurance. Providing verified, auditable precipitation records to insurance platforms is a high-value, low-churn revenue stream with strong regulatory alignment.

**Optionality:** Acquisition by a major agricultural inputs company, precision ag platform such as John Deere or Climate Corp, or weather and risk data provider seeking to upgrade their historical accuracy. The FarmLogs exit (acquired by Bushel) gives the founder direct experience with this path.

---

## 10. What Is Missing from Public Data

- **Enterprise customer names and contract values:** No disclosed enterprise customers. Whether the agricultural software integration is live or in development is unclear.
- **API call volume:** The scale of usage through either the x402 or subscription channels is unknown.
- **Model accuracy at the field boundary:** Precip's 0.6km resolution claim needs validation -- in convective storm events with very fine-grained variability, even this resolution may miss field-level differences.
- **Canada and Mexico data quality:** Whether the observation infrastructure outside the US achieves comparable accuracy to the US product.
- **Consumer app download and rating data:** The app is described as highly rated but actual download numbers and store ratings are not visible in public data.
- **Second founder's role:** Michael Asher's data science and software engineering background is clear; the division of technical vs. business responsibilities between the founders is not.
- **Revenue to date:** Given W24 batch timing, the company has had 18+ months to generate revenue. Whether it is pre-revenue, early revenue, or approaching meaningful ARR shapes the risk profile entirely.
- **x402 stablecoin payment traction:** Whether this is a developer-audience signal, a revenue generator, or an experiment is unclear.

---

## 11. Founder Interview Questions

1. Jesse, you built FarmLogs to serve agricultural customers who struggled with weather data quality -- can you quantify the specific cost or decision error that bad precipitation data caused your FarmLogs customers, and how much of that pain does Precip directly address?
2. What is the current ARR or monthly revenue, and what is the breakdown between enterprise subscription, pay-per-use, and consumer app revenue?
3. The 2023 benchmarking study shows strong accuracy advantages over NOAA HRRR -- have you run a comparable study against DTN or Tomorrow.io, and if so, what were the results?
4. At 0.6-1.2km resolution, Precip still cannot differentiate precipitation within a single large field -- for customers making field-by-field decisions, how do you handle this limitation, and is higher resolution on the roadmap?
5. The x402 stablecoin payment integration is unusual -- is that driving meaningful developer adoption, and what is the conversion rate from pay-per-use developers to enterprise subscriptions?
6. What is the model inference cost per API call at current hardware pricing, and at what volume does the business reach unit economics that support a venture growth trajectory?
7. You have agricultural, construction, and logistics use cases mentioned -- which vertical has the highest conversion rate and lowest sales cycle, and is that where you are concentrating go-to-market resources?
8. Do you have evidence that your model accuracy holds in extreme or unusual precipitation events such as atmospheric rivers, derecho systems, or tropical remnants, which are precisely the events that matter most to insurance and agricultural customers?
9. What is your competitive response if Climate Corp (owned by Bayer) or DTN decides to invest in upgrading their historical precipitation methodology to match Precip's observation-based approach?
10. The team is 3 people -- given the data pipeline complexity, the ML model maintenance, the API product, and enterprise sales, what does the next 3 hires look like, and what is the capital deployment plan from a W24 round?
