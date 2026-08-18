# KorrAI — VC Investment Memo

**Batch:** YC W22
**Category:** AI, Construction, Insurance, Mining
**Location:** Toronto, Canada
**Website:** korrai.com
**Founders:** Rahul Anand (technologist, AI focus) | Rob McEwan (ex-professional hockey player turned geoscientist; expertise in image sensors, spectroscopy, geospatial data)
**Team Size:** 24
**Disclosed Funding:** $1.6M (2022 seed)
**Named Customers:** Zurich North America, AWS, Stantec, TransAlta, Ramboll, Agnico Eagle, Hecla, Eldorado Gold Corporation

---

## 1. Industry Reality and Underlying Pain

The industries KorrAI targets — mining, large civil infrastructure, energy utilities, and commercial property insurance — share a common, expensive problem: the decisions that matter most are made with dangerously incomplete information. A mine operator managing a tailings storage facility (TSF) is responsible for a structure that, if it fails, can kill hundreds of people, destroy an ecosystem, and generate billions in liability. A commercial underwriter pricing builder's risk on a hyperscale data center is placing a nine-figure bet on whether the site's ground conditions, drainage, and natural catastrophe exposure have been correctly modeled.

In both cases, the state of the art until recently was: hire a geotechnical consulting firm, send engineers to the site, wait 6–12 weeks, receive a PDF report, and try to make a decision from it. The report reflects a point-in-time snapshot. It does not synthesize satellite data, historical deformation measurements, hydrology models, and historical incident records simultaneously. It cannot continuously monitor a site between site visits. And critically, it cannot do this at scale across a portfolio of 50 or 100 assets simultaneously.

The pain is quantifiable and enormous. The 2019 Brumadinho tailings dam collapse in Brazil killed 270 people and cost Vale approximately $7 billion in settlements, fines, and remediation. The Canadian dam safety guidelines (MAC) now require Qualified Person (QP) sign-off on TSF monitoring, creating regulatory demand for better data. The global commercial insurance market for construction and infrastructure — builder's risk, property, and engineering lines — is approximately $30 billion annually, and underwriting accuracy is a direct function of site intelligence quality.

The global mining market manages over 3,500 active tailings facilities worldwide, with catastrophic failure rates that the industry considers unacceptably high. There is a direct, accountable business case for better risk intelligence that did not have a technology solution until geospatial AI matured.

---

## 2. Why This Problem Deserves a Company Now

Four technological shifts arrived simultaneously to make KorrAI's product possible:

