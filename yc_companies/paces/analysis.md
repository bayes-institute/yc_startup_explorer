# Paces — VC Investment Memo

**Company:** Paces | **Batch:** YC S22 | **Team Size:** 48 | **Location:** New York City, NY
**Website:** paces.com | **Industries:** Climate, Energy, Proptech, AI, Automation

---

## 1. Industry Reality and Underlying Pain

The global energy transition is colliding with an execution crisis. Renewable energy capacity needs to roughly triple by 2030 to meet climate targets, and the surge in AI data center construction has added an entirely new category of power demand that was not anticipated even five years ago. Hyperscalers are signing multi-gigawatt power purchase agreements while developers struggle to identify and permit individual project sites fast enough to keep pace.

The structural bottleneck is not capital or political will — it is the development process itself. A utility-scale solar or wind project in the US takes 3 to 7 years from initial site identification to first power, with the majority of that time consumed in early-stage feasibility work: siting, grid interconnection queue studies, environmental review, and permitting. That work is performed today by a fragmented ecosystem of consultants, GIS analysts, lawyers, and engineers who work largely in silos, often on spreadsheets and static data pulls.

For every project that reaches construction, a developer will have screened dozens of sites and abandoned most of them only after spending months on manual diligence. The cost of failed site exploration is enormous and largely invisible — it comes out of developer margins and, ultimately, out of the pace at which clean energy gets built.

Interconnection queues have grown catastrophically. FERC data shows that as of 2024, more than 2,700 GW of generation capacity was sitting in US interconnection queues — roughly twice current installed US generating capacity. Wait times in some regions stretch beyond a decade. A developer who cannot quickly determine whether a site has a viable grid connection path wastes years pursuing dead ends.

---

## 2. Why This Problem Deserves a Company Now

Three forces are converging in 2024-2026 to make this a must-solve problem at this moment.

First, AI-driven electricity demand has made power infrastructure a national priority. Hyperscalers (Microsoft, Google, Amazon, Meta) are each committing to 10+ GW of new capacity, and they need that power to come from renewable sources to meet their sustainability commitments. This creates a funded, urgent buyer for power development acceleration services that did not exist at scale in 2022.

Second, the data layer has reached sufficient maturity. Geospatial data, satellite imagery, LIDAR, grid topology data, and environmental databases have become machine-readable at a granularity and coverage that make AI-assisted siting analysis feasible for the first time. What required weeks of GIS analyst work can now be automated in hours.

Third, regulatory reform is creating new complexity that simultaneously increases the value of good information. The Inflation Reduction Act, FERC Order 2023 (interconnection queue reform), and state-level permitting changes are reshaping the risk calculus for every project in ways that are difficult for individual developers to track manually.

The moment is right because the urgency is unprecedented, the data exists, and the pain is acute enough that developers will pay for speed.

---

## 3. What Customers Did Before

Before Paces, renewable energy developers relied on:

- **Internal GIS teams** running manual site screening using ArcGIS or QGIS, pulling data from disparate sources and stitching it together by hand. This process took weeks per site and was not easily repeatable.
- **Outside consultants** — environmental firms, permitting attorneys, interconnection consultants — hired on a project-by-project basis at substantial cost, with no continuity of data or institutional knowledge between engagements.
- **Proprietary spreadsheet models** that estimated interconnection costs and permitting timelines based on rules of thumb and past project experience, updated irregularly.
- **Broker networks and land agents** to identify candidate parcels, a process reliant on local relationships and inherently non-systematic.
- **Trial and error** — advancing multiple sites simultaneously and expecting that a high percentage would be abandoned after initial capital had been deployed on them.

The result was a development funnel with enormous waste at the top: high costs to screen out bad sites, slow cycle times, and little institutional learning across projects because insights were locked in consultant reports rather than a shared data layer.

---

## 4. Product Mechanics

Paces operates as an AI agent platform layered over a proprietary data infrastructure:

