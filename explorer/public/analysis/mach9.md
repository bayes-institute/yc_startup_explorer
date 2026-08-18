# Investment Memo: Mach9

**Batch:** S21 | **Status:** Active | **Team:** 25 | **Location:** San Francisco
**Website:** https://www.mach9.ai | **Tagline:** AI CAD Software for Civil Engineering

---

## 1. Industry Reality and Underlying Pain

Civil and transportation infrastructure projects — roads, highways, utility corridors, broadband networks — all begin with survey and geospatial data. Before any design or construction can start, field crews use mobile LiDAR scanners to capture millions of point cloud data points along road corridors. The raw output of a mobile LiDAR scan is a dense, unstructured 3D point cloud — essentially a geometric snapshot of the physical world. Turning that raw scan into engineering-ready deliverables (CAD base maps, asset inventories, feature layers) requires skilled technicians to manually identify and extract every relevant feature: paint lines, curbs, guardrails, utility poles, drainage structures, signage.

This feature extraction process is the bottleneck of the entire geospatial production pipeline. A single road corridor project can take weeks of manual classification and CAD drafting. Technicians work inside desktop software like AutoCAD, painstakingly clicking through point cloud visualizations to trace curb lines, mark utility poles, and draw lane geometries. Error rates are significant, quality depends heavily on individual skill, and the labor cost is substantial. For state DOTs managing thousands of lane-miles, the backlog of survey data waiting to be processed is a chronic constraint on project velocity.

The underlying pain has three components: time (projects take 10-30x longer than the underlying data collection), cost (most of the survey budget is consumed in the office, not in the field), and scale (the infrastructure investment cycle is accelerating globally, and the pool of qualified CAD technicians is not growing fast enough to match demand).

---

## 2. Why This Problem Deserves a Company Now

Three forces converged in the early 2020s to make this a fundable problem today rather than a decade ago. First, mobile LiDAR hardware became dramatically cheaper and more portable. Systems from Riegl, Trimble, Leica, and NavVis are now deployed routinely by mid-size survey firms, not just government agencies. The volume of raw LiDAR data being generated has grown faster than the workforce capable of processing it.

Second, deep learning for 3D point cloud understanding matured. Architectures capable of semantic segmentation of LiDAR data reached sufficient accuracy on infrastructure feature classes by the late 2010s. Carnegie Mellon's Robotics Institute, where Mach9 founders are rooted, has been at the frontier of this research. The gap between academic capability and production-grade software, however, remained wide — which is the core opportunity Mach9 is pursuing.

Third, the US infrastructure investment cycle accelerated sharply with the 2021 Infrastructure Investment and Jobs Act. Federal and state DOTs are managing more projects simultaneously than their internal geospatial teams can handle. The pressure to deliver designs faster without hiring proportionally more technicians creates a strong pull for automation.

---

## 3. What Customers Did Before

Before Mach9, survey and engineering firms processed LiDAR data through: (1) traditional desktop point cloud software (TerraSolid, Leica Cyclone, Autodesk ReCap) requiring entirely manual feature extraction; (2) outsourcing extraction work to offshore production houses in India or Eastern Europe, trading lower labor cost for longer turnaround cycles and quality inconsistency; and (3) building internal semi-automated workflows using scripting and rule-based classifiers that required constant tuning and still left most of the labor burden on technicians.

State DOTs in particular managed large data collections with modest processing teams, resulting in data being archived rather than processed — the scan data existed but the deliverables were months behind. For private firms like Langan and Woolpert, manual extraction represented a significant portion of project cost that was difficult to reduce while maintaining margin.

The status quo was not perceived as broken by many buyers — it was simply accepted as the cost structure of geospatial production work. This is a classic incumbent mindset problem that AI infrastructure tools are well-positioned to disrupt.

---

## 4. Product Mechanics

Mach9 flagship product is Digital Surveyor (now in its second major version as of March 2026). The workflow has three phases:

