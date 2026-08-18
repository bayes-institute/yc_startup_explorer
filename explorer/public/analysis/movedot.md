# MOVEdot -- VC Investment Memo

**Batch:** YC F25 | **Founded:** 2024 | **Team:** 10 | **Location:** San Francisco, CA
**Website:** movedot.ai | **Industries:** Hardware, Manufacturing, AI, Automotive, Industrial
**YC Group Partner:** Tom Blomfield

---

## 1. Industry Reality and Underlying Pain

Hardware engineering teams -- in automotive, aerospace, semiconductor, and industrial manufacturing -- generate volumes of test data that dwarf what software engineering produces. A single electric vehicle development program generates terabytes of telemetry from road tests, dynamometer runs, environmental chambers, and crash tests. A semiconductor company runs billions of test cycles across wafer fabrication. An aerospace supplier analyzes years of structural fatigue data before certifying a component. In each case, the bottleneck is not data collection -- sensors, data acquisition systems, and simulation software generate data faster than engineers can process it. The bottleneck is analysis: extracting the insight that determines whether a design is reliable, what is causing a failure, and what conditions are pushing a component toward its performance limits.

The analysis workflow is deeply human-intensive and tool-fragmented. An engineer receives a test campaign result and spends hours or days manually writing MATLAB or Python scripts to extract the relevant channels, filter for the conditions of interest, plot the data, and write a findings report. This process is repeated nearly identically for each test campaign, each engineering question, each new engineer who joins the team. Institutional knowledge about what channels matter, how to normalize data across test conditions, and how to interpret unusual signatures lives in individual engineers' scripts and heads -- not in shared, versioned systems.

The consequence: engineering velocity is constrained not by the speed of testing but by the speed of analysis. Hardware development cycles run 2-5 years in automotive and aerospace. Any capability that compresses analysis time by an order of magnitude compresses the development cycle proportionally, with direct impact on time-to-market for products where being first matters enormously (EVs, autonomous vehicles, next-generation industrial equipment).

---

## 2. Why This Problem Deserves a Company Now

Three factors converge to make 2024-2026 the right moment for AI agents in hardware engineering.

First, LLMs can now write and execute code for numerical analysis, interpret sensor data, and reason across multiple modalities -- telemetry files, simulation outputs, engineering documents -- in ways that were not possible before GPT-4-class models. Hardware data analysis is predominantly numerical, and LLMs with code execution capabilities can now write MATLAB equivalents on demand.

Second, the EV and autonomous vehicle transition has created unprecedented volumes of test data at companies that are simultaneously hiring aggressively and facing pressure to compress development timelines. Tesla, Rivian, Lucid, and every major OEM EV program are generating more test data per engineer than at any point in automotive history. The analysis bottleneck has never been more acute.

Third, the founders bring 10 years each of direct automotive engineering experience at Tesla -- giving them pre-existing credibility and relationships in the exact customer segment they are targeting. Domain expertise in the customer problem is particularly valuable in hardware engineering, where the data formats, analysis methodologies, and toolchains (MATLAB, Simulink, dSPACE, NI, InfluxDB) are opaque to outsiders.

---

## 3. What Customers Did Before

Before MOVEdot, hardware engineering teams managed test data analysis through a combination of:

**Individual MATLAB/Python scripts:** Each engineer writes and maintains their own analysis scripts. Scripts work for specific test types but are fragile, not portable between engineers, and require modification for each new test configuration. When an engineer leaves, their analytical knowledge leaves with them.

**Specialized engineering data platforms:** Tools like NI TestStand, MTS TestSuite, dSPACE SYNECT, and ETAS INCA manage test execution and data storage but provide limited analysis capabilities. They are good at capturing data; they require human expertise to interpret it.

**General BI tools (Tableau, PowerBI, Grafana):** Some teams use general-purpose visualization tools to build dashboards. These work for standard KPI reporting but cannot perform the domain-specific engineering analysis (failure mode identification, condition-sensitivity analysis, cross-campaign trend analysis) that MOVEdot targets.

**Manual report writing:** After analysis, engineers spend hours writing findings reports in PowerPoint or Word. This is the highest-value-per-hour human activity in the workflow (communicating insights to decision-makers) and also the most tedious.

The result is that a data-intensive analysis task that MOVEdot claims to run in minutes currently takes an engineer hours or days, and the output is often not reusable by the next engineer facing a similar question.

---

## 4. Product Mechanics

MOVEdot is an AI agent platform designed specifically for hardware engineering data. The core product components, based on the website, include:

