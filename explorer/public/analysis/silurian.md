# Investment Memo: Silurian (YC S24)

**Date:** August 2026
**Batch:** Summer 2024
**Stage:** Early-stage
**Location:** Seattle, WA
**Website:** https://silurian.ai

---

## 1. Executive Summary

Silurian is building foundation models for simulating Earth, beginning with weather. The company's Generative Forecasting Transformer (GFT) provides asset-level, day-ahead weather predictions - a step-change beyond the regional-scale output of traditional numerical weather prediction (NWP) models. With validated partnerships including Hydro-Quebec, results presented at a CIGRE 2025 keynote, and CEO testimony before the U.S. House Environment Subcommittee, Silurian has established credibility in the energy and government sectors in under two years. The founding team includes the co-author of Microsoft's Aurora weather foundation model and a former AWS SageMaker engineer with a fluid dynamics research background. This is a rare convergence of frontier AI research pedigree, domain expertise, and near-term commercial urgency.

---

## 2. Company Overview

| Field | Details |
|---|---|
| Founded | 2024 |
| YC Batch | S24 |
| Team Size | 6 |
| Headquarters | Seattle, WA |
| Product | GFT - Generative Forecasting Transformer; earth.weather API |

Silurian's go-to-market centers on the energy sector - utilities, grid operators, and energy traders - where asset-level weather intelligence translates directly into quantifiable economic outcomes: reduced dispatch costs, avoided outage events, and improved renewable energy yield forecasting. The company is expanding into insurance (catastrophe risk), agriculture (yield prediction), and logistics (route optimization).

---

## 3. Problem Statement

Traditional weather forecasting operates at grid resolutions of 25-100 km and produces probabilistic outputs for regions, not individual assets. This gap between forecast resolution and asset location creates three costly problems:

**Energy utilities:** A transmission line subject to rime-ice accretion sits at a specific latitude, elevation, and aspect angle. Regional forecasts cannot predict localized icing events with enough precision or advance warning to enable preventive dispatch of maintenance crews. The result is reactive, expensive emergency response after failures occur.

**Renewable energy operators:** Wind and solar generation is highly sensitive to micro-meteorological conditions. Grid-scale forecast errors lead to generation imbalances, expensive balancing market purchases, and curtailment losses.

**Insurance and reinsurance:** Catastrophe models rely on historical weather data and coarse climate projections. Asset-level simulation would enable more accurate risk pricing and portfolio optimization.

The economics of weather forecast error are large. NOAA estimates weather-related economic losses in the U.S. exceed $100B annually. Even marginal improvements in forecast accuracy and lead time at the asset level generate substantial value capture opportunities.

---

## 4. Solution

Silurian's GFT is a transformer-based foundation model pre-trained on global atmospheric data and fine-tuned on customer-specific asset and grid observation data. Key differentiators:

- **Asset-level resolution:** Trained on utility-grade grid observation data, enabling forecasts at specific infrastructure locations rather than regional averages
- **Day-ahead lead time with validated precision:** The Hydro-Quebec collaboration demonstrated 0.72 average precision for day-ahead rime-ice alerts and actionable 72-hour warning windows, validated at CIGRE 2025
- **Multi-hazard generalization:** GFT-C demonstrated capability across radically different meteorological regimes - Pacific storm Henriette and Atlantic hurricane Erin - suggesting the model generalizes across weather phenomena
- **API delivery:** The earth.weather API enables integration with customer operational systems without requiring customers to operate ML infrastructure

---

## 5. Market Opportunity

**Energy:** Global electricity markets exceed $2T annually. Weather-related grid instability costs utilities an estimated $25-70B per year in the U.S. alone. An AI weather service that provably reduces dispatch costs commands pricing power proportional to demonstrable savings.

**Insurance:** Global catastrophe reinsurance premium volume exceeds $200B annually. Improved asset-level weather modeling directly benefits catastrophe pricing accuracy, a $10B+ analytics market.

**Agriculture:** Global crop insurance and commodity trading markets exposed to weather risk represent trillions in notional value.

**Government:** NOAA, DoD, and allied national weather services are active buyers of advanced forecast capabilities. Congressional engagement suggests government procurement pathways are being developed.

**Total SAM (near-term, energy + government):** Conservatively $2-5B in annual contract value across grid operators, utilities, and government weather agencies in the U.S. and Europe.

---

## 6. Business Model

Silurian's model is API-first with a deployment/customization services layer for large enterprise and government contracts. Revenue streams likely include:

1. **API access fees** (usage-based or subscription) via the earth.weather platform
2. **Custom model training** - fine-tuning GFT on customer-specific grid or asset observation data (as done with Hydro-Quebec)
3. **Enterprise deployment contracts** with government and utility customers requiring dedicated model instances
4. **Consulting/integration fees** for customers integrating GFT outputs into operational decision systems (SCADA, EMS, trading platforms)

The customization flywheel is powerful: each utility customer contributes proprietary observation data that improves asset-level forecast accuracy for that customer, creating defensible model value and high switching costs.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Silurian |
|---|---|---|
| NOAA / National Weather Services | Operational NWP (GFS, ECMWF) | Coarse resolution; no asset-level customization; bureaucratic update cadence |
| The Weather Company (IBM) | Commercial weather data and APIs | NWP-based resolution limits; not a foundation model; no fine-tuning on customer data |
| Tomorrow.io | Commercial weather intelligence | Less focus on utility-grade asset-level precision |
| Google DeepMind (GraphCast) | AI weather model | Research-focused; not commercially deployed with utility partnerships; no fine-tuning service |
| Microsoft Aurora | AI weather foundation model | Research artifact; Jayesh Gupta co-authored Aurora - Silurian benefits directly from this expertise |

