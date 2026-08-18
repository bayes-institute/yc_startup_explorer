import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

MEMOS = {}

MEMOS["sizeless"] = """# Investment Memo: sizeless
**Batch:** S23 | **Status:** Active | **Team:** 3 | **Location:** San Francisco / Europe (German market focus)
**Tagline:** Instant 3D Digital Twins for Smarter Real Estate -- in practice, AI-powered scan-to-documentation for underground utility infrastructure

---

## 1. Industry Reality and Underlying Pain

Underground utility construction -- trenches for district heating (Fernwaerme), gas, water, and fiber connections -- is one of the last bastions of completely manual documentation in the built environment. When a crew digs a trench to install a house connection (Hausanschluss) or lay pipe, the standard process is: the trench is dug, work is done, a separate surveying crew is dispatched (sometimes days later), they measure manually, hand-sketch or digitize into CAD, and the trench is filled. The revision documentation -- legally required in Germany and most European markets -- arrives weeks after the work is complete.

This creates several layered problems: billing is delayed because the as-built geometry is not confirmed; quality errors (wrong pipe depth, missing sleeve, wrong entry point) can only be discovered after the trench is filled, at which point remediation is extremely expensive; GPS does not function in basement areas (Kellerbereiche) where house entries occur; and separate surveying appointments represent a scheduling and cost overhead on already thin construction margins. Municipalities and utility operators carry real liability exposure if the as-built documentation is inaccurate.

The broader Tiefbau (civil engineering/underground construction) sector in Germany alone is a multi-billion euro market. German infrastructure renovation is in a decade-long acceleration phase driven by district heating expansion (Fernwaerme), fiber rollout, and network modernization mandates. Every one of those projects requires revision-compliant documentation.

---

## 2. Why This Problem Deserves a Company Now

Three things converged to make this tractable in 2023-2026:

First, iPhone Pro and comparable Android flagships now carry LiDAR sensors as standard hardware. The sensor quality is sufficient to generate centimeter-accurate point clouds without any additional hardware investment. The camera and LiDAR array that every site technician already carries in their pocket is the capture device.

Second, photogrammetry and neural 3D reconstruction algorithms (NeRF, Gaussian Splatting, and classical MVS pipelines) matured to the point where a short guided video from a handheld device can produce a metrically accurate 3D reconstruction in cloud compute time that is commercially viable. ETH Zurich, where co-founder Cornelius von Einem researched computer vision and robotics, was at the frontier of this research.

Third, German utilities and municipalities are under regulatory pressure to digitize their network documentation into modern GIS formats (ALKIS, QGIS-compatible). A product that produces GIS-ready output directly from field capture slots into a compliance workflow rather than creating an additional step.

The timing is further reinforced by labor scarcity in the Vermessung (land surveying) profession in Germany -- qualified surveyors are difficult to hire, expensive, and not scalable to the volume of trench work that infrastructure programs are generating.

---

## 3. What Customers Did Before

Before sizeless, the standard workflow was:

- Manual sketch by the site foreman immediately after installation, sometimes on paper, sometimes in a generic field app
- Separate surveying appointment (Vermessungstermin), scheduled days to weeks after trench completion
- Manual CAD entry of the measured geometry to produce a 2D revision plan (DWG/DXF)
- Integration into GIS systems by a separate office-side GIS technician

The entire cycle typically took 3-8 weeks. Billing of connection fees could not be finalized until the revision plan was complete, representing significant working capital drag for network operators. The risk of error was material -- if the foreman's sketch was wrong and the surveyor did not revisit, the as-built record could be permanently inaccurate.

Some larger utilities experimented with terrestrial laser scanners (Leica, FARO), but these cost 30,000-80,000 EUR per unit, require trained operators, and are not practical for routine per-trench documentation.

---

## 4. Product Mechanics

The sizeless workflow:

1. A site technician opens the sizeless app on an iPhone Pro and scans the open trench in a guided workflow. The process takes minutes, not an additional appointment.
2. Video and LiDAR data are uploaded to sizeless cloud infrastructure.
3. Proprietary algorithms -- developed at ETH Zurich -- reconstruct a high-resolution 3D point cloud of the trench, centimeter-accurate, capturing pipe runs, sleeves (Muffen), house entries, and foreign utilities (Fremdsparten).
4. From the point cloud, the system automatically generates: a 2D revision plan in DWG/DXF (standards-compliant for German building authority submission), a 3D model, and GIS-compatible output for import into modern network information systems.
5. The output is delivered before the trench is filled -- not weeks later.

The key technical differentiator is that the system works indoors and in basement areas (Kellerbereiche) where GPS is unavailable, which is precisely where house entries occur and where traditional surveying methods are most constrained.

The company's YC launch description mentioned "Make ML reproducible and safe," which appears to be an earlier pivot point -- the current product is firmly in the Tiefbau documentation space and the website is entirely in German, indicating a deliberate focus on the DACH market.

---

## 5. Key Wedge and Differentiation

The wedge is the Hausanschluss documentation workflow -- a narrow, well-defined task that utilities must complete for every new or renovated connection, where the pain is acute, the legal requirement is clear, and the existing solution (separate surveying appointment) is obviously inefficient.

Differentiation rests on three pillars:

- No additional hardware: iPhone Pro is sufficient, unlike competitors that require dedicated scanners or total stations. This dramatically lowers the adoption barrier.
- GPS-free accuracy in confined spaces: The ETH-developed algorithms handle indoor and basement environments where consumer photogrammetry typically fails or degrades.
- Direct-to-revision-plan output: Most 3D scanning tools produce point clouds requiring a separate CAD operator to interpret. sizeless produces the standards-compliant 2D revision plan (DWG/DXF) automatically, completing the workflow rather than adding a step.

The moat, if realized, is proprietary training data from underground infrastructure scans -- a category of 3D geometry that does not exist in public datasets and is difficult to replicate. Each customer engagement builds a richer training corpus that improves accuracy for the next customer.

---

## 6. Customer Profile

Primary buyer: network operators (Netzbetreiber) and municipal utilities (Stadtwerke) in Germany, Austria, and Switzerland managing district heating, water, gas, or fiber connection programs. These are typically medium-to-large organizations with both field construction crews and GIS/documentation departments.

Secondary buyer: civil engineering contractors (Tiefbauunternehmen) who are contractually responsible for delivering revision documentation to the utility owner. For contractors, sizeless reduces a subcontracted cost (the surveying appointment) and accelerates the billing cycle.

The German market is particularly attractive because: (a) revision documentation is legally mandated with specific format requirements; (b) the Fernwaerme expansion program is generating unprecedented volumes of new house connections; (c) DACH markets have high willingness-to-pay for precision tooling when regulatory compliance is at stake.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but the logical model for this category is SaaS with usage-based elements:

- A per-scan or per-project fee tied to output delivery (point cloud + revision plan package)
- Annual platform subscription for enterprise network operators with high-volume connection programs
- Potential integration fees for GIS system connectors (ALKIS, QGIS, ArcGIS)

The economics are favorable: the surveying appointment that sizeless replaces costs 200-500 EUR per trench (surveyor time, travel, equipment). If sizeless charges 50-150 EUR per scan with same-day delivery, the value equation is immediately positive for the customer even before accounting for the working capital improvement from faster billing.

---

## 8. Competitive Landscape

Direct competitors are limited at this specificity. The addressable substitutes are:

- Terrestrial laser scanning (Leica, FARO): Expensive hardware, trained operator required, not practical for routine per-trench work
- Photogrammetry apps (Matterport, FARO Scene): Designed for above-ground interior spaces; not purpose-built for narrow trenches or basement house entries; do not produce revision-compliant CAD output
- Manual surveying firms: The incumbent; slow, expensive, does not scale
- GIS-native utilities (Maximo, SAP PM): These capture the data once it exists but do not solve the field capture problem

The most serious future competitive risk is from construction tech platforms (Autodesk, Trimble) adding smartphone-based scanning capabilities and integrating them into existing field management products. sizeless needs to build deep workflow integration and accuracy advantages before these platforms notice the underground documentation niche.

---

## 9. Expansion Path

The natural expansion sequence:

1. Horizontal within Tiefbau: From Hausanschluesse to full trench documentation for linear infrastructure (gas mains, district heating trunk lines, sewer rehabilitation). Same scan workflow, larger project scope per customer.
2. Adjacent markets in DACH: From utilities to broader civil construction -- road substructure documentation, tunnel inspection, underground parking structures.
3. Geographic expansion within EU: The UK (regulatory equivalent), Netherlands (extensive district heating buildout), Nordics (fiber expansion). All have similar revision documentation requirements and similar surveyor scarcity.
4. Platform expansion: Once sizeless has a substantial scan dataset, the point cloud archive becomes a network intelligence asset -- predictive maintenance signals, network planning for future connections, AI-assisted conflict detection between underground utilities.

---

## 10. What Is Missing from Public Data

Key unknowns that would materially change this assessment:

- Revenue and customer count: Is this generating recurring revenue from multiple utility customers, or still in pilot/proof-of-concept? The team of 3 and German-only website suggest early stage.
- Accuracy validation: Has centimeter-level accuracy been independently validated on production trenches, including in the basement/GPS-denied environments where the claim is most differentiated?
- Regulatory approval: Have German building authorities (Bauaemter) accepted sizeless-generated revision plans, or is customer adoption conditional on pilot approvals?
- The pivot story: The YC launch title ("Make ML reproducible and safe") describes a completely different product. Understanding what happened and why the founders made this shift is critical for assessing founder-market fit and conviction.
- Competitive awareness: Are the founders aware of Trimble and Autodesk's trajectory into this space, and what is their timing view on when those platforms become a direct threat?

---

## 11. Founder Interview Questions

1. The YC launch page describes "Make ML reproducible and safe" -- a product entirely different from the current Tiefbau documentation tool. Walk us through what happened: what did you build, what did you learn, and what specifically drove the pivot to underground infrastructure scanning?

2. Your website is entirely in German, suggesting a focused DACH market approach. How many paying customers do you have today, what is your average contract size, and what does the revenue trajectory look like over the past 12 months?

3. You claim centimeter-level accuracy from an iPhone Pro scan of a trench. What is the actual error distribution across your production deployments, and has this accuracy been validated against a traditional total station or laser scanner measurement on the same site?

4. German building authorities (Bauaemter) must formally accept revision plans before trenches can be signed off. Have your generated DWG/DXF outputs been accepted by municipal authorities in production, or are customers still using your outputs as internal documentation while submitting traditional plans for regulatory purposes?

5. The Fernwaerme expansion program represents a multi-year tailwind for new house connections. Have you signed any framework agreements with Stadtwerke or Fernwaerme operators, or are you selling project-by-project?

6. Trimble and Autodesk both have smartphone-based field capture capabilities and existing enterprise relationships with utilities. What is your timeline for building a moat that is defensible before these platforms add a trench-specific workflow?

7. Your technical differentiator is GPS-free accuracy in basement environments (Kellerbereiche). How does your algorithm achieve orientation and scale without GPS, and how does performance degrade in particularly challenging conditions (very narrow trenches, low texture walls, cluttered underground environments)?

8. What does the data flywheel look like? Do your models improve with each scan you process, and are customer scan datasets contractually available to train production models?

9. sizeless has a team of 3. What are the three most critical hires you plan to make with a seed or Series A, and what is the blocking constraint on growth that headcount would unlock?

10. Is the revenue model per-scan, per-seat, or annual subscription, and what is the payback period for a typical customer relative to what they were spending on traditional surveying appointments?
"""

