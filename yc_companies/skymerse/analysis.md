# Investment Memo: Skymerse
**Batch:** S26 | **Status:** Active | **Founded:** 2025 | **Location:** San Francisco
**Tagline:** Autopilot for Flight Operations
**YC Group Partner:** Gustaf Alstromer

---

## 1. Industry Reality and Underlying Pain

Airline flight operations sit at the intersection of safety criticality and data complexity in a way that very few industries match. Before a single flight departs, a dispatcher or flight operations officer must synthesize: NOTAMs (Notices to Air Missions -- real-time notices about runway closures, airspace restrictions, navigation aid outages, wildlife hazards, and dozens of other variables), meteorological reports and forecasts (METAR, TAF, SIGMETs), aircraft performance limits for the specific airframe and fuel load, airport-specific procedures (SIDs, STARs, approach minima), operator-specific company procedures, Rescue and Fire Fighting Service (RFFS) requirements, and regulatory constraints that vary by authority (FAA, EASA, ICAO, national CAAs).

Skymerse claims 3 hours of flight planning per flight. This is plausible for complex international operations: dispatchers at large carriers are routinely managing dozens of active flights simultaneously while processing NOTAM feeds that can contain hundreds of raw notices per day, many of which are irrelevant to any specific operation, some of which are critically relevant but buried in verbose, code-heavy text. A single missed NOTAM contributed to several high-profile incidents and runway excursions. The cognitive and time burden is not a process efficiency problem -- it is a safety-critical information processing problem dressed up as a process efficiency problem.

The fragmentation is structural: NOTAMs come in NATO-standard coded text from airport authorities worldwide; weather comes from national meteorological services in their own formats; aircraft performance data sits in operators' electronic OFP (Operational Flight Plan) systems; AIP (Aeronautical Information Publication) amendments are published by national aviation authorities on varying schedules. No single system currently ingests all of these, understands their meaning in operational context, and returns a decision-ready verdict.

---

## 2. Why This Problem Deserves a Company Now

The enabling condition is the maturation of large language models capable of understanding structured aeronautical text -- not just retrieving it. NOTAMs in particular are written in a coded quasi-language (ICAO format) that requires domain knowledge to parse. Generic LLMs can approximate interpretation but make errors on edge cases that are operationally significant. Skymerse claims to be building "specialized aeronautical models" -- trained on the data, constraints, and procedures specific to aviation -- which is the core technical thesis.

Three additional factors reinforce timing:

First, EASA and the FAA are both actively pursuing digital NOTAM modernization (SWIM -- System Wide Information Management), which will increase the volume and real-time frequency of aeronautical data feeds. More data increases the cognitive load that automation must relieve.

Second, the global airline industry returned to near-peak capacity utilization post-pandemic and is experiencing dispatcher and operations controller workforce pressure. Experienced dispatchers are expensive, hard to train, and in short supply relative to fleet growth plans of LCCs in Asia and the Middle East.

Third, the Electronic Flight Bag (EFB) generation of pilots is now the norm. The cockpit is already digital -- the question is whether the information flowing into the cockpit is pre-processed intelligence or raw data. Skymerse's "no-chart operations" framing positions the product as the logical next step in cockpit digitization.

The founder's background is directly relevant: Damian Szumski is a licensed flight dispatcher and former Product Owner at the Flightradar24 API, which is the largest consumer-facing aviation data product in the world. He has seen both sides of the data problem -- the raw feeds and the operational context -- and has credibility with airline customers that a pure software engineer would not have.

---

## 3. What Customers Did Before

Flight operations teams before Skymerse:

- Received raw NOTAM feeds from subscribed data providers (Jeppesen, Lido/Lufthansa Systems, Navtech, or national ANSPs directly)
- Dispatchers manually read and filtered relevant NOTAMs for each flight's route, departure and destination airport, and alternate airports
- Cross-referenced NOTAM content against aircraft type limitations, fuel loads, and regulatory minimums -- a cognitive task requiring significant expertise
- Produced an Operational Flight Plan (OFP) -- typically in a legacy system like Lido, Sabre AirCentre, or Jeppesen FliteDeck Pro
- Briefed pilots who then re-reviewed the same NOTAMs and weather in the cockpit pre-flight briefing, duplicating significant effort

The OCC (Operations Control Center) monitoring function is a separate process: operations controllers watch live flight data, receive new NOTAMs and weather updates in flight, and must manually assess which in-flight flights are affected. This assessment is time-sensitive and error-prone during irregular operations (IROPS) when many flights are simultaneously disrupted.