**Ingest:** Digital Surveyor accepts point cloud data from most major mobile LiDAR systems (Riegl, Trimble, Leica, NavVis) in standard formats. The data-agnostic pipeline means customers do not need to change their field data collection process.

**AI Extraction:** State-of-the-art ML models trained on infrastructure LiDAR data classify and extract line and point features — paint lines, curbs, edge of pavement, utility poles, signage, drainage inlets, and other infrastructure assets. The system can run in fully automated mode, automated-assisted mode (where it provides real-time suggestions as technicians review), or manual mode. This tiered approach means the product is usable even in cases where full automation is not yet accurate enough, preserving technician control while still accelerating throughput.

**CAD Delivery:** Extracted features are delivered through an integrated CAD environment that gives technicians the tools to validate, adjust, and finalize extractions. The platform exports directly to AutoCAD, Microstation, and ESRI Feature Service — the three dominant formats for engineering and GIS workflows — meaning the output slots into existing downstream design software without conversion friction.

The claimed processing speedup is roughly 30x over traditional methods, enabling corridor projects that previously took weeks to complete in hours or days.

---

## 5. Key Wedge and Differentiation

Mach9 primary differentiator is the depth of its ML training on infrastructure-specific LiDAR data. Generic point cloud software treats extraction as a visualization problem; Mach9 treats it as a prediction problem trained on the specific semantic vocabulary of road corridor infrastructure. This is a data moat — every project processed improves model accuracy and expands the library of feature types the system can reliably extract.

The secondary differentiator is workflow integration. Rather than producing a standalone AI model or API, Mach9 built an end-to-end platform that handles the full production pipeline from scanner output to CAD deliverable. This creates significant switching costs: once a firm trains its technicians on Digital Surveyor and integrates its QC workflows around the platform, migration to a competitor requires retraining people and re-establishing quality standards.

The CMU Robotics Institute provenance is meaningful in the enterprise sales context. State DOTs and large engineering firms are risk-averse buyers; academic credibility combined with named customer references (Woolpert, HDR, Langan) removes significant early-adopter friction.

---

## 6. Customer Profile

**Primary buyers:** Survey production managers and project engineers at infrastructure-focused engineering firms (Tier 1: HDR, Woolpert, Langan, Olsson; Tier 2: regional survey firms with 50-500 employees); geospatial program managers at state DOTs.

**Secondary buyers:** Utility companies managing network asset inventories along road corridors; broadband deployment firms requiring rapid corridor mapping for network design.

**Decision dynamic:** The purchase decision typically sits with the VP of Geospatial Services or Director of Survey at engineering firms, and with GIS/survey division chiefs at DOTs. Procurement cycles are long (3-6 months for state agencies), but enterprise contracts are multi-year and high in annual value. The ROI case is straightforward: if Mach9 reduces processing labor by 50-80% per project and the firm processes $2-10M in survey production annually, the payback period is short.

---

## 7. Business Model and Pricing

Mach9 operates a B2B SaaS model with pricing likely structured around data volume (lane-miles processed or point cloud volume), project count, or seat-based licensing. The company has not published pricing publicly. Given the customer profile — enterprise engineering firms and government agencies — contracts are likely annual or multi-year, negotiated, and in the range of $50K-$500K+ per customer depending on volume.

The government sales channel often involves procurement through existing GIS or software contracts, cooperative purchasing vehicles, or direct sole-source awards for innovative technology. This can extend initial sales cycles but provides sticky, long-duration revenue once landed.

With 25 employees and named enterprise customers across multiple named firms, the business appears to be generating meaningful recurring revenue from a relatively small number of high-value accounts — a typical and defensible position for deep-vertical infrastructure software.

---

## 8. Competitive Landscape

**Traditional point cloud software:** TerraSolid, Leica Cyclone, Autodesk ReCap — these remain the default tools but offer no AI extraction capability. They are workflow dependencies, not direct substitutes.