MEMOS["skymerse"] = """# Investment Memo: Skymerse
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
"""

MEMOS["skypher"] = """# Investment Memo: Skypher
**Batch:** W20 | **Status:** Active | **Team:** 12 (previously claimed 30+) | **Location:** New York City / Paris
**Tagline:** AI Agent for Compliance Questionnaires Automation
**Founded:** 2019

---

## 1. Industry Reality and Underlying Pain

Security questionnaires -- also known as vendor security assessments, due diligence questionnaires (DDQs), information security questionnaires (ISQs), privacy assessments, and ESG questionnaires -- are a foundational but deeply inefficient part of enterprise vendor management. Every large organization that procures software or services is required (by their compliance program, insurance underwriters, or their own customers) to assess the security posture of their vendors. This assessment typically takes the form of a questionnaire sent to the vendor, ranging from 50 to 500+ questions covering security controls, data handling practices, certifications, incident response procedures, and regulatory compliance.

From the vendor's perspective (the side Skypher serves), this is one of the most maddening recurring costs in enterprise sales and customer success. A single large enterprise customer may send a DDQ with 300 questions. The vendor must have someone -- typically a security engineer, a GRC (Governance, Risk, Compliance) analyst, or when no one else is available, an AE or CSM -- fill it out accurately and in a format acceptable to the buyer. Every answer must be sourced from internal documentation, policies, audit reports, or security team knowledge. The same questions (with slight variations) are asked by every customer. A vendor with 50 enterprise customers may respond to 50 different questionnaires per year, each consuming 10-40 hours of skilled staff time.

This problem gets worse as security frameworks proliferate. SIG (Standardized Information Gathering), CAIQ (Consensus Assessments Initiative Questionnaire), SOC 2 evidence requests, ISO 27001 supplementary questionnaires, NIST CSF assessments, GDPR Article 28 processor questionnaires, and increasingly ESG due diligence requests all overlap in content but differ in structure, format, and platform. The buyer sends via their preferred platform (OneTrust, Archer, ProcessUnity, a bespoke Excel template, or a web portal) -- the vendor must answer in whatever format the buyer demands.

The cost is not just time -- it is sales cycle drag. A deal that would close in week 4 gets delayed to week 10 because the security review is stuck waiting for questionnaire responses.

---

## 2. Why This Problem Deserves a Company Now

Skypher was founded in 2019 -- before the current LLM wave -- which means it initially built with NLP and retrieval approaches before the current AI capabilities became available. This gives the company a meaningful advantage: it has 5-7 years of production data on question patterns, answer structures, and edge cases in security questionnaire response, which can now be used to fine-tune or RAG-augment modern LLMs.

The problem has grown substantially since 2019:

- Supply chain security requirements increased dramatically after SolarWinds (2020) and Log4Shell (2021), raising the volume of security assessments per vendor
- Privacy regulation expansion (GDPR enforcement, CCPA, state-level US privacy laws, India's DPDP) added new questionnaire categories
- Cyber insurance underwriting now requires detailed vendor questionnaire responses, adding a new buyer type beyond just enterprise customers
- ESG due diligence is being added to DDQ workflows by large asset managers and procurement teams

The combination of LLMs (for accurate natural language generation of answers from source documents) and modern AI agents (for navigating complex web portals like OneTrust) makes the full-stack automation that Skypher offers newly viable at the accuracy level (96% claimed) that enterprise compliance teams require.

---

## 3. What Customers Did Before

Before Skypher, the standard process was:

- Manual: A designated person (security engineer, GRC analyst, or reluctant AE) reads each question, searches internal documentation (Google Drive, Confluence, SharePoint), drafts an answer, routes it to security leadership for approval, and submits
- Spreadsheet-based knowledge base: Some mature companies maintain a "security questionnaire bank" -- a spreadsheet of common questions and pre-approved answers. This helps for standard questions but requires constant maintenance and fails for novel or platform-specific formats
- Outsourced: Some companies hire third-party trust and assurance firms to complete questionnaires on their behalf, which is expensive and creates a dependency
- Ignored or deprioritized: Smaller companies often simply do not respond promptly, which costs them deals

The key friction points: retrieving the right source documentation, ensuring the answer accurately reflects current controls, maintaining consistency across multiple questionnaires, and navigating the varying portal interfaces that different buyers use.

---

## 4. Product Mechanics

Skypher operates on two fronts:

Reactive -- Questionnaire Automation Tool: When a vendor receives a security questionnaire (via Excel, PDF, OneTrust portal, Archer, or other platform), Skypher ingests it, maps each question to the vendor's internal knowledge base (security policies, audit reports, certifications, prior questionnaire responses), generates a draft response for each question, and presents it for review and approval before submission. The AI agent can navigate web portals (OneTrust, Archer) natively -- logging in, parsing the form interface, and submitting responses -- not just generating text.

Proactive -- Custom Trust Center: A public-facing or gated hub where the vendor publishes their security posture, certifications, and pre-answered FAQs. Buyers can access standard information without sending a formal questionnaire, reducing the total volume of inbound requests. This is similar to the model pioneered by Vanta's Trust Center product.

The 96% accuracy claim implies source-linked responses -- each generated answer is traceable to a specific internal document, allowing the security team to verify the basis and providing an audit trail. This is important for compliance: a response that cannot be traced to a policy or control is a liability.

---

## 5. Key Wedge and Differentiation

Skypher's initial wedge in 2019 was pure questionnaire response automation -- a focused, high-pain workflow that did not require convincing customers to change their overall security program. The response automation use case has a clear ROI calculation (hours saved multiplied by hourly cost of security engineer) that made it self-selling.

Differentiation today:

- Six years of production data: Questions, answers, and source document mappings from 200+ customers across multiple frameworks. This corpus is a training and benchmarking asset that new entrants cannot easily replicate.
- Portal-native AI agents: The ability to navigate OneTrust and Archer portals as a browser agent -- not just generate Word document responses -- is a meaningful capability.
- Audit-ready source linking: Enterprise compliance teams require traceability. An AI-generated answer without a source citation is not usable for an audit-defensible response.
- Market positioning: Claiming "market leader in security questionnaire response automation" with named Fortune 500 customers (Adobe, McKinsey, TeamViewer) provides social proof that accelerates sales in a trust-sensitive category.

---

## 6. Customer Profile

Current customers include:

- Fortune 500 enterprises with large security teams: Adobe, McKinsey and Company, TeamViewer, CMA CGM -- organizations that receive dozens to hundreds of DDQs per year
- High-growth tech companies: Deel, Retool, TCN -- companies scaling enterprise sales fast and needing to respond to customer security reviews without proportional headcount growth in their security/compliance functions

The buying profile: Security, GRC, or Legal teams own the purchase. The trigger is typically a deal that was delayed or lost because a questionnaire response took too long, or a new CSO/VP of Security who sees the volume of manual effort being spent on questionnaire responses.

---

## 7. Business Model and Pricing

Pricing not publicly disclosed. The category standard is annual SaaS subscription, likely structured as:

- Base platform fee for knowledge base management and AI generation engine
- Per-user or per-seat pricing for security and compliance team members accessing the tool
- Volume-based tiers for companies with high questionnaire volumes (number of questionnaires processed per year)
- Enterprise add-ons for portal integrations (OneTrust, Archer) and Trust Center hosting

Comparable public pricing from competitors (Vanta Questionnaires, Conveyor, Responsive) ranges from approximately 15,000-60,000+ USD per year for mid-market to enterprise. Given Skypher's Fortune 500 customer base, average contract values likely exceed 30,000 USD annually with enterprise deals in the 60,000-150,000 USD range.

---

## 8. Competitive Landscape

The security questionnaire automation space has become increasingly crowded since 2022:

- Vanta: Started with continuous compliance (SOC 2 automation) and added questionnaire response as a product line. Large customer base, strong brand in the SMB-to-mid-market compliance space.
- Drata: Similar to Vanta -- compliance automation platform with questionnaire response capabilities. Competing aggressively.
- Conveyor: Purpose-built for security questionnaire response and Trust Centers. Strong product focus, venture-backed, growing.
- Responsive (formerly RFPIO): RFP response automation platform that extended into DDQ/security questionnaire workflows. Large enterprise base.
- Prevalent, Archer (RSA), OneTrust: Buyer-side vendor risk management platforms that increasingly include questionnaire distribution tools.

The critical question is whether Skypher's 6-year head start and 200+ customer base is a durable moat or whether the product can be replicated quickly. In the current LLM environment, the underlying AI capability is commoditizing fast -- differentiation must come from data, integrations, and customer relationships.

---

## 9. Expansion Path

1. ESG questionnaires: ESG due diligence is becoming mandatory for large enterprise suppliers. The question-and-answer automation approach translates directly, and Skypher's existing enterprise relationships are the right channel.
2. RFP response automation: Expanding from DDQs to full RFP response (a larger market). The knowledge base and AI generation capabilities are transferable.
3. Buyer-side vendor risk management: Rather than just helping vendors respond, building tools for the buyer to analyze and score the responses they receive -- a platform play that monetizes both sides of the questionnaire transaction.
4. Compliance program automation: Using the questionnaire response knowledge base as the foundation for broader GRC automation -- policy management, control mapping, audit evidence collection.
5. Geographic expansion: The company's Paris office and European founding team position it to serve DACH, French, and broader EU markets where GDPR and DORA (Digital Operational Resilience Act) compliance requirements are intensifying.

---

## 10. What Is Missing from Public Data

- Team size discrepancy: The company description mentions "30+ people" but the YC profile lists 12. This may reflect a restructuring, layoffs, or inaccurate historical data. Current headcount is unclear and important for understanding burn rate and organizational capacity.
- Revenue trajectory: Founded in 2019 with 200+ customers -- what is the current ARR, and is it growing? A 2019-founded company with Fortune 500 customers that has not raised a disclosed venture round beyond YC is an unusual profile that warrants explanation.
- Churn and expansion data: Are the 200+ customers growing their usage, or is Skypher facing pressure from Vanta and Drata who bundle questionnaire automation into broader compliance platforms?
- Product differentiation vs. Vanta: Vanta has massive distribution through its compliance automation platform. If a prospect already has Vanta, what specifically does Skypher offer that Vanta's questionnaire module does not?
- The trust center product: How many customers have adopted the Trust Center product, and is it generating meaningful inbound questionnaire deflection?

---

## 11. Founder Interview Questions

1. You were founded in 2019 and claim 200+ customers including Adobe and McKinsey. What is your current ARR, and how has growth trended over the past 24 months as the competitive landscape (Vanta, Drata, Conveyor) has intensified?

2. The YC profile lists the team at 12, but historical descriptions referenced 30+ people. What happened to the team size, and what does the current organizational structure look like across your New York and Paris offices?

3. Vanta and Drata are offering questionnaire response automation as part of a broader compliance automation platform. When a prospect already has Vanta, what is your specific competitive argument, and what is your win rate against Vanta in competitive deals?

4. You claim 96% accuracy with source-linked, audit-ready responses. How is this accuracy measured -- against what benchmark or ground truth -- and what happens in the 4% of cases where the AI generates an inaccurate answer that gets submitted to a buyer?

5. Your portal navigation agents work with OneTrust and Archer. What is the technical approach -- browser automation, API integration, or visual AI -- and how do you handle portal UI changes that break the agent workflow?

6. The company has been operating since 2019. What financing structure supports the business today -- is the company profitable or near-profitable on its current customer base, or is it raising new capital, and if so, what is the use of funds?

7. McKinsey and Adobe are named customers. Are these enterprise agreements with multiple teams across the organization, or departmental pilots with individual teams? What does expansion within a large customer look like?

8. ESG questionnaires are growing as a category. Have you already deployed ESG questionnaire automation with any customers, and how does ESG-specific content (supply chain carbon data, DEI metrics, governance documentation) differ technically from security questionnaire content?

9. What is the biggest technical challenge in achieving consistent accuracy across the wide variety of questionnaire formats and portal interfaces you encounter, and how are you solving it?

10. Looking at the next 3 years, do you see Skypher as remaining a focused best-of-breed questionnaire automation tool, or expanding into a broader GRC platform -- and what does that strategic choice mean for who you compete with and who your buyer is?
"""

