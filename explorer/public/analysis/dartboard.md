# Investment Memo: Dartboard

**Batch:** YC W25 | **Stage:** Pre-seed / Seed | **Location:** San Francisco, CA | **Team:** 2  
**Website:** https://dartboard.ai | **Memo Date:** August 2026

---

## 1. Executive Summary

Dartboard is building a managed remote operations center (ROC) for hardware fleets, pairing human technical operators with AI agents to diagnose and resolve issues faster across solar, storage, and other energy hardware deployments. The company was founded in 2024 by Rohun Ati (YC W25), a former data scientist at Second Measure (YC S15, acquired by Bloomberg) who spent time at AutoGrid observing the operational challenges of clean energy infrastructure firsthand. The Dartboard model is services-plus-software: rather than selling yet another monitoring dashboard, the company embeds its operators directly into customer O&M workflows and uses AI to multiply what each operator can handle. The positioning -- turn your O&M into a profit center -- reframes a cost center as a competitive advantage. At 2 people and pre-revenue or very early revenue, this is an ambitious thesis in an operationally complex industry, betting that the clean energy fleet management problem is large enough and underserved enough to support a venture-scale outcome.

---

## 2. Problem

The clean energy infrastructure buildout is generating enormous hardware fleet management complexity. A single utility-scale solar plus storage project involves thousands of inverters, batteries, PCS units, meters, and communication gateways -- each generating alerts, fault codes, and performance data. Distributed energy portfolios (community solar, behind-the-meter storage, EV charging networks) multiply this complexity across hundreds of sites.

Current operations and maintenance (O&M) approaches are broken in predictable ways:

- **Alert fatigue**: Modern solar and storage systems generate thousands of alarms daily, the vast majority of which are low-priority noise. Operations teams cannot effectively triage at volume.
- **Disconnected tools**: Root cause analysis requires correlating data across SCADA systems, inverter manufacturer portals, weather APIs, maintenance logs, and warranty databases -- all disconnected.
- **Escalation overhead**: Tier-1 operators lack the context and diagnostic tools to resolve issues independently, forcing constant escalation to expensive engineering resources.
- **Labor inefficiency**: A single skilled O&M operator monitors fewer assets than the economics of fleet ownership require. Margins on O&M contracts are thin and deteriorating as fleets grow faster than operator headcount.

The result: site owners and EPCs either overpay for O&M services with bloated human teams, or accept poor response times and unresolved issues that reduce energy production and complicate warranty claims.

---

## 3. Solution and Product

Dartboard delivers a managed service -- not a software tool -- that embeds technical tier-1 operators backed by AI agents directly into customer fleet operations:

- Dartboard operators are on-shift, with an average first response of 4 minutes
- When an alert fires, AI agents automatically gather context: pulling historical case data, comparing to similar fault signatures, suggesting root cause and next diagnostic steps
- As an illustrative example: a DC-bus overvoltage event (1523V vs. 1500V limit) is automatically matched to prior cases (PCS firmware threshold issue seen 3 times), with a specific resolution suggested (confirm firmware rev, review ramp-rate setpoint), and a prior closed case (resolved in 40 minutes) surfaced -- all before the operator types a single query
- Operators can raise automated low-priority resolution workflows without manual escalation
- The platform integrates with existing customer SCADA, ticketing, and communication tools -- no rip-and-replace required

The business model twist: Dartboard positions this as helping distributors and installers troubleshoot more issues before escalating to OEM engineering -- effectively expanding the capability footprint of existing O&M teams rather than replacing them.

---

## 4. Market Opportunity

The clean energy O&M market is large and growing. The US alone added approximately 50 GW of solar in 2024-2025; global solar installed capacity is approaching 2 TW. Each GW of solar requires ongoing O&M management -- creating a recurring services market. The global solar O&M market was estimated at approximately -11B in 2024, growing at 15%+ annually. Battery energy storage (BESS) is growing faster than solar and is operationally more complex, creating a premium O&M opportunity.

Beyond clean energy, the managed ROC model applies to any hardware fleet with remote monitoring requirements: industrial IoT, telecommunications infrastructure, water utilities, and building management systems. The initial clean energy focus is smart -- it is the fastest-growing hardware fleet market with the most acute labor shortage.