**Siting Module:** Ingests geospatial data including land use, environmental constraints (wetlands, protected species habitat, FEMA flood zones), transmission infrastructure proximity, solar/wind resource quality, and land ownership to automatically score and rank candidate sites against developer-defined criteria. This reduces initial site screening from weeks to hours.

**Interconnection Intelligence:** Provides early-stage estimates of grid connection costs and queue positioning by modeling transmission capacity, existing queue commitments, and utility upgrade requirements. Interconnection risk is one of the leading causes of project abandonment, and early visibility into it significantly de-risks the development pipeline.

**Permitting Workflow:** Tracks the regulatory requirements across federal, state, and local jurisdictions relevant to a given site and generates a permitting roadmap, flagging high-risk triggers (eagle habitat, cultural resources, community opposition history) before a developer invests deeply in a location.

**AI Agent Layer:** An orchestration layer that coordinates across these modules, takes developer briefs in natural language, and returns structured diligence outputs — functioning as a combination of a senior development analyst and a GIS specialist available on demand.

**Expert Services:** For late-stage diligence where machine analysis must be validated or supplemented, Paces offers expert-backed services that leverage the platform data context, reducing the time experts need to spend on research and focusing them on judgment and advocacy.

The platform serves power developers, data center developers, and real estate firms, suggesting a multi-buyer architecture built around a common underlying data and AI layer.

---

## 5. Key Wedge and Differentiation

The core wedge is the intersection of proprietary data aggregation and agentic workflow automation in a domain where incumbent software (ArcGIS, Excel) is deeply inadequate and consultant-based alternatives are expensive and slow.

**Data network effects:** Every project screened through Paces generates structured data on what site characteristics predict interconnection approval, permitting speed, and project success. Over time, this proprietary dataset becomes a source of predictive advantage that a new entrant cannot easily replicate.

**Workflow lock-in:** Once a developer's origination and diligence workflows are built around Paces, switching costs are high. Site portfolios, historical screens, and project data are stored in the platform, and replacing it requires rebuilding institutional memory.

**Domain specificity:** The energy development domain has regulatory complexity, data heterogeneity, and workflow nuance that general-purpose AI tools cannot handle without deep customization. Paces focuses on this domain — interconnection queue position estimation, permitting risk flagging — in ways that horizontal tools are not.

The combination of AI data center demand and the climate imperative gives Paces an unusually favorable market environment.

---

## 6. Customer Profile

**Primary buyers:**
- **Renewable energy developers** (independent power producers, large utilities with development arms) managing 10-500+ MW project pipelines who need to increase origination throughput without proportionally growing their GIS and diligence staff.
- **Data center developers** seeking to identify sites with both adequate power availability and construction feasibility, often under significant time pressure from hyperscaler customers.
- **Real estate firms and landowners** exploring development of land holdings for energy or data center use.

**Economic profile:** These are sophisticated, well-capitalized organizations for whom time-to-power directly affects revenue. A project that reaches commercial operation 6 months faster generates millions in additional revenue. The ROI case for development acceleration software is strong and quantifiable.

**Champion profile:** Head of Development, VP of Project Development, Director of Origination — mid-to-senior roles that own pipeline throughput and project success rates.

---

## 7. Business Model and Pricing

Paces appears to operate on a SaaS subscription model supplemented by transaction-based or project-based services revenue for expert-validated diligence reports.

The structure likely includes:
- **Platform subscription** based on number of users, projects under management, or data access tier — providing a recurring revenue base.
- **Report/services revenue** for modular expert-backed diligence products (interconnection studies, permitting assessments), sold on a per-project basis.

This hybrid model is well-suited to the market: subscription revenue provides predictability and compounding ARR, while services revenue captures additional value on high-stakes projects and provides a constant touch point for upsell.

With a 48-person team approximately 3 years post-YC, the company has clearly found sufficient product-market fit to sustain meaningful headcount growth. 13 open job postings indicate active scaling.

---

## 8. Competitive Landscape