MEMOS["skyvern"] = """# Investment Memo: Skyvern
**Batch:** S23 | **Status:** Active | **Team:** 10 | **Location:** San Francisco
**Tagline:** Open Source AI Agent to Automate Browser Workflows via an API
**YC Group Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

A substantial fraction of enterprise software workflows requires humans to interact with websites that have no API: legacy vendor portals, insurance platforms, government e-filing systems, procurement marketplaces, accounts payable portals, compliance submission portals, and thousands of bespoke web applications. These workflows are typically highly repetitive, rule-driven, and low in cognitive demand -- but they are performed by humans because building reliable automation against them has historically been prohibitively difficult.

Traditional Robotic Process Automation (RPA) -- the Selenium scripts, UIPath bots, and Automation Anywhere workflows that enterprises deployed in the 2015-2022 wave -- works by recording element selectors (XPaths, CSS selectors, element IDs) and replaying the interaction sequence. This approach is brittle: every time a website updates its layout, button label, or HTML structure, the bot breaks. Enterprise RPA deployments routinely require full-time "bot maintenance" headcount whose sole job is fixing broken automations when websites change. At scale, the maintenance cost of RPA can approach or exceed the labor cost it was supposed to replace.

The specific workflows Skyvern targets are illustrative: downloading invoices from 100 different vendor portals (each behind a login, 2FA, and a unique UI), completing insurance procurement forms on carrier websites, entering data into government compliance portals, scraping product pricing from competitor websites, and filling out contact forms across lead databases. These are real workflows consuming thousands of engineer and ops-staff hours per month at mid-to-large enterprises.

The deeper pain is that APIs are not coming to fix this. The long tail of web-based workflows -- government systems, legacy enterprise portals, specialized industry platforms -- will not build developer APIs. The web UI is the de facto interface, and it will remain so for the foreseeable future.

---

## 2. Why This Problem Deserves a Company Now

Browser automation with AI vision and reasoning became viable with the convergence of:

1. Multimodal LLMs with visual understanding: GPT-4V, Claude, and Gemini can now look at a screenshot of a web page and understand the semantic meaning of UI elements -- which button is the "Submit" button, what the dropdown contains, whether a checkbox is checked -- without needing an explicit selector mapping.

2. LLM-based planning and action sequencing: Modern LLMs can take a natural language task description, observe the current state of the browser, decide what action to take next, execute it, observe the result, and iterate. This is the core agentic loop.

3. Maturation of browser control infrastructure: Playwright, Puppeteer, and similar browser automation libraries provide reliable programmatic browser control. The missing piece was the intelligence layer to drive them, not the driver itself.

Skyvern's S23 timing placed it at the first wave of companies able to credibly claim "AI-powered browser automation that does not break when the website changes" -- because the agent reads the current page rather than replaying a recorded selector. The WebVoyager benchmark (85.8% on Skyvern 2.0) provides an independent public validation of capability.

The open-source strategy compresses the timeline to enterprise credibility: by making the core product open-source, Skyvern built developer trust and community distribution that would normally require 2-3 years of enterprise sales to establish.

---

## 3. What Customers Did Before

Companies managing high-volume browser-based workflows before Skyvern chose from:

- Manual human operators: Staff hired to log into portals, download files, copy data. Accurate but expensive and does not scale.
- RPA scripts (UIPath, Automation Anywhere, Blue Prism): Recorded browser automation that works until the website changes, then requires maintenance. Enterprise RPA deployments have high total cost of ownership including platform licensing, professional services for implementation, and ongoing maintenance.
- Custom Selenium/Playwright scripts: Cheaper than enterprise RPA but equally brittle, requires engineering time to build and maintain, and does not scale across many different target websites without proportional engineering effort.
- Vendor-specific APIs (when available): The ideal solution, but unavailable for the long tail of portals and legacy systems.
- Screen-scraping services: Third-party scraping APIs for data extraction use cases, but these are typically limited to data retrieval and cannot execute multi-step transactional workflows.

---

## 4. Product Mechanics

Skyvern's architecture:

- A natural language task description is provided via API or UI: "Log into the portal with these credentials, navigate to the Invoices section, download all invoices from the past 90 days, and return them as PDFs."
- Skyvern launches a browser session (using a rebuilt Playwright foundation -- Rustwright -- that is 70% lighter in memory and 2.55x faster).
- At each step, the agent takes a screenshot, passes it to an LLM with vision capabilities alongside the task context, receives an action (click, type, scroll, wait, extract), executes it, and iterates.
- The agent handles authentication complexity natively: CAPTCHA solving (built-in, no third-party service), 2FA and TOTP authentication flows, and proxy network routing (residential and datacenter proxies at country/state/zip-code granularity).
- Every run produces an explainability log: a summary of each action taken and the AI's reasoning, enabling humans to audit and debug automations.
- Data extraction returns structured output in JSON or CSV.

The open-source model (GitHub-hosted) allows self-hosted deployment for enterprises with data residency requirements, while Skyvern Cloud provides managed infrastructure.

Additional capability layers:
- Skyvern MCP Server: Allows other AI agents (Claude, GPT-based agents) to use Skyvern as a browser control tool -- positioning Skyvern as infrastructure in multi-agent stacks.
- Contact Form Agent: Purpose-built workflow for outbound sales/lead gen -- automating form submissions across directories and platforms at scale.
- Web Bench: A public benchmark for comparing AI browser agents -- a community/credibility asset.

---

## 5. Key Wedge and Differentiation

The wedge is the accounts payable / invoice download workflow: finance teams at companies with hundreds of vendor portals need to download invoices monthly, and this is a repetitive, high-frequency, clearly defined task where the cost of error (missed invoice, wrong period, wrong vendor) is measurable and the time savings are immediate.

Differentiation:

- Vision-first, selector-free: Skyvern's agent reads the current page state visually rather than relying on fragile selectors. This is the fundamental architectural differentiation from all legacy RPA approaches.
- Open source core: Developer trust, self-hosting option, and community-driven discovery are advantages that enterprise RPA vendors cannot replicate without hollowing out their licensing business.
- Rustwright: A custom Rust-based rewrite of Playwright that uses 70% less memory and runs 2.55x faster. This is a genuine infrastructure investment that lowers the cost per task and improves scalability.
- MCP integration: Positioning Skyvern as a browser control tool callable by other AI agents captures a rapidly growing market segment as multi-agent architectures become the norm.
- Benchmark leadership: 85.8% on WebVoyager is a public, verifiable claim. Benchmark performance in AI products functions as a proxy for real-world reliability.

---

## 6. Customer Profile

Primary buyers:
- Finance/AP teams at mid-market and enterprise companies managing multi-vendor invoice downloads and accounts payable workflows
- Procurement teams needing to collect quotes, check pricing, or submit orders across non-API procurement portals
- Sales/marketing teams using contact form automation for outbound lead generation
- Engineering teams that previously built and maintained custom Selenium scripts and want to replace them with an AI-native solution
- Insurance operations teams completing coverage applications, policy renewals, and claims submissions on carrier websites

Secondary buyers:
- AI application developers who need a browser control layer for their agents (MCP integration)
- Data teams doing competitive intelligence, pricing scraping, or public records collection

The open-source model means Skyvern has a developer adoption curve distinct from traditional enterprise software -- developers self-onboard, build internal tools, and then advocate for the managed cloud product to their organizations.

---

## 7. Business Model and Pricing

Pricing not publicly disclosed. The logical model:

- Open source self-hosted: Free, community-supported. Generates developer adoption and GitHub stars (distribution) rather than revenue. Converts to cloud via convenience and managed infrastructure.
- Skyvern Cloud: Usage-based pricing per task or per minute of browser session. Aligns cost directly with value delivered -- each task run corresponds to a workflow automation event.
- Enterprise contracts: Annual commitments for high-volume customers with SLA, support, and potentially dedicated infrastructure.

The open-source strategy is analogous to MongoDB, Elastic, or HashiCorp: build developer love with the OSS product, monetize at scale with the managed cloud offering and enterprise contracts. The risk of this model is OSS commoditization, but the managed service convenience and specialized capabilities (CAPTCHA, 2FA, proxy networks) create sufficient lock-in.

---

## 8. Competitive Landscape

- UIPath, Automation Anywhere, Blue Prism: Legacy enterprise RPA. Large installed bases, high switching costs, but architecturally brittle. Moving toward AI features but starting from a selector-based foundation.
- Microsoft Power Automate: Deep enterprise distribution through Microsoft 365. Adding AI features (Copilot Studio). The most dangerous incumbent for mid-market customers already in the Microsoft ecosystem.
- Browserbase: Developer-focused browser infrastructure company. More infrastructure than agent -- Skyvern could use Browserbase as a substrate.
- Operator (OpenAI): OpenAI's browser agent product. Massive distribution risk if OpenAI pushes hard into enterprise workflow automation.
- Claude Computer Use (Anthropic): Anthropic's computer use capability allows Claude to control browsers directly. Skyvern's MCP integration positions it as a layer that Claude can call, which is complementary for now -- but Anthropic expanding this into a standalone workflow product is a threat.
- Stagehand (Browserbase), MultiOn: AI browser agent startups in the same category with different architectural choices.
- Bardeen, Make (Integromat), Zapier: No-code automation platforms extending toward AI-driven browser steps.

The existential competitive risk is that OpenAI or Anthropic decide to compete directly in browser workflow automation with their massive model distribution advantage. Skyvern's defense must be: specialization (better at enterprise-grade reliability, CAPTCHA/2FA/proxy handling), open-source community, and integration depth within enterprise workflows.

---

## 9. Expansion Path

1. MCP ecosystem growth: As multi-agent AI architectures proliferate, Skyvern as the browser control tool callable by any AI agent becomes platform infrastructure. Every new AI agent framework that integrates Skyvern increases distribution without direct sales.
2. Vertical workflow specialization: Building purpose-built agents for specific high-value workflows -- insurance procurement automation, government filing, healthcare portal interactions -- where reliability requirements are highest and willingness-to-pay is largest.
3. Enterprise RPA replacement program: Positioning against UIPath/AA enterprise contracts as they come up for renewal. The total cost of ownership argument (no maintenance, resilient to UI changes) is compelling for enterprises with high bot maintenance costs.
4. Data extraction as a standalone product: The structured data extraction capability (JSON/CSV output from any website) is a product in its own right for data teams doing pricing intelligence, competitive analysis, and public records research.
5. Agentic workflow platform: Moving up the stack from task execution to workflow orchestration -- where Skyvern manages multi-step processes that combine browser automation with structured data outputs, document processing, and downstream system writes.

---

## 10. What Is Missing from Public Data

- Revenue and growth trajectory: Multiple launches indicate an active product and engineering team, but revenue figures and customer count are undisclosed. GitHub stars and developer community size provide a proxy but not a revenue signal.
- Enterprise contract depth: The open-source model means the GitHub community does not translate directly to paying customers. What is the conversion rate from OSS self-hosted to Skyvern Cloud, and what are the largest contract sizes?
- Reliability at scale: 85.8% on WebVoyager is state-of-the-art, but enterprise workflows require much higher reliability. How does Skyvern perform on the specific workflows customers actually run rather than the benchmark's general web navigation tasks?
- Rustwright status: The Rust Playwright rewrite is listed as a YC launch. Is it production-ready and powering Skyvern's own infrastructure, or still in testing?
- OpenAI/Anthropic competitive response: Has Skyvern seen customer behavior change following Operator and Computer Use launches?

---

## 11. Founder Interview Questions

1. You have an open-source GitHub repo with meaningful community engagement and multiple YC launches. What is the current Skyvern Cloud ARR, and what does the conversion funnel from OSS self-hosted users to paying cloud customers look like?

2. WebVoyager benchmark at 85.8% is impressive for web navigation in general. But enterprise workflows like multi-vendor invoice download or insurance form completion require much higher task completion reliability. What is your measured task completion rate on your top 3 highest-volume production workflows?

3. OpenAI Operator and Anthropic Computer Use are both moving into browser automation. Your MCP server positions Skyvern as a tool that Claude can call, which is complementary today. How does your positioning change if Anthropic decides to compete directly in enterprise workflow automation?

4. Rustwright -- your Rust rewrite of Playwright -- claims 70% memory reduction and 2.55x speed improvement. Is this powering your production infrastructure today, and what did the rewrite require in engineering time relative to its operational benefit?

5. The accounts payable use case (downloading invoices from hundreds of vendor portals) is your lead wedge. How many of your enterprise customers are using Skyvern primarily for AP automation, and what is the average number of portals per customer that you are automating?

6. CAPTCHA solving and 2FA handling are described as built-in. CAPTCHA providers (hCaptcha, reCAPTCHA) actively work to detect and block automated solving. What is your current solve rate across the major CAPTCHA providers, and how do you handle escalating arms-race dynamics?

7. What is the biggest category of workflows where Skyvern currently fails or has unacceptably low task completion rates, and what is the technical blocker?

8. The founders came from ML platform roles at Faire and Gopuff. How does that background specifically inform the product and GTM strategy for Skyvern, beyond general technical credibility?

9. What does "explainable AI" mean in practice for your enterprise customers -- are they actually reviewing the action-by-action logs, or is it primarily a sales feature that reduces buying concern without being used in production?

10. What is the revenue model decision you are optimizing for: usage-based pricing that scales with automation volume, or annual enterprise contracts that provide predictable revenue? And which model are your best customers actually on?
"""