---

## 5. Business Model

Dartboard is a managed services business with a software multiplier. This is a fundamentally different model from pure-software startups -- it has both higher gross margin potential (when AI leverage is high) and higher operational complexity (when human operators are the bottleneck).

Likely revenue model:

- **Per-site monthly fee**: Flat or tiered based on fleet size and monitoring complexity (potentially 00-,000/site/month depending on asset type)
- **Escalation avoidance metrics**: Performance-based pricing tied to reduced escalation rates or improved uptime
- **OEM/distributor partnerships**: White-label ROC services for solar and storage manufacturers who need to support their installed base

The managed services model has a natural scalability ceiling: operator headcount grows with fleet size unless AI leverage compounds faster than fleet growth. Dartboard's bet is that AI can multiply what each operator handles -- moving from one operator per X megawatts to one operator per 10X megawatts as the AI layer matures.

Gross margins will be lower than pure SaaS (likely 40-60% blending human labor with software) but the stickiness of managed services -- where switching costs include retraining operators on customer-specific systems -- is high.

---

## 6. Competitive Landscape

The solar O&M market has established players across multiple layers:

- **O&M service providers** (Solectria, CEP Energy, NovaSource, Altus Power): Traditional large-scale O&M companies with human operations centers. High labor cost structure, limited AI leverage. Dartboard's AI-augmented model could be structurally more profitable.
- **Monitoring software platforms** (AlsoEnergy/Fluence, Nor-Tech, Raptor Maps): Software-only tools that provide dashboards and alerts but require customers to staff their own operations. Dartboard's managed service is differentiated precisely by providing the human layer that software-only tools lack.
- **OEM monitoring portals** (SolarEdge, Enphase, Tesla Powerpack monitoring): Proprietary, single-vendor, not designed for mixed-fleet portfolios.
- **AutoGrid, Stem**: Grid-edge software for demand response and optimization; adjacent but not direct O&M competitors.

Dartboard's differentiation is the managed service model with embedded operators: not a dashboard, not a software tool, but an operational team using AI to deliver outcomes. This is harder to build but harder to commoditize.

---

## 7. Team

**Rohun Ati** (Founder, CEO) -- 10th employee and data scientist at Second Measure (YC S15), stayed through acquisition by Bloomberg; built data pipelines for a first-to-market credit card transaction dataset now powering Bloomberg Terminal. Subsequently spent 9 months at AutoGrid (clean energy software) in a contract role to understand the operational challenges firsthand.

The profile is notable for several reasons: data science background at a YC company that successfully exited, direct experience at a clean energy software company, and the deliberate decision to spend time at AutoGrid before founding Dartboard -- suggesting market validation discipline rather than opportunism. The Bloomberg data infrastructure experience is directly relevant to building the AI-powered context-gathering layer for fleet operations.

The company has one disclosed founder (Ati) with a 2-person total team. No co-founder or CTO is disclosed. This is a meaningful execution risk.

YC group partner: Jared Friedman -- YC's most technical partner, deeply involved in hard-tech and infrastructure companies. This is a strong signal for a company at the intersection of AI and physical infrastructure.

---

## 8. Traction and Milestones

- **YC W25 acceptance** -- strong validation for a 2-person team
- **Average first response 4 minutes** -- stated on website, implying live operations with real customers and real SLA commitments
- **Named personnel on shift** -- operators shown on the website suggest the managed service is genuinely operational, not hypothetical
- **YC launch**: Dartboard Energy: AI Analyst for Electricity Markets -- an earlier, slightly different positioning. The pivot from AI analyst for electricity markets to managed remote operations center is notable and suggests meaningful learning and iteration.
- Revenue figures not disclosed.

The 4-minute average first response SLA is the most meaningful traction signal: you cannot publish that claim without customers and real operational infrastructure behind it.

---

## 9. Risks and Key Concerns

**Solo founder risk**: One disclosed founder, two-person team. Building a managed services business -- which requires hiring, training, and retaining operators while also building the AI platform -- is extremely demanding for a solo founder.

**Managed services scaling challenge**: Unlike pure SaaS, scaling requires hiring operators in proportion to fleet size. AI leverage must compound faster than fleet growth for margins to improve. If AI progress stalls or customer fleets are too heterogeneous for the AI to generalize, the unit economics deteriorate.