**Direct competitors:**
- **LandGate** and **LightSource bp** — platforms focused on land and energy asset discovery, with less emphasis on full-stack diligence automation.
- **Leyline Renewable Capital** and similar data analytics firms — providing interconnection and development data, but not as integrated workflow platforms.
- **Renewance, PowerClerk** — permitting and compliance workflow tools focused on specific regulatory processes rather than integrated siting-to-permitting.
- **Terrain AI, Land App** — emerging geospatial AI tools with potential application to siting.

**Adjacent threats:**
- Large GIS software vendors (Esri, Bentley) could add AI layers to existing products, though they lack the domain-specific training data and workflow depth.
- Energy consultancies (Wood Mackenzie, BloombergNEF) could build or acquire software capabilities, though their business models are fundamentally services-oriented.

**Competitive moat:** Paces' head start in domain-specific data curation and agent workflow design, combined with customer relationships built during 3+ years of operation, represents a meaningful moat against new entrants.

---

## 9. Expansion Path

**Geographic expansion:** Renewable energy development is a global problem. European markets (offshore wind in UK, Germany, Netherlands), Australian solar, and emerging market energy infrastructure represent substantial TAM extensions.

**Customer expansion:**
- Utilities and grid operators as direct customers seeking the same interconnection intelligence from the buy side.
- Energy storage developers, which face similar siting and permitting challenges as generation projects.
- Infrastructure funds and institutional investors needing portfolio-level visibility into project risks across their holdings.

**Product expansion:**
- Construction monitoring and project delivery optimization (extending from construction-ready to operational).
- Carbon credit and renewable energy certificate (REC) market intelligence integrated into the platform.
- Interconnection queue management and advocacy tools — helping developers navigate and optimize queue positions, not just assess them.

**Platform play:** The underlying data and agent infrastructure could support a marketplace connecting developers to landowners, permitting consultants, and specialized contractors.

---

## 10. What Is Missing from Public Data

- Revenue, ARR, or growth rate — critical for assessing whether the 48-person team reflects a company at Series A, B, or C scale.
- Customer concentration — whether revenue is distributed across many customers or dependent on a handful of large developers.
- Pricing structure and unit economics — what customers pay, gross margins, and sales cycle length.
- Specific vs. general AI capabilities — how much of the platform is genuinely AI-driven versus data aggregation with traditional search/filter interfaces.
- Interconnection queue prediction accuracy — the core technical claim needs empirical validation against actual FERC study outcomes.
- Competitive win rates against other vendors and against the incumbent approach of doing diligence internally.
- The degree to which the data center developer customer segment has been successfully penetrated versus aspirationally targeted.
- Founder domain expertise in energy — James McWalter is from fintech and consumer tech; Charles Bai from Meta AI infrastructure; the energy domain expertise likely comes from subsequent hires, and assessing that team quality matters.

---

## 11. Founder Interview Questions

1. What is your current ARR and growth rate over the past 12 months, and how has the mix between SaaS subscription and project-based services revenue evolved?

2. When a developer uses Paces for site screening, what is the quantifiable difference in project pipeline throughput or cost per viable site compared to their previous process — and do you have case study data to support that figure?

3. How accurate are your interconnection cost and timeline estimates relative to actual FERC-approved study results, and what does your model validation process look like?

4. The data center developer segment appears to be a newer addition to your customer profile — what percentage of revenue comes from that segment today, and how does the sales motion differ from renewable energy developers?

5. Your platform describes expert-backed services for late-stage diligence — how does that services component scale as you grow, and is it a margin drag or a strategic asset that feeds data back into the AI models?

6. FERC Order 2023 has significantly restructured interconnection queues — how quickly can Paces adapt its models to regulatory changes, and has that adaptability been a selling point with customers?

7. What does customer churn look like, and what is the most common reason a customer does not renew or expand?

8. Given that your founders come from consumer tech, ML infrastructure, and fintech rather than energy development, how have you built domain expertise into the product and the team?

9. The renewable energy development market is famously relationship-driven — what does your typical enterprise sales cycle look like from first contact to signed contract?

10. With 48 people and 13 open roles, you are scaling aggressively — what is the capital efficiency of the business at this stage, and what milestones does your current runway support?
