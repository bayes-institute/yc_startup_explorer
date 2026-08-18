# Investment Memo: Daqstra

**Batch:** YC S26 | **Stage:** Pre-seed | **Location:** San Francisco, CA | **Team:** 3  
**Website:** https://www.daqstra.com | **Memo Date:** August 2026

---

## 1. Executive Summary

Daqstra is building the AI-native orchestration and observability layer for physical R&D test infrastructure. The company targets aerospace, energy, and robotics teams whose test campaigns are bottlenecked by fragmented hardware, siloed data, and manual configuration workflows. The three-component platform -- Edge (hardware connectivity), Hub (unified data and AI-powered insights), and API (orchestration-as-code) -- aims to become the operating system for physical test programs. Founded in 2025 by two engineers with direct operational experience running rocket-engine test campaigns, the company is among the freshest in the YC S26 batch but is already deployed in live test environments.

---

## 2. Problem

Physical R&D testing in aerospace propulsion, energy systems, and autonomous robotics involves dozens of heterogeneous instruments (National Instruments DAQ, Siemens PLCs, custom hardware) producing data across incompatible formats and timescales. Between every test campaign, engineers manually re-integrate these instruments, reconcile CSV exports overnight, and lose institutional knowledge when configuration state is not captured. Root-cause analysis is slow because historical context is scattered across network drives and spreadsheets. Every test team rebuilds the same fragile plumbing from scratch.

The founders did not learn this from customer interviews; they lived it personally while firing rocket engines in the Mojave Desert. That experiential grounding is a critical differentiator.

---

## 3. Solution and Product

Daqstra delivers three integrated layers:

**Daqstra Edge** -- The hardware abstraction layer. Connects to NI cDAQ, Siemens S7-1500, Modbus TCP, OPC-UA, and custom TCP hardware. Streams up to 512 channels live at up to 51.2 kS/s with no vendor lock-in or glue code. Calibration and configuration state carry forward automatically across runs.

**Daqstra Hub** -- The data and insight layer. Ingests every test run regardless of format, uses AI to organize data and surface anomalies (e.g., sensor drift flagged 14 minutes after shutdown), and generates pre-debrief reports. Engineers can search, compare, and trace root cause across entire campaigns rather than individual drives.

**Daqstra API** -- The orchestration layer. Python and REST interface enabling engineers to script sequences, redlines, and abort logic as version-controlled code. Reduces time-to-next-test by closing the loop from insight back to hardware commands.

The architectural philosophy is deliberate: build the right abstraction layer first, then compound intelligence on top. The company explicitly rejects a feature-first approach in favor of a system layer that enables future AI capabilities.

---

## 4. Market Opportunity

Physical R&D test and measurement is a multi-billion dollar industry. National Instruments alone generates approximately .7B annually in test hardware revenue, yet the software orchestration layer above that hardware remains fragmented and manual. Initial verticals -- aerospace propulsion, energy (nuclear, oil and gas, turbine), and robotics/drones -- each have long test campaign cycles with high labor costs per run. A single static-fire campaign can involve dozens of engineers and weeks of preparation; saving even 20% of that time is worth hundreds of thousands of dollars per program.

Beyond initial verticals, the infrastructure-as-code framing opens a natural expansion path: any hardware that generates time-series data during qualification or production is a potential customer. Defense, semiconductor, automotive, and pharmaceutical R&D all run analogous test programs. The category Daqstra is defining -- observability and orchestration for the physical world -- does not yet have a dominant vendor. That is both the opportunity and the execution risk.

---

## 5. Business Model

The business model is not explicitly disclosed but is likely a SaaS subscription based on data volume, connected channels, or number of test campaigns. Precedents in adjacent infrastructure software (Datadog, PagerDuty, InfluxDB Cloud) suggest natural land-and-expand dynamics: teams onboard during one campaign, accumulate historical data in Hub, and progressively automate more workflows through the API -- increasing switching costs with every run.

Enterprise contracts with aerospace prime contractors and energy utilities would carry large ACV potential (00K to 00K+ per program). An early professional-services or implementation-fee layer is also plausible given the complexity of hardware integration.

---

## 6. Competitive Landscape

The current competitive landscape is fragmented across three categories:

- **Test and measurement incumbents** (NI LabVIEW, Keysight VEE, MathWorks Simulink): Deeply entrenched in hardware control but require significant custom scripting, lack cloud-native data unification, and have no AI layer. Vendor lock-in is real but the software experience is broadly disliked by engineers.
- **Industrial IoT/SCADA platforms** (OSIsoft PI, Ignition, Azure IoT): Address data historian needs for operational systems but are not designed for iterative R&D campaigns with variable configurations and root-cause analysis workflows.
- **General data platforms** (Databricks, InfluxDB, Grafana): Excellent for data storage and visualization but require significant bespoke work to integrate with physical test hardware and carry no domain context.

No direct competitor offers the full Edge-Hub-API stack purpose-built for physical R&D iteration. The risk is that a well-funded player (Palantir, PTC, or a test-hardware vendor) expands into this orchestration layer. The moat, while early, comes from operator expertise, live deployment references, and the compounding value of cross-campaign data in Hub.