**Customer concentration**: Early managed services companies often have one or two anchor customers. A single customer churn event at this stage could be existential.

**Positioning evolution**: The pivot from AI analyst for electricity markets to managed remote operations center suggests the team is still finding product-market fit. This is normal at seed stage, but the operational complexity of a managed service makes pivots more disruptive than pure software.

**Integration complexity**: Every customer fleet uses a different combination of SCADA systems, inverter brands, monitoring platforms, and ticketing tools. Each new customer onboarding requires bespoke integration work, limiting how quickly the team can scale.

---

## 10. Investment Thesis

Dartboard is addressing a real and growing operational pain in clean energy fleet management with a differentiated managed service plus AI leverage model that sidesteps the yet-another-monitoring-dashboard trap. The founder's background -- from data infrastructure at a successful YC exit through direct time at a clean energy software company -- demonstrates unusual market validation discipline for a pre-seed founder.

The core bet is that AI can multiply operator leverage fast enough to make the unit economics of a managed O&M service attractive at scale. If that leverage compounds -- one operator handling 5x more assets in year 2 than year 1, 10x by year 3 -- the business model becomes structurally advantaged over labor-intensive traditional O&M providers. The clean energy fleet buildout provides a long-duration tailwind.

The principal risks are solo-founder execution capacity, managed services scaling complexity, and customer concentration at early stage. This is a company to fund at seed if the founder can articulate a clear operator-hiring and AI-leverage roadmap, and if early customers provide strong references.

**Preliminary recommendation: Strong seed candidate -- diligence on customer references, unit economics per site, and operator scaling plan.**

---

## 11. Scorecard

| Dimension | Rating (1-5) | Notes |
|---|---|---|
| Problem severity | 4 | O&M labor shortage and alert fatigue is acute in clean energy |
| Founder-market fit | 4 | Data science plus YC exit experience plus clean energy immersion |
| Product differentiation | 4 | Managed service plus AI is genuinely differentiated |
| Market size | 4 | Global clean energy O&M is 0B+ and growing |
| Business model | 3 | Managed services margins are lower; scaling is people-dependent |
| Traction | 3 | Live operations implied; no disclosed revenue |
| Team completeness | 2 | Solo founder, 2-person team |
| Competitive position | 3 | First-mover in AI-native managed ROC; defensibility builds over time |
| **Overall** | **3.4** | Strong seed bet with execution caveats |

---

## 10 Founder Questions

1. Your website shows operators on shift and a 4-minute average first response time. How many customers are you currently serving, what is your monthly recurring revenue, and how many assets (inverters, PCS units, sites) are under management?

2. Walk us through the unit economics per site: what do you charge per site per month, what are your direct costs (operator time, software infrastructure), and what is your contribution margin per site today?

3. You pivoted from AI analyst for electricity markets to managed remote operations center. What specifically did you learn from the earlier positioning that drove the pivot, and what customer feedback or market signal triggered the change?

4. Your AI agent appears to gather context, match fault signatures, and suggest resolutions. What is the data source for that fault signature database today -- is it proprietary to Dartboard, sourced from customer histories, or from public OEM documentation?

5. How many operators are on your team, what is their background (energy sector experience, data science, electrical engineering), and what does your operator hiring and training pipeline look like at scale?

6. When a Dartboard operator resolves an issue versus escalates it to the engineering team, what is the split today, and what is your target split in 12 months as the AI layer matures?

7. You integrate with the tools your team already uses. What specific SCADA systems, inverter monitoring portals, and ticketing tools are you currently integrated with, and how long does a new customer onboarding take?

8. Jared Friedman is your YC partner. Given his focus on technical depth and hard infrastructure, what has he pushed you on most strongly -- technology architecture, market size, or go-to-market strategy?

9. The clean energy O&M market is increasingly served by large independent power producers (IPPs) building their own internal O&M capabilities. How do you compete with a customer who decides to build in-house, and what is your churn protection strategy?

10. In 18 months, what does a Dartboard anchor enterprise customer look like -- asset size, contract structure, revenue contribution -- and who specifically are you targeting to become that customer?