**Data connectivity layer:** Plugs into engineering data sources -- parquet files, relational databases, data lakehouses, MATLAB outputs, simulation files, and live rig telemetry. The platform ingests and normalizes data from multiple sources in one shared context.

**AI agents with engineering tool access:** Agents can run MATLAB/Simulink, extract and normalize telemetry channels, perform failure analysis across entire test campaigns, check how conditions (temperature, load, speed) affect performance, and generate reports and dashboards.

**Shared project workspace:** Unlike personal AI tools, MOVEdot creates a shared team context where engineers, leads, and operators work from the same project brief, analysis history, and summary. The platform encodes team methodology as versioned, reusable Workflows -- enabling complex multi-step analyses to be repeated without starting from scratch.

**Custom app generation:** Agents can build custom analysis tools and deploy them as applications for the broader team, moving beyond one-off analyses to persistent engineering capabilities.

**Live telemetry ingestion:** Connects to rig telemetry, dynamometer benches, or in-vehicle streams for real-time analysis.

The key design insight is institutional knowledge capture: from one engineer expertise to your whole team. Rather than recreating analysis from scratch for each new question, MOVEdot makes the methodology itself the reusable asset.

---

## 5. Key Wedge and Differentiation

The primary wedge is domain specificity. General-purpose AI tools (ChatGPT, Copilot, even coding assistants) cannot handle automotive telemetry in parquet format, run MATLAB from an agent context, or understand what it means for a temperature channel to correlate with a performance degradation at a specific load threshold. MOVEdot is built to understand and operate within the hardware engineering domain from the ground up.

The secondary differentiator is the team-context model. Personal AI tools produce insight that lives in one conversation window. MOVEdot creates shared, persistent analysis context -- project summaries updated daily, versioned workflows, published conversations as shared context -- that compounds in value as the team uses it. This creates a genuine switching cost: the institutional knowledge captured in MOVEdot projects is not portable to a competitor.

The tertiary differentiator is the founders themselves. Girish Radhakrishnan and Bruno Finco spent 10 years together at Tesla in automotive engineering. They know the data formats, the toolchains, the analysis questions, the organizational dynamics, and the buyer personas because they lived them. This creates immediate credibility with Tier 1 automotive suppliers and OEMs that a purely software-background founding team would spend years trying to establish.

---

## 6. Customer Profile

Primary initial customers are hardware engineering teams at automotive OEMs, Tier 1 suppliers, and EV startups.

**Automotive (OEM and Tier 1):** The founders Tesla background makes this the most natural entry point. The EV transition has created enormous demand for accelerated testing and analysis capability. Tesla, Rivian, Lucid, Canoo, and Tier 1 suppliers (Bosch, Continental, Aptiv, Magna) all run the class of engineering problems MOVEdot addresses.

**Aerospace and defense:** Similar data intensity (avionics testing, structural fatigue, propulsion testing), similar MATLAB-heavy workflows, often even less tolerance for slow analysis loops. Harder to enter due to security and certification requirements but potentially higher contract values.

**Industrial and manufacturing:** Battery manufacturers, semiconductor test, precision manufacturing equipment. Similar patterns -- sensor data, environmental testing, reliability analysis.

The ideal customer profile is a team of 5-50 hardware engineers running regular test campaigns with more data than they can analyze in time to influence design decisions.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most likely model for an enterprise engineering tool:

- **Per-seat SaaS:** Priced per engineer using the platform, with higher-tier plans for advanced workflow capabilities, live telemetry, and enterprise data connectors.
- **Project-based:** Priced per active engineering project, which aligns cost with the value delivered (analysis of a specific test campaign).
- **Enterprise contract:** Given the sensitivity of engineering IP and the enterprise nature of automotive OEM customers, the sales process is likely high-touch and contract-based rather than self-serve.

With a team of 10 and YC F25 timing, the company is at an early commercial stage -- likely in paid pilots with 2-5 early customers rather than at scale ARR. Tom Blomfield as YC group partner (founder of Monzo, deep enterprise fintech experience) is a strong signal for company quality and enterprise go-to-market sophistication.

---

## 8. Competitive Landscape

The hardware engineering data analysis market is fragmented and largely pre-AI.

