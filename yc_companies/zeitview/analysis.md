# Investment Memo: Zeitview

**Company:** Zeitview (formerly DroneBase)
**Batch:** YC W15
**Location:** Los Angeles, CA
**Team Size:** 200
**Website:** https://www.zeitview.com/
**Tagline:** Inspection software for renewable energy and sustainable infrastructure

---

## 1. Industry Reality and Underlying Pain

The global renewable energy buildout has created a massive and growing backlog of inspection requirements. A utility-scale solar farm with 100,000+ panels requires periodic inspection to identify underperforming strings, broken cells, hot spots, and physical damage. A wind farm requires blade inspection for erosion, cracks, and lightning strike damage. Traditional inspection methods — sending human technicians to climb turbines or walk rows of solar panels with IR cameras — are slow, expensive, inconsistent, and increasingly difficult to staff as the total installed asset base grows faster than the skilled inspection workforce.

The core pain is threefold: physical inspection of distributed energy infrastructure is hazardous, labor-intensive, and produces inconsistent data that operators struggle to act on. A solar operator who knows one string is underperforming has already lost revenue; an operator who gets an inspection report six weeks after a site visit and cannot easily identify which panel to replace has lost more. The inspection frequency that asset owners would prefer — continuous or near-continuous monitoring — has historically been economically unviable with human inspectors.

---

## 2. Why This Problem Deserves a Company Now

Three structural forces make now the right moment: the drone hardware market matured to commercial-grade reliability in the 2018-2022 period; vision AI and thermal imaging analysis have progressed to a point where automated defect detection accuracy rivals expert human review; and the pace of renewable energy deployment — driven by IRA in the US, REPowerEU, and parallel decarbonization commitments globally — has created inspection demand that outpaces the physical capacity of traditional inspection workforces.

Zeitview has been building this system since 2014, giving the company a decade of labeled defect data across thousands of assets in 60+ countries. This dataset is a structural moat. A new entrant cannot acquire the same training data without running the same volume of inspections — and running inspections at scale requires the same certified operator network that Zeitview has already built. The 60M USD raise in March 2025 (led by Climate Investment) confirms that institutional capital views this as a credible and durable market.

---

## 3. What Customers Did Before

Prior to AI-powered drone inspection platforms:

- **Rope access technicians**: Turbine blade inspection required certified rope access specialists or cherry pickers — slow (one turbine per day), expensive (1,500-3,000 USD per turbine), and weather-dependent.
- **Ground-level thermal cameras**: Solar inspection by walking rows with handheld thermal cameras is time-intensive and produces inconsistent coverage, especially on large utility-scale arrays.
- **Manned aircraft**: Helicopter-mounted thermal imaging for large solar fields provides speed but at high cost and lower resolution than drone-mounted cameras.
- **Manual report review**: Inspection firms produced PDF reports with manually annotated defects, which asset managers then had to manually translate into maintenance work orders — slow and error-prone.
- **Deferred inspection**: Many asset owners inspected less frequently than warranted, accepting performance degradation as a cost of doing business rather than investing in inspection infrastructure.

---

## 4. Product Mechanics

Zeitview operates as an inspection software and data capture network with three interlocking components:

**Data Capture Network**: A managed network of drone operators in 60+ countries dispatched per customer orders. Zeitview provides mission planning, flight path specifications, camera settings, and quality checks — ensuring data collected in Minnesota and data collected in Spain can be processed by the same AI models.

**AI Analysis Platform**: Computer vision models trained on years of inspection imagery identify defects across solar (hot spots, delamination, broken cells, soiling patterns, physical damage), wind (blade erosion, cracks, leading edge damage, lightning strikes), and infrastructure assets. The software ingests thermal, RGB, and LiDAR data and produces asset-level condition ratings with quantified performance impact.

**Inspection Software and Asset Management**: A SaaS layer where asset owners and managers view inspection results, track defect histories over time, prioritize maintenance work orders by financial impact, and share reports with O&M providers. The Solar Quality Rating System (launched 2022) represents an attempt to create a standardized condition index for solar asset quality.

---

## 5. Key Wedge and Differentiation

The core moat is the combination of labeled inspection dataset and operator network, which compound together: more inspections generate more training data, which improves defect detection accuracy, which makes inspections more valuable, which wins more customers, which generates more inspections.

The global operator network is expensive and slow to replicate. Building reliable, certified drone operators in 60+ countries requires years of credentialing, insurance, and local regulatory compliance work. A software-only competitor would need to partner with or acquire this capability to compete on the full inspection workflow.

The standardized data format — ensuring data collected anywhere in the world can be processed by the same models — is an underappreciated differentiator. Most competitors operate regionally or use inconsistent capture protocols that limit their ability to train generalizable models.

---

## 6. Customer Profile

Primary customers are utility-scale renewable energy asset owners, operators, and asset managers: independent power producers, utilities, private equity-backed energy infrastructure funds, and large corporate renewable energy buyers. Secondary customers include insurance underwriters (condition assessments for policy pricing and claims), lenders (inspection data for asset financing), and EPC contractors (commissioning build quality verification).