Notamify, Skymerse's first product, provided structured, flight-specific NOTAM briefings -- a focused automation of one step in this chain. The company is now extending the same model to the entire dispatch-to-cockpit workflow.

---

## 4. Product Mechanics

Skymerse operates as a vertical AI stack for flight operations:

Notamify (GA product): Ingests raw NOTAM feeds, interprets each notice using specialized aeronautical models, structures the operational meaning (what is affected, when, where, for what aircraft), and delivers flight-specific briefings to airline customers and pilots. Replaces manual NOTAM review.

Skymerse Flight Intelligence (platform in development): A decision layer that ingests the full operational picture -- schedule, live NOTAMs, weather, aircraft type constraints, RFFS requirements, operator procedures -- and returns per-flight verdicts for each flight in the schedule. The platform supports both dispatcher-in-the-loop approval and, longer term, the autopilot model described in the tagline.

OCC monitoring integration: Real-time assessment of in-flight impact when new constraints arrive -- which flights are affected by a runway closure, weather cell, or ATC restriction, prioritized by decision urgency.

The architecture described is a "common aeronautical model" -- a shared understanding of the operational context that persists across the flight lifecycle rather than rebuilding it at each handoff (planning, dispatch, OCC monitoring, cockpit briefing). This handoff inefficiency is a real cost: the same NOTAM may be read and interpreted four separate times by four different roles.

---

## 5. Key Wedge and Differentiation

The wedge is NOTAM interpretation -- the narrowest, most universally painful, and most legally defensible sub-problem in the flight operations domain. Every airline deals with NOTAMs. The ICAO NOTAM format is universally unloved. Automating NOTAM briefings does not require regulatory approval to replace any mandatory human function -- it augments the dispatcher's or pilot's review rather than replacing it. This makes commercial entry far easier than trying to automate the full dispatch process from day one.

Differentiation:

- Domain-specific models: Generic LLMs misinterpret aeronautical codes, abbreviations, and conditional logic. Models trained specifically on aeronautical information, AIP content, and historical flight operations data will be more reliable for edge cases.
- Operational context: The key claim is that Skymerse's system understands constraints in the context of a specific flight's route, aircraft, and operator, not in isolation. This contextual reasoning is what turns a NOTAM interpreter into a decision support tool.
- Founder credibility: A licensed flight dispatcher building for flight dispatchers has domain access, customer trust, and product intuition that software-first competitors lack.

---

## 6. Customer Profile

Primary buyers:
- Airline flight operations departments (dispatchers, flight operations officers): At regional and medium-size carriers where dispatcher-to-flight ratios are most stretched. Large legacy carriers have existing long-term contracts with Jeppesen and Lido and are slower to switch.
- Business aviation operators and FBOs: Smaller operations with no dedicated dispatch infrastructure who need decision support without hiring a full operations team.
- Cargo operators: High-frequency, systematic operations where volume-per-dispatcher is highest and automation value is most concentrated.

Secondary buyers:
- Aviation training organizations: For dispatcher and pilot training on NOTAM interpretation.
- Military aviation units: Where NOTAM interpretation burden for complex mission planning is significant.

The product description specifically calls out "thousands of pilots and aviation professionals" using Notamify today, suggesting meaningful B2C or prosumer traction alongside B2B airline contracts.

---

## 7. Business Model and Pricing

Pricing not publicly disclosed. The logical model for this space:

- Notamify (current): Per-seat SaaS for pilots and dispatchers accessing the briefing tool; potentially enterprise licensing for airlines with volume commitments.
- Skymerse Flight Intelligence (planned): Per-flight or per-departure pricing for enterprise airlines -- aligned with the operational unit of value. A carrier operating 200 departures per day would pay based on flights processed, not seats licensed.
- Data and API licensing: Aviation data providers have long charged premium prices for processed aeronautical data. Skymerse could pursue API-based revenue from EFB developers, OFP systems, or ACARS data vendors who want the interpretive layer without building it.

The high-value enterprise contract is with airlines' flight operations procurement -- typically multi-year, with integration requirements (connectivity to OFP systems, ACARS, EFB platforms). Sales cycles are long but contract values are significant.

---

## 8. Competitive Landscape