---

## 7. Team

**Darell Chua** (Co-founder) -- Systems Performance Architecture at Rivian; Member of Technical Staff at DSO National Labs Singapore; MS Computer Engineering, UC San Diego. Designed end-to-end high-performance hardware-software systems for aerospace and drone applications.

**Anchit Kumar** (Co-founder) -- CS, UC San Diego; led AI and autonomy for Mars cave exploration drones; worked on multimodal AI safety for vision-language-action robots; participated in 10+ test campaigns in the Mojave Desert. Strong AI and autonomy background layered on direct test operations experience.

The two met building rocket engines -- a founding story that is both authentic and serves as a strong customer proof point. The team is small (3 total) but technically deep. The primary near-term risk is go-to-market capacity: neither founder profile reflects strong commercial BD experience, and aerospace sales cycles are long.

YC group partner: Gustaf Alstromer -- a strong signal given his track record with developer-tool and infrastructure companies.

---

## 8. Traction and Milestones

- Deployed in live LOX/IPA static-fire campaigns prior to any commercial launch -- validating that the product works under real safety-critical conditions.
- Live at SEDS UCSD x Dispatch (YC) heat-shield static fire.
- YC S26 acceptance is itself a meaningful validation signal.
- Website launched; demo pipeline active.
- No disclosed revenue figures, customer count, or ARR -- expected for a company founded in 2025 at pre-seed stage.

---

## 9. Risks and Key Concerns

**Sales cycle length**: Aerospace and energy procurement involves lengthy qualification, security review, and multi-stakeholder sign-off. A team of 3 with limited BD experience may struggle to convert pilots to paid contracts quickly.

**Regulatory and safety liability**: Software that orchestrates hardware with redlines and abort logic in safety-critical environments carries real liability exposure. A failure event, even if software was not the root cause, could be commercially devastating.

**Integration depth vs. breadth**: Every new hardware vendor requires a driver and integration. Keeping up with the long tail of test equipment while building AI features and the API layer is a significant bandwidth challenge for a 3-person team.

**Market education**: The category does not yet exist in the minds of buyers. Convincing test engineers that their workflow problem is a software problem requires meaningful market education.

**Founder concentration**: Two technical founders with deep domain expertise but limited commercial track record. No disclosed third hire for sales, BD, or customer success.

---

## 10. Investment Thesis

Daqstra sits at a compelling intersection: a genuine, high-pain workflow problem in a market with no credible incumbent, founders with direct experiential authority, and a technical architecture designed to compound value over time. The physical-world observability and orchestration category is real -- the same thesis that made Datadog a 0B+ company in cloud infrastructure applies to physical test infrastructure, which is arguably more complex and more mission-critical.

The key bet is that the founders can translate their deep technical credibility into commercial traction before running out of runway, and hire a commercial function before enterprise sales cycles become prohibitive. This is a company to watch closely through its YC batch and evaluate for a seed round on demonstrated first commercial contracts.

**Preliminary recommendation: Monitor -- strong technical conviction, track post-batch commercial momentum before committing.**

---

## 11. Scorecard

| Dimension | Rating (1-5) | Notes |
|---|---|---|
| Problem severity | 5 | Lived pain, safety-critical, high cost |
| Founder-market fit | 5 | Built rocket engines; lived the problem |
| Product differentiation | 4 | Full-stack approach is rare; early moat |
| Market size | 4 | Large TAM, but niche entry point |
| Business model | 3 | Not yet proven; long sales cycles |
| Traction | 2 | Live deployments but pre-revenue |
| Team completeness | 3 | Strong technical; weak commercial |
| Competitive position | 4 | No direct incumbent; window is open |
| **Overall** | **3.8** | High-conviction early bet |

---

## 10 Founder Questions

1. You have been deployed in live static-fire campaigns -- what was the specific failure mode that convinced you a software company was the right answer rather than a consulting or services business?

2. Walk us through your current commercial pipeline: how many active conversations are at what stage, and what is your best estimate of time-to-first-paid-contract?

3. Aerospace procurement is notoriously slow. How are you structuring initial engagements to get to revenue quickly -- pilot fees, data licensing, something else?

4. Edge supports NI, Siemens, Modbus, OPC-UA, and custom TCP. How many additional hardware protocols are in your backlog, and what is your strategy for prioritizing them against product features?

5. Daqstra Hub uses AI to surface insights like sensor drift across campaigns. What is the underlying model architecture, and how does it improve as more campaigns are ingested?

6. The API exposes redlines and abort logic as code. What is your liability posture if a software-commanded abort fails or triggers incorrectly in a safety-critical environment?

7. Gustaf Alstromer is your YC partner. What specific introductions or go-to-market advice has he provided that you are acting on right now?

8. Who is your next hire, and are you prioritizing technical depth (more hardware integrations, more AI) or commercial capacity (sales, BD)?

9. What is the switching-cost story once a team has 10, 20, or 50 campaigns in Daqstra Hub? How does your architecture lock in the data and make migration painful for a churning customer?

10. In two years, what does a large contract look like for Daqstra -- which industry, which buyer type, what ACV, and what does success in that contract prove about the business?