The largest concentration of near-term demand is in solar (fastest-growing installed base, highest inspection volume per MW) and wind (higher per-turbine inspection cost justifies technology investment). Infrastructure expansion — bridges, pipelines, transmission lines — represents a medium-term market extension.

---

## 7. Business Model and Pricing

Pricing appears to be project-based or per-inspection, with a software subscription for the asset management and analytics platform. The rebrand from DroneBase (an operator network marketplace) to Zeitview (an inspection software company) signals a deliberate shift toward higher-margin software revenue versus labor-intensive field services.

With 60M USD raised in March 2025 and a 200-person team, the company is operating at meaningful scale. The capital raise suggests investment in expanding AI model capabilities, geographic coverage, and go-to-market for the software platform. Exact ARR and margin profile are not public.

---

## 8. Competitive Landscape

**Drone service and inspection competitors:**
- **Sharper Shape**: Wind blade inspection specialist, strong in Nordic markets
- **Cyberhawk**: Infrastructure inspection with oil and gas focus
- **DroneDeploy**: Photogrammetry and site documentation platform, broader use cases but less specialized analytics

**AI analysis competitors:**
- **Raptor Maps**: Solar analytics platform that accepts third-party inspection data; strong in solar asset management but relies on others for data capture
- **Greenbyte / Envelio**: Wind and solar performance analytics, data-driven but not inspection-first

**Platform competitors:**
- **Fugro**: Large heritage inspection firm investing in digital inspection capabilities
- **Cognite**: Industrial AI platform with inspection workflows as one use case

Zeitview most directly competes with Raptor Maps in solar, but its multi-asset-class and multi-geography approach positions it as a more comprehensive platform.

---

## 9. Expansion Path

Near-term: deepening the software platform to increase revenue per inspection event. If a customer buys an inspection, Zeitview has an opportunity to sell ongoing monitoring subscriptions, historical benchmarking, financial impact modeling, and work order integration with O&M management systems.

Medium-term: new asset classes. Transmission infrastructure (power lines, substations) and energy storage (battery BESS) are natural extensions of the renewable energy customer base. Pipelines and civil infrastructure follow.

Long-term: the inspection data platform becomes a benchmarking and insurance underwriting tool. If Zeitview has inspected 10,000 solar sites globally, the company holds the most comprehensive condition database in the industry — a data asset that insurers, lenders, and M&A advisors would pay for independently of field inspection services.

---

## 10. What Is Missing from Public Data

- ARR and revenue growth trajectory are not public; the company has raised 115M USD+ across multiple rounds but exact valuation and revenue multiples are unknown
- Gross margin split between field services (drone operator network) and software is unknown — this is critical to understanding the long-term margin profile
- Customer retention and contract structure (project vs. multi-year subscription) are not disclosed
- The status and traction of the Solar Quality Rating System as an industry standard is unclear
- The degree to which AI analysis is fully automated versus requiring human review and annotation is unknown

---

## 11. Founder Interview Questions

1. The rebrand from DroneBase to Zeitview in 2023 signaled a shift from operator network marketplace to inspection software company — what percentage of revenue today comes from software subscriptions versus field services, and what is your target mix in three years?

2. You operate in 60+ countries with a managed drone operator network — what is the unit economics of a field inspection today (cost to deliver, revenue captured), and how does AI analysis change the margin profile as you automate more of the defect identification step?

3. The Solar Quality Rating System announced in 2022 was positioned as an industry standard — has it achieved meaningful adoption among asset managers, lenders, or insurers, and what would it take to make it a market benchmark analogous to a FICO score?

4. A software-only competitor could partner with local drone operators rather than building the network from scratch — how do you think about that competitive risk, and what are the practical barriers that have prevented it from happening?

5. The energy transition is creating a massive inspection backlog — but policy and regulatory uncertainty could slow deployment in certain markets. How does your revenue base hold up if renewable energy permitting slows materially in a key geography?

6. As you expand to infrastructure beyond renewable energy (transmission, pipelines, bridges), how much of your existing AI model capability transfers, and how long does it take to develop inspection-grade models for a new asset class?

7. With a 200-person team and 115M USD+ raised, what does the path to profitability look like — are you prioritizing growth or margin expansion right now, and what are your key leading indicators for unit economics improvement?

8. Insurance companies and infrastructure lenders represent a potentially large and recurring buyer of inspection data without physical site visits — how far along is your strategy to sell data products and benchmarking to financial buyers independent of field inspection contracts?

9. The operator network in 60+ countries is a significant operational asset — what does quality control look like across operators in diverse regulatory environments, and what percentage of inspection data requires re-collection due to quality issues?

10. How do you think about the long-term competitive threat from autonomous drone systems that could allow asset owners to run their own inspections without a managed service provider — does that disintermediate Zeitview, or does it create an opportunity to provide the software platform for owner-operated inspection?