- Jeppesen (Boeing subsidiary): The dominant player in aeronautical data and flight planning. Deep airline relationships, legacy system integration, strong regulatory credibility. Not known for AI innovation speed. A sleeping giant that could accelerate if the Skymerse approach gains validation.
- Lido/Lufthansa Systems: Second major flight planning platform. Similar profile to Jeppesen -- enterprise relationships, slow product cycles.
- Navtech: Smaller, agile aeronautical data provider. Could move faster than Jeppesen/Lido.
- SITA: Aviation IT infrastructure provider with OCC and flight monitoring tools. Focused on larger carriers.
- Startups: Several AI-aviation startups are working adjacent problems, but the NOTAM-to-decision workflow appears undercrowded at this specificity.

The key competitive risk is not a startup -- it is Jeppesen or Lido acquiring or replicating the AI interpretation layer and bundling it into existing platform contracts. Skymerse's defense must be model quality (demonstrably better at edge cases), integration speed, and customer relationships built before these incumbents react.

---

## 9. Expansion Path

1. Notamify to full dispatch automation: Extend the NOTAM intelligence layer to integrate weather, aircraft performance, and OFP generation -- the full dispatch package.
2. Cockpit integration: Partner with EFB platform providers (Jeppesen FliteDeck, Aviobook, ForeFlight) to deliver in-flight decision support directly in the cockpit. This is the "no-chart operations" vision.
3. OCC live monitoring: Real-time disruption assessment for operations controllers managing irregular operations -- the highest-value use case during IROPS where decision speed directly affects passenger experience and airline cost.
4. Geographic expansion: EASA and FAA markets first (English-language NOTAMs), then ICAO Annex 15 jurisdictions with non-English AIPs (requires multilingual model training).
5. Regulatory certification path: Long-term, pursuing some form of regulatory recognition of AI-generated operational assessments. This is a 5-10 year play but creates a category-defining moat.

---

## 10. What Is Missing from Public Data

- Notamify revenue and customer count: How many airline customers (not just pilots) are paying, and what is the revenue run rate?
- Model accuracy benchmarks: Has Skymerse published or validated error rates for NOTAM interpretation against ground truth from experienced dispatchers? What is the miss rate on safety-relevant NOTAMs?
- Regulatory dialogue: Has Skymerse engaged with EASA or FAA on what role AI-generated operational assessments can play in dispatch documentation?
- Data licensing: NOTAMs are published by ANSPs (Air Navigation Service Providers). Some ANSPs charge for commercial distribution rights. What data licensing agreements does Skymerse have?
- Partnership status with OFP systems: Is Skymerse integrated with any major OFP platform, or is it a standalone interface that dispatchers use in parallel with existing tools?

---

## 11. Founder Interview Questions

1. Notamify currently serves airline customers and thousands of pilots. What is the revenue breakdown between B2B airline contracts and individual pilot/professional subscriptions, and which customer segment is driving the majority of the recurring revenue?

2. The safety-critical nature of aviation operations means that a missed or misinterpreted NOTAM could contribute to an incident. How does Skymerse handle liability -- contractually and technically -- for cases where an AI-generated flight assessment is incorrect?

3. Jeppesen and Lido have deep enterprise contracts with major carriers that include flight planning and NOTAM distribution. How do you win within an airline that already has a Jeppesen or Lido contract, and have you displaced any of these incumbents with an airline customer?

4. You describe building "specialized aeronautical models." What specific training data and fine-tuning approaches differentiate your models from a general-purpose LLM applied to NOTAM text, and what is your current measurable accuracy advantage on a standard NOTAM interpretation benchmark?

5. Your founder is a licensed flight dispatcher, which is a genuine advantage in customer access. What is your sales motion today -- who specifically in the airline hierarchy initiates the purchasing conversation, and what is the average sales cycle?

6. EASA's SWIM initiative and the FAA's NextGen data modernization program will change how aeronautical data is distributed over the next 5-10 years. Is Skymerse's architecture designed to work with SWIM FIXM/AIXM data formats, and does the regulatory modernization accelerate or threaten your roadmap?

7. What happens when Jeppesen announces an AI NOTAM interpretation feature? What specifically in Skymerse's approach cannot be replicated quickly by a well-resourced incumbent with existing data licensing and airline relationships?

8. You are currently in S26 (Summer 2026). What does the product look like at the end of 2027, and what revenue milestone would make you confident in the Series A thesis?

9. "No-chart operations" implies the crew acts on Skymerse verdicts without independently reviewing source material. What is the certification or regulatory path to getting a CAA to accept this operational model, and have you spoken with any regulatory body about what that path looks like?

10. What does the data flywheel look like at scale -- does Skymerse's model improve measurably as it processes more flights, and do airline customers contractually permit use of their operational data for model training?
