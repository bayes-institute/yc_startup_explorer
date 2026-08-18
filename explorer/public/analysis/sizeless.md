# Investment Memo: sizeless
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