- **Commercial satellite InSAR maturity.** Interferometric Synthetic Aperture Radar (InSAR) — which measures ground deformation at millimeter precision from space — is now commercially available at scale through providers like Planet, Maxar, and Umbra. Historical InSAR archives allow retrospective analysis of site deformation going back years. This was a research-grade tool five years ago; it is now a commercial data product.
- **Large language models for document synthesis.** Mining and infrastructure projects generate enormous document libraries: geotechnical studies, engineering reports, environmental assessments, incident histories, regulatory filings. Pre-LLM, a risk engineer would spend days reading and synthesizing these documents manually. Post-LLM, that synthesis can happen in minutes with citation tracking.
- **AI agent orchestration.** The ability to combine multiple specialized data sources (InSAR, satellite imagery, geotechnical reports, hydrology models, catastrophe model outputs) into a single coherent AI workspace that a human expert can interrogate in natural language is new. This is precisely what TRAIL is.
- **Regulatory pressure.** Following Brumadinho, regulators globally (Canada's MAC guidelines, Brazil's ANM, Australia's ANCOLD) raised the bar on TSF monitoring frequency and documentation. This created mandatory demand for better tools — compliance is not optional.

---

## 3. What Customers Did Before

**Geotechnical consulting firms (Stantec, Golder, WSP, SLR):** The default. Large engineering consultancies send licensed geotechnical engineers to site, perform visual inspections, install and read instruments (piezometers, inclinometers), and produce reports. Expensive ($50,000–$500,000 per site assessment depending on complexity), slow (weeks to months), and not continuous. Point-in-time snapshots miss evolving conditions between visits. Notably, Stantec is listed as a KorrAI customer — suggesting the firm uses TRAIL to augment its own practice rather than viewing it as a threat.

**In-house monitoring teams:** Larger mining companies (Agnico Eagle, Eldorado Gold) have internal geotechnical departments that operate continuous monitoring systems — typically piezometers and displacement sensors with dashboards. These systems provide real-time instrument data but do not synthesize it with satellite imagery, historical reports, or external risk models.

**Risk engineering firms (for insurance):** Companies like Zurich's risk engineering division conduct desktop studies and site visits to underwrite builder's risk and property policies. A desktop study for a complex infrastructure project can take a risk engineer 2–5 days of manual research across fragmented data sources. Submission volume in commercial insurance lines is increasing faster than risk engineer headcount.

**The paper pile:** For the majority of the world's active mines — particularly in Africa, Latin America, and Southeast Asia — risk assessment is simply inadequate. A site might have a geotechnical report from 2015, some instrument readings in a spreadsheet, and nothing else.

---

## 4. Product Mechanics

**TRAIL** (Traceable Risk Intelligence Layer) is KorrAI's core product: an AI workspace where risk engineers, geotechnical consultants, underwriters, and asset owners can conduct site assessments, continuous monitoring, and investment due diligence.

**Site Ontology:** For each project, TRAIL builds a structured digital site ontology — a knowledge graph that links every physical feature of the site (a tailings cell, a foundation, a dam slope, a corridor segment) to its instruments, imagery, design documentation, and incident history. This is not just document storage; it is a semantically structured representation of the site that enables grounded AI reasoning.

**Evidence Layers:** TRAIL assembles multi-modal data into integrated evidence layers:
- Natural catastrophe data: flood, wildfire, wind, seismic, extreme rainfall exposure
- Site and ground conditions: geotechnical context, ground deformation (InSAR), water and drainage, site history
- Geospatial and engineering context: engineering reports, satellite and drone imagery, change detection, spatial indicators
- Proprietary satellite data pipelines: calibrated InSAR, optical imagery history, on-demand high-resolution tasking, geological models, elevation models, hydrology risk models

**AI Agent Interaction:** Users interact with the site ontology in natural language. AI agents orchestrate the available evidence to surface signals, patterns, and insights. Critically, every finding is citation-backed — the platform traces each conclusion to the specific document, satellite measurement, or instrument reading that supports it. This traceability is the defining design principle.

**Playbooks:** Standardized assessment workflows configured by domain experts, based on established frameworks (MAC for tailings, ASCE for civil structures, etc.). Playbooks drive consistency across assessors and create regulator-ready, defensible outputs.

**Human-AI Collaboration Model:** Humans set direction and ask questions; AI surfaces evidence; humans approve findings. The output is a structured report that the human expert can stand behind — not a black-box recommendation that puts the engineer's license at risk.

---

## 5. Key Wedge and Differentiation

KorrAI's key wedge is traceability — not just AI output, but AI output grounded in defensible evidence with explicit citations. This distinction is existentially important in their target markets:

- A geotechnical engineer cannot sign off on a conclusion that cannot be traced to specific data. If the AI says the tailings facility shows signs of seepage but cannot cite the specific InSAR measurement, piezometer reading, or satellite image that supports it, the engineer has no basis to use that conclusion professionally.
- An underwriter at Zurich cannot write a $500M builder's risk policy on the basis of a black-box AI recommendation. They need documented evidence that they exercised appropriate professional judgment.
- Regulators examining a post-incident report will scrutinize the basis for decisions. Traceable AI output provides a defensible record.

Additional differentiators:

- **Proprietary satellite data pipelines.** KorrAI has built calibrated InSAR processing and historical satellite data access — this is not an off-the-shelf component. It represents real technical investment.
- **Domain depth.** The founder's background in geosciences and image sensors is genuine. TRAIL's site ontology concept reflects an understanding of how geotechnical professionals actually reason about sites.
- **Named enterprise customers.** Zurich North America and major mining companies (Agnico Eagle, Hecla, Eldorado Gold) are publicly disclosed as customers or collaborators. For a 24-person company, this is exceptional market validation.
- **Multi-vertical applicability.** Mining, data center construction, energy infrastructure, and insurance are four separate beachheads — all sharing the same underlying data model.

---

## 6. Customer Profile

**Segment 1 — Mining operations:** Safety and sustainability teams at mid-to-large gold, silver, copper, and potash producers. Primarily in Canada, USA, Australia, and Latin America. Economic buyer is VP Safety, VP Technical Services, or Chief Sustainability Officer.

**Segment 2 — Commercial insurance (builder's risk and property):** Risk engineers and underwriters at large commercial insurers and reinsurers (Zurich, Swiss Re, Munich Re). Use case is desktop study acceleration for large construction projects — particularly data centers, energy infrastructure, and large civil projects.

**Segment 3 — Engineering consultancies:** Geotechnical and environmental consultancies (Stantec, Ramboll) that provide third-party assessments. TRAIL helps them scale their practice without hiring proportionally more engineers.

**Segment 4 — Asset owners (energy, infrastructure):** TransAlta and similar energy infrastructure operators managing dams, substations, and transmission corridors.

The common thread is high-consequence, data-rich environments where a wrong decision costs tens of millions to billions of dollars.

---

## 7. Business Model and Pricing

KorrAI's pricing is not publicly disclosed, but the market context and customer profile suggest:

**Enterprise SaaS with per-project or per-asset subscription:** Large customers (mining companies, insurers) are likely on enterprise contracts with pricing tied to number of active sites or number of desktop studies per year. ACV is likely $100,000–$500,000+ for mining company deployments and $50,000–$200,000 for insurance risk engineering subscriptions.

**Professional services / implementation:** Given the site ontology setup and data integration requirements, there is likely an onboarding fee and implementation component — potentially structured as a paid pilot-to-production pathway.

**Data layer value:** As KorrAI processes more sites, its proprietary satellite data pipelines, historical InSAR baselines, and site knowledge accumulate. This creates a data flywheel that adds value to the product over time and is not replicable by new entrants.

The company raised $1.6M in 2022. With 24 employees and enterprise customers named publicly, they have either raised more capital since (undisclosed) or are operating close to revenue breakeven, which would be impressive capital efficiency.

---

## 8. Competitive Landscape

**Traditional geotechnical consultancies (Stantec, WSP, Golder):** The primary incumbent. High trust, licensed engineers, regulatory relationships. TRAIL is explicitly not positioned as a replacement — consultants themselves are among KorrAI's users. This is a smart positioning choice that avoids channel conflict and turns the consulting ecosystem into a distribution channel.

**GeoStudio / Rocscience:** Engineering analysis software for geotechnical professionals. Very deep technical tools for specific calculations but not an AI workspace or multi-modal data synthesis platform. Complementary more than competitive.

**Verisk / AIR Worldwide / RMS:** Catastrophe modeling firms used by the insurance industry. They provide probabilistic natural hazard models. KorrAI provides site-specific intelligence. These firms could potentially build or acquire this capability, but KorrAI's geotechnical depth is not their core competency.

**Palantir / C3.ai:** Enterprise AI platforms that could theoretically be configured for infrastructure risk. However, neither has domain-specific geotechnical knowledge, site ontology architecture, or the satellite data pipelines that KorrAI has built.

**New entrants:** The core competitive risk is a well-funded startup that copies the concept with more capital. KorrAI's moat is the domain expertise, the proprietary satellite data processing, and the trust relationships with Zurich North America and major mining companies — all of which take time to replicate.

---

## 9. Expansion Path

**Near term (0–18 months):**
- Expand mining customer base in Canada and Australia — highest regulatory pressure, most mature safety cultures, English-language markets
- Deepen insurance vertical: the data center construction boom creates an enormous builder's risk market with tight timelines and complex site conditions
- Publish case studies from Zurich, Agnico Eagle, and Stantec engagements to build credibility and drive inbound

**Medium term (18–36 months):**
- Enter Latin American mining markets (Peru, Chile, Brazil) — enormous tailings liabilities, increasing regulatory pressure post-Brumadinho, and a significant underserved market
- Add continuous automated monitoring: TRAIL currently supports periodic assessments; the natural evolution is real-time anomaly detection with automated alerts for defined threshold breaches
- Build a regulatory reporting module — generating QP-certifiable reports for MAC, ANM, and ANCOLD submissions directly from TRAIL would make the platform essential rather than optional

**Long term (3–5 years):**
- Expand to civil infrastructure monitoring beyond mining: large dams, highway corridors, railway embankments, coastal defenses — all share the same underlying data model
- Potential to offer parametric insurance products directly: if KorrAI has better site intelligence than the insurer, they may be able to price and underwrite risk themselves as a Lloyd's coverholder or MGA
- Acquisition target for a large reinsurer (Swiss Re, Munich Re), a major engineering firm (Stantec, WSP), or a geospatial data company

---

## 10. What Is Missing from Public Data

- **ARR and revenue growth.** Not disclosed. The $1.6M raise in 2022 and 24-person team suggests significant revenue generation or undisclosed subsequent funding.
- **Nature of Zurich/AWS/Stantec relationships.** Are these paid customers, pilot programs, co-development agreements, or marketing relationships? The distinction matters enormously for assessing commercial traction.
- **InSAR data sourcing.** Who provides the underlying satellite data? Umbra, Planet, ESA Sentinel? What are the data costs, and how do they scale with asset count?
- **Regulatory certifications.** Can TRAIL-generated reports be submitted directly to regulators, or do they require supplemental QP validation?
- **Founder technical depth.** Rob McEwan's geoscience background is detailed; Rahul Anand's technical background (AI/ML architecture) is described only generally.
- **Churn and expansion.** Enterprise customers in this space are sticky but also slow to expand. What is net revenue retention?
- **Multi-language and multi-jurisdiction capability.** French-language deployments (Quebec mining, Francophone Africa) are noted on the site; depth of localization is unclear.

---

## 11. Founder Interview Questions

1. Walk me through your current ARR and the three largest contracts — what were they worth, what did the sales cycle look like, and what made each deal close?
2. Zurich North America is a named customer or partner. Is this a paid production contract, a pilot, or a strategic relationship — and what does the Zurich use case look like in practice?
3. Your product is explicitly non-competitive with geotechnical consultants, and you count Stantec as a customer. How do you see the consulting firm relationship evolving — as a distribution channel, as a co-development partner, or eventually as a competitive dynamic if consultants build their own tools?
4. InSAR is central to your evidence layer. What is your satellite data sourcing strategy — do you have exclusive or preferred access to specific providers, and what does the data cost scale to as you onboard more sites?
5. Regulatory use: can a qualified person submit a MAC-compliant tailings dam safety review based primarily on TRAIL-generated analysis, or does your output still require substantial supplemental work from a licensed engineer?
6. Your team is 24 people. What does that breakdown look like between engineering, geoscience domain experts, and go-to-market — and where are you most constrained right now?
7. The data center construction boom is a stated vertical. What makes site condition risk for a hyperscale data center different from a mine tailings facility, and is your platform genuinely differentiated for that buyer or is it a market-of-opportunity fit?
8. You raised $1.6M in 2022. Have you raised additional capital since then, or are you operating primarily on revenue? If the former, what is your current runway?
9. Describe the most significant failure that TRAIL's AI analysis missed or got wrong in a real customer context. What happened, and what did you change in the product?
10. If you could design the ideal exit or partnership for KorrAI in five years, what does it look like — and who specifically would you most want to partner with or be acquired by?