Silurian's primary moat is the founding team's direct authorship of the prior state-of-the-art (Aurora), combined with early enterprise validation. The risk is that well-resourced incumbents commercialize their own models faster than Silurian can establish customer lock-in through proprietary data fine-tuning.

---

## 8. Team

**Jayesh K. Gupta - Co-founder and CEO:** Ph.D. in Computer Science from Stanford. Former Head of AI at Poly Corporation. Led development of the first foundation model for weather and climate at Microsoft Research and co-authored Aurora - the paper that established the AI weather foundation model paradigm. Testified before the U.S. House Environment Subcommittee, demonstrating ability to navigate government procurement relationships.

**Nikhil Shankar - Co-founder and Chief Engineer:** Former Software Engineer at AWS SageMaker (production ML infrastructure at hyperscale). PhD dropout in Applied Mathematics with research focus on fluid dynamics - directly relevant to atmospheric modeling.

**Cristian Bodnar:** Listed on team page; likely ML research given team composition.

**Alexandre Tilmant - Chief Business Officer:** Named on the about page, indicating dedicated commercial leadership - an important signal of enterprise go-to-market maturity for a 6-person company.

**Assessment:** One of the strongest technical founding teams in the AI-for-climate space. The Aurora pedigree is a genuine unfair advantage that competitors cannot replicate by hiring. Commercial ambition is validated by the Hydro-Quebec partnership and Congressional engagement at an early stage.

---

## 9. Traction and Milestones

- **Hydro-Quebec partnership:** GFT trained on utility-grade grid observation data; results validated at CIGRE 2025 (the premier international grid technology conference)
- **Rime-ice alert validation:** 0.72 average precision for day-ahead rime-ice alerts with 72-hour warning windows - a specific, measurable outcome in a high-value use case
- **Multi-storm generalization:** GFT-C tested across Pacific and Atlantic weather systems - suggests model is not overfitting to single meteorological regimes
- **Congressional testimony:** CEO testified before House Environment Subcommittee on AI and weather data access
- **Policy leadership:** Led coalition urging Congress to preserve access to government weather data (July 2025)
- Named among 9 standout companies at YC Demo Day S24 (TechCrunch); covered in GeekWire
- 1 open job posting at time of analysis

---

## 10. Risks

1. **Compute costs:** Training and fine-tuning foundation models for atmospheric simulation is compute-intensive. At 6 people, Silurian must carefully manage GPU spend relative to revenue.
2. **Long enterprise sales cycles:** Utilities and government agencies have 12-24 month procurement processes. Revenue ramp may lag technical progress significantly.
3. **Incumbent commercialization:** Google (DeepMind), ECMWF, and Microsoft all have foundation model weather efforts. If any commercialize aggressively, Silurian's window narrows.
4. **Data access risk:** The company lobbied Congress on preserving access to government weather data, suggesting NOAA/NWS data access is a dependency.
5. **Generalization vs. specialization tension:** The broader the Earth simulation mandate, the more diffuse R&D resources become. Staying focused on weather-for-energy while the team is small is critical.
6. **Evaluation and trust:** Utility operators are conservative. Gaining trust for AI-generated forecasts to drive operational decisions requires extensive validation.

---

## 11. Investment Recommendation

**Verdict: Strong Positive**

Silurian combines the rare trifecta of (1) genuine technical frontier research pedigree, (2) early validated enterprise partnerships, and (3) a market where AI-driven improvement in prediction accuracy generates direct, quantifiable economic value. The Hydro-Quebec partnership with CIGRE publication sets a credibility bar that will shorten future enterprise sales cycles. The founding team's Aurora authorship is a structural advantage that competitors cannot replicate.

The primary risk - incumbent tech companies commercializing their own models - is real but manageable. Silurian's customer-specific fine-tuning creates data moats that generic foundation models cannot match without customer relationships. At a seed or Series A stage, this is a high-conviction opportunity.

---

## 10 Questions for the Founders

1. The Hydro-Quebec result (0.72 average precision for rime-ice alerts) is compelling - how does this compare to the operator's prior false-alarm rate with traditional forecasts, and what was the economic impact in terms of avoided dispatch costs?
2. What is the current commercial structure of the Hydro-Quebec relationship - paid contract, research pilot, or data-sharing agreement? What does a mature utility contract look like in terms of ACV?
3. How much proprietary data is required before GFT meaningfully outperforms a generic NWP model for a new utility customer?
4. What is Silurian's specific technical advantage today over GraphCast, AIFS, and other frontier weather models, and how does that advantage compound over time as you accumulate customer fine-tuning data?
5. What does a government contract look like (NOAA, DoD, allied weather services), and what is the timeline to first government revenue?
6. Who is the buyer in your self-serve API motion - a grid operator analyst, a software developer, or an energy trader - and how does CAC compare between self-serve and enterprise direct sales?
7. What is your current GPU infrastructure - cloud compute or owned - and how are you managing the tension between model training costs and cash runway?
8. How are you prioritizing the sequence of Earth systems to simulate beyond weather, and what is the data availability picture for each?
9. What is your specific go-to-market for catastrophe reinsurance vs. energy - do these require separate buyer personas, data requirements, and pricing models?
10. Jayesh co-authored Aurora while at Microsoft. Are there any IP ownership or non-compete considerations that could create legal friction as Silurian builds on related research?