**Emerging AI infrastructure players:** Nearmap, Vexcel Imaging, and Maxar offer some automated feature extraction from aerial data, but none address the mobile LiDAR-to-CAD workflow specifically. Their products operate at lower resolution and serve different use cases.

**In-house automation:** Some large firms (WSP, AECOM) have built proprietary AI extraction tools internally. This represents the long-term enterprise substitution risk but is not a current competitive threat to mid-market firms.

**Startups:** Pointivo, Geopipe, and others operate in geospatial AI with different data types or end markets. No direct competitor has achieved comparable customer traction in the mobile LiDAR-to-infrastructure-CAD workflow.

The competitive moat deepens over time as training data accumulates and the customer base grows, making this a winner-take-most opportunity within the infrastructure corridor processing niche.

---

## 9. Expansion Path

**Feature depth:** Expanding the taxonomy of extractable infrastructure features — traffic signals, drainage structures, bridge elements, utility manholes — opens adjacent workflows and budget pools.

**Data types:** The core computer vision competency translates to other modalities beyond mobile LiDAR: aerial LiDAR, photogrammetry point clouds, and terrestrial laser scanning, expanding the addressable market.

**Geographic and sector expansion:** International infrastructure markets (UK, Australia, Canada, EU) run similar survey-to-CAD workflows. Utility corridor mapping and railroad right-of-way surveys represent adjacent segments with similar data types and buyer profiles.

**Data product layer:** Over time, the aggregated extraction database — millions of georeferenced infrastructure assets across the US — could become a proprietary asset inventory layer sold as a data product, shifting the model from pure software to data-as-a-service.

---

## 10. What Is Missing from Public Data

- Revenue figures, ARR, or growth rate are not disclosed.
- Details of pricing model (per-lane-mile, subscription, seat-based) are not public.
- Specific accuracy benchmarks of Digital Surveyor 2 versus human extraction or competitor tools are not published.
- Depth of government contract pipeline and procurement status at specific DOTs is unclear.
- Capital efficiency and burn rate are not public.
- Team composition beyond the two founders: whether the 25-person team skews toward ML/engineering or sales/customer success.
- Churn rate and net revenue retention among the named enterprise customers.

---

## 11. Founder Interview Questions

1. Digital Surveyor claims 30x speed improvement — what is the actual breakdown between fully automated extraction and automated-assisted extraction in a typical production project, and what feature types still require substantial manual correction?

2. You named several large customers (Woolpert, HDR, Langan, state DOTs) — what is the average contract value and annual renewal rate across your customer base, and are these usage-based or fixed-fee agreements?

3. The ML models require training data to generalize across regional infrastructure differences (road marking conventions vary by state). How did you build and continue to grow the training dataset, and do customers contribute annotated data as part of their contracts?

4. State DOT procurement is notoriously slow — which states have you closed contracts with, and what procurement mechanism did they use (sole-source, cooperative purchasing, competitive bid)?

5. Digital Surveyor 2 was announced in March 2026 — what were the specific capability gaps in version 1 that it addressed, and what drove the timing of the new release?

6. What is your go-to-market motion — are deals originating from direct outreach, inbound from industry press, channel partnerships with scanner hardware vendors, or referrals from existing customers?

7. Several large AEC firms (AECOM, WSP) have internal geospatial innovation labs. Have they approached you as potential customers, acquirers, or competitors building their own internal tools?

8. How do you handle liability and quality assurance when extracted features are used in engineering designs — is Mach9 providing any contractual accuracy guarantees, and how do your customers manage their QC process on top of your output?

9. The infrastructure market is geographically fragmented — what does a winning national sales strategy look like for you, and are you building a direct enterprise sales team or leveraging channel partners?

10. Given that your technology is rooted in CMU research, what is the current relationship with Carnegie Mellon — are you licensing IP, co-publishing, or have you fully transitioned the technology to proprietary Mach9 ownership?