- **MathWorks (MATLAB/Simulink):** The dominant engineering computation environment. MOVEdot works with MATLAB rather than replacing it -- this is smart positioning. But MathWorks could add AI orchestration capabilities.
- **NI (National Instruments) / Emerson:** Test and measurement platforms. Strong in data acquisition; weak in AI-assisted analysis.
- **Siemens Polarion / Teamcenter:** PLM (product lifecycle management) tools. Store engineering data and documents; not designed for ad-hoc AI analysis.
- **Seeq:** Process data analytics for industrial operations. Strong in continuous manufacturing data; less coverage of discrete engineering test campaigns.
- **AspenTech:** Chemical engineering and process optimization. Adjacent but different industry.
- **Palantir Foundry:** Enterprise data platform with AI. Broader scope, higher implementation cost, not domain-specific to hardware engineering. Sam Stoll (Motives CTO, though unrelated) background at Palantir is instructive -- Palantir has shown what enterprise data platform adoption looks like in complex domains.
- **General-purpose AI coding assistants (GitHub Copilot, Cursor):** Help engineers write better MATLAB/Python faster. Do not orchestrate the analysis workflow end-to-end or understand engineering-specific data schemas.

The AI-native hardware engineering data platform is a new category. MOVEdot has a genuine first-mover opportunity with a differentiated domain focus that large incumbents are slow to address.

---

## 9. Expansion Path

The natural expansion follows the hardware engineering lifecycle and adjacent industries.

1. **Current:** Automotive test data analysis (telemetry, simulation, failure analysis). Founders home ground.
2. **Near-term:** Expand to all phases of the vehicle development cycle -- including simulation-driven design (virtual testing) and field data (in-service telemetry from deployed vehicles).
3. **Medium-term:** Adjacent industries with similar data profiles: aerospace/defense (avionics testing, structural analysis), semiconductor (wafer test, yield analysis), industrial equipment.
4. **Longer-term:** Become the Palantir Foundry for hardware engineering -- a platform that connects all engineering data sources, encodes team methodology as reusable workflows, and becomes the institutional intelligence layer for engineering organizations.

The key insight driving the expansion story: the institutional knowledge problem MOVEdot solves -- making expert analysis methodology accessible to the whole team -- exists in every engineering discipline. The automotive wedge is the proof point; the addressable market is the entire hardware engineering economy.

---

## 10. What Is Missing from Public Data

- Customer names and current ARR or pilot revenue
- Specific performance benchmarks: actual time-to-analysis comparisons vs. manual MATLAB workflows
- Security and data residency approach -- automotive and aerospace engineering IP is extremely sensitive, and OEM procurement requires rigorous security review
- Integration depth with specific tools (which MATLAB versions, which CAE/CAD platforms, which data lake formats)
- Team composition beyond the two founders (10-person team suggests several hires but backgrounds are not public)
- Pricing and contract structure
- Whether initial traction is with automotive OEMs directly or with Tier 1 suppliers
- Any IP or patent strategy around the engineering analysis workflows

---

## 11. Founder Interview Questions

1. You both spent 10 years at Tesla -- what specific engineering problem did you personally live that convinced you this was the right company to build, and what data were you analyzing when the idea crystallized?

2. The institutional knowledge capture angle (from one engineer expertise to the whole team) is compelling. Walk me through a concrete example where a Workflow encoded one engineer analysis and another engineer on the team then ran it on a different dataset -- what happened?

3. Automotive OEM procurement is notoriously slow and compliance-heavy. Are your initial customers OEMs directly, Tier 1 suppliers, or EV startups -- and what does a typical procurement process look like from first contact to signed contract?

4. MATLAB is both a partner (you integrate with it) and a potential competitor (MathWorks could add AI orchestration). How are you thinking about that relationship, and at what point does it become a threat?

5. Engineering IP is among the most sensitive data in any company. A single leaked test campaign could expose a competitive advantage worth hundreds of millions. What is your security architecture, and how do you handle OEM requests for on-premise or VPC deployment?

6. The MOVEdot website references live telemetry ingestion from rigs and dyno benches. How does real-time analysis work in practice -- is an agent reasoning over live data streams, or is this batch analysis with a short lag?

7. You are targeting automotive first, but aerospace and semiconductor have similar data patterns. What would make you pursue aerospace as a second vertical versus staying in automotive, and who on the team has the domain expertise to execute in aerospace?

8. Tom Blomfield is your YC group partner -- Monzo was a financial services company, a very different domain. What specifically has been most useful from Tom in navigating the hardware engineering market?

9. The team of 10 suggests you have made several hires beyond the two founders. What roles did you hire first, and what does the current team composition look like?

10. If a large engineering software company (Siemens, PTC, Ansys) called tomorrow wanting to acquire you, what would be the argument for taking a strategic acquisition versus staying independent and building the full platform vision?