MEMOS["skyways"] = """# Investment Memo: Skyways
**Batch:** S17 | **Status:** Active | **Team:** 33 | **Location:** Austin, TX
**Tagline:** Creating a new form of air transportation to advance our civilization
**YC Group Partner:** Brad Flora
**Founded:** 2017

---

## 1. Industry Reality and Underlying Pain

The logistics and supply chain challenges in environments that are remote, hostile, or structurally inaccessible to conventional transportation represent a large and persistent problem. In oil and gas exploration, offshore platforms, remote drilling sites, and pipeline inspection points require regular delivery of equipment, parts, samples, and supplies. In military and defense contexts, forward operating bases, maritime vessels, and contested terrain require resupply that is dangerous for human operators and limited by road, rail, or conventional aircraft constraints.

Existing solutions for long-range logistics in these environments are: crewed helicopters (expensive, weather-limited, human risk), small-payload consumer drones (range and payload limited -- typically under 5 km and under 5 kg useful payload), and logistics vessels or ground vehicles (slow, restricted to navigable waterways or road networks, often unavailable in truly remote terrain).

The gap -- long-range, heavy-payload, fully autonomous drone logistics -- has been a stated objective of defense programs (DARPA, various NATO equivalents) and commercial logistics companies for years. Skyways' positioning in this gap is the core thesis.

In oil and gas: an offshore platform that cannot drill because a part was not delivered on time costs tens of thousands of dollars per hour in downtime. Sending a helicopter into a storm or hostile environment puts crew at risk. Stockpiling critical parts at remote sites ties up expensive inventory as a buffer against delivery delays.

In military and defense: ground convoys face IED and ambush risk. Crewed resupply flights expose pilots to hostile fire and detection. Pre-positioned supply depots reduce operational flexibility and require accurate advance intelligence of operational needs.

---

## 2. Why This Problem Deserves a Company Now

Skyways was founded in 2017, placing it among the earliest YC-backed drone companies. The market timing has shifted substantially since then.

The defense context has changed dramatically. The use of autonomous and remotely piloted logistics drones in active military operations (most visibly in the Russia-Ukraine conflict since 2022) has compressed the timeline from "military drone future" to "military drone present." Both adversarial and allied military organizations have demonstrated at scale that autonomous aerial logistics, reconnaissance, and strike capabilities are now operationally relevant. This creates urgent procurement demand in the defense sector that did not exist when Skyways founded.

On the commercial side, the FAA's BVLOS (Beyond Visual Line of Sight) regulatory framework for commercial drone operations has matured substantially since 2017. The Part 135 air carrier certification path for drone operators is now established. Companies like Wing (Alphabet) and Zipline have obtained commercial operating authority, validating that the regulatory path is real.

Battery energy density, motor efficiency, and autonomous navigation stack maturity (particularly in GPS-denied environments) have improved enough that long-range heavy-payload autonomous flight is no longer a research challenge -- it is an engineering and certification challenge.

Skyways has had 9 years to develop its aircraft and navigate the regulatory environment, which is both an advantage (mature product) and a concern (9 years is a long time to still be in active development without disclosed commercial traction).

---

## 3. What Customers Did Before

In oil and gas operations:
- Crewed helicopter flights for parts and sample delivery at approximately 2,000-5,000 USD per flight hour
- Marine supply vessels for offshore platform resupply on multi-day schedules
- Stockpiling of critical parts at remote sites to buffer against delivery delays -- expensive working capital tied up in inventory
- In some cases, operations curtailed or delayed because a needed component could not be delivered in time

In military and defense:
- Crewed resupply flights (helicopters, fixed-wing) with associated human risk and operational signature
- Ground convoys with IED and ambush risk
- Pre-positioned supply depots that reduce flexibility and require advance intelligence of operational needs

The shared pain across both verticals: the delivery mechanism is either expensive, slow, limited by geography, or puts human operators at risk in situations where autonomous delivery would be equally effective and substantially safer.

---

## 4. Product Mechanics

Public information on Skyways' aircraft specifications is limited, but the available data indicates:

- Two distinct aircraft models: V2 and V3 B2 -- suggesting an iterative development program with at least two generations of hardware
- Design focus: long range and heavy payload, differentiated from consumer drone competitors (DJI, Skydio) that optimize for short-range surveillance or small package delivery
- Autonomous operation: "unmanned aircraft fleet" implies full autonomous navigation without an onboard pilot, though a remote operator may be in the supervisory loop
- Target environments: "harshest environments" -- offshore, remote terrain, weather conditions that ground crewed aircraft
- Custom solutions model: "First we listen, then we deliver" with customer discovery emphasis, suggesting a solutions-engineering approach rather than a catalog product

The company's website describes V2 and V3 B2 as distinct configurations, which may imply different payload/range tradeoffs optimized for different customer use cases.

---

## 5. Key Wedge and Differentiation

The differentiation thesis:

- Range and payload combination: Consumer drones max out at roughly 5 km range and 2-5 kg payload. Military-grade UAS (Predator, Reaper) are large, expensive, and require runway infrastructure. Skyways appears to target the gap: meaningful payload at ranges sufficient for offshore platform resupply or remote site delivery.
- Harsh environment capability: Operating in marine environments, offshore conditions, industrial sites, and GPS-degraded areas requires specific engineering choices (redundant navigation, weather-hardened airframe, marine-corrosion resistance) not present in consumer platforms.
- Nine years of development: Hardware iteration cycles in aerospace are long. Skyways' multi-generational development timeline may represent a technical lead in airframe, autonomy stack, or regulatory positioning that newer entrants cannot quickly replicate.
- Defense credibility: A YC S17 company still operating with a team of 33 and a defense/oil and gas customer focus in 2026 is likely generating some revenue. The question is whether the company has validated the defense procurement path.

---

## 6. Customer Profile

Two named verticals:

Oil and Gas: Offshore platforms (most interested in emergency parts delivery and fluid sample transport), remote drilling and production sites in challenging geography (Arctic, deep jungle, mountainous regions), pipeline inspection and monitoring programs. Decision maker: VP Operations or Supply Chain at E&P companies; HSE (Health, Safety, Environment) leadership for drone operations.

Military and Defense: Forward deployed units needing autonomous resupply, maritime/naval logistics for vessel-to-vessel or shore-to-vessel delivery, special operations logistics where human exposure is a concern. Decision maker: Defense procurement programs (DARPA, Army Futures Command, SOCOM, NATO equivalents). Sales cycle: years-long, but contract sizes are very large.

Secondary commercial potential:
- Offshore wind farm inspection and component delivery
- Mining operations in remote locations (Atacama, Arctic, Australian Outback)
- Humanitarian logistics (the "advance civilization" framing aligns with disaster relief and last-mile delivery in underserved geographies)

---

## 7. Business Model and Pricing

Skyways is almost certainly not operating a consumer subscription model. The likely models:

- Defense contract (R&D and production): SBIR/STTR contracts for development; OT (Other Transaction Authority) contracts for prototype acquisition; FAR-based production contracts for fleet procurement. These can be very large (10M-100M+ USD) but require multi-year sales cycles.
- Commercial service contracts: Flight-as-a-service for oil and gas operators -- per-flight or per-period pricing rather than aircraft sale. This reduces customer adoption friction and generates recurring revenue.
- Aircraft sale and support: Sale of aircraft units to qualified operators with ongoing maintenance, software, and support contracts.

The "solutions-oriented" language suggests consultative selling and custom configuration rather than off-the-shelf product sales, consistent with early commercial drone companies that sell solutions to sophisticated customers.

---

## 8. Competitive Landscape

The long-range autonomous logistics drone space is increasingly competitive:

- Zipline: The most advanced commercial drone delivery company globally. Scaled to billions of packages delivered for healthcare, retail (Walmart partnership), and government logistics. Optimized for lighter payloads and population center delivery rather than industrial/defense.
- Shield AI: Defense-focused autonomous aircraft company. Well-funded, strong Pentagon relationships. Focused on autonomous combat aircraft (V-BAT, Hivemind platform) more than logistics.
- Joby, Archer, Lilium: eVTOL companies focused on passenger mobility, not logistics. Different market but competing for regulatory bandwidth.
- DJI (enterprise division): DJI's enterprise drones (Matrice series) are widely used in oil and gas inspection. Limited range and payload relative to Skyways' target, but massive distribution and customer familiarity.
- Kratos Defense: Defense UAS company focused on attritable UAVs, not logistics.

The direct competitive set for "long-range, heavy-payload, harsh environment autonomous logistics" is less crowded, but defense procurement timelines mean the competitive winner is not always the best technology -- it is the company with the right program relationships and certification credentials.

---

## 9. Expansion Path

1. Defense scaling: If Skyways has established an initial DOD or allied military contract, scaling production to meet program procurement needs is the primary near-term growth lever.
2. Commercial oil and gas expansion: From pilot programs to framework agreements with major E&P companies (ExxonMobil, Shell, Chevron, BP) for regular resupply operations on offshore assets.
3. Offshore wind: Offshore wind farms are multiplying in the North Sea, East Coast US, and elsewhere. Turbine inspection, component delivery, and crew transport to offshore sites is a large and growing logistics need.
4. Geographic expansion of operations: Certification is jurisdiction-specific -- FAA Part 135, EASA, CAA (UK), Transport Canada. Skyways' operational approvals in one jurisdiction do not automatically apply elsewhere.
5. Fleet scaling: The stated objective is "the largest unmanned aircraft fleet in the world." Fleet scale creates operational cost advantages, data advantages (more flight hours yields a better autonomy stack), and potential for network effects in logistics capacity.

---

## 10. What Is Missing from Public Data

This is the most opaque company in this set relative to its maturity (founded 2017, now 2026 -- nine years of operation):

- Revenue and customer status: Nine years of operation with a team of 33 suggests the company is generating some revenue, but nothing is disclosed publicly. Are there paying commercial customers, active defense contracts, or is the company still in development/testing?
- Aircraft certification status: Has the V2 or V3 B2 achieved FAA airworthiness certification, type certificate, or operational approval?
- Payload and range specifications: Public materials do not disclose the actual payload capacity or operational range of either aircraft model. These are the fundamental metrics for evaluating product-market fit.
- Defense contract status: Has Skyways received SBIR awards, OT contracts, or production contracts from any DOD component or allied military? Defense contract awards are sometimes publicly disclosed through SAM.gov.
- Financing history: The Crunchbase profile is sparse. Has Skyways raised venture capital beyond YC, taken on debt, or won non-dilutive government grants? Nine years of hardware development with a 33-person team requires significant capital.

---

## 11. Founder Interview Questions

1. Skyways was founded in 2017 -- nine years ago. Where is the company today in terms of revenue: do you have paying commercial customers in oil and gas or military/defense, and what does the revenue trajectory look like over the past 3 years?

2. The V2 and V3 B2 aircraft are described on the website. What are the actual payload capacity and operational range specifications for each aircraft, and how do these compare to the requirements you hear from your target oil and gas and military customers?

3. Regulatory certification is the critical gating factor for commercial drone operations. What is the FAA certification status of your aircraft, do you hold any Part 135 or special airworthiness certificates for commercial operation, and what is the timeline to full operational approval?

4. The defense market for autonomous logistics is developing rapidly following the demonstration of autonomous aerial systems in active conflict zones. Have you won any DOD contracts -- SBIR, OT authority, or production -- and what is your specific penetration strategy into defense procurement?

5. You describe Skyways as building the "largest unmanned aircraft fleet in the world." Is this a description of your current state, a near-term target, or an aspirational long-range vision -- and how many aircraft are currently built and operational?

6. Zipline has achieved billions of package deliveries for lighter payloads in healthcare and retail. How is Skyways differentiated from Zipline in technical capability, and have you directly competed for any customer programs where Zipline was also evaluated?

7. The oil and gas market for drone logistics has been "emerging" for a decade. What specific use cases have you actually deployed in oil and gas, who is the customer, and what operational data do you have from real-world deployments in harsh environments?

8. Hardware startups require significant capital. What is Skyways' current financial position -- how much runway do you have, what was your last financing event, and are you profitable or approaching profitability on your current contracts?

9. The company has a team of 33 -- relatively small for hardware aerospace development. What are your most critical near-term hires, and what capability gaps does the current team have relative to the next phase of scaling production?

10. The tagline "creating a new form of air transportation to advance our civilization" is aspirational. What does the realistic 5-year version of Skyways look like -- what markets, what customer types, what operational scale -- and what is the most critical assumption that, if wrong, would mean the company cannot reach that outcome?
"""

for slug, content in MEMOS.items():
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.lstrip("\n"))
    print(f"Written: {slug}/analysis.md ({len(content):,} chars)")

print("All done.")
