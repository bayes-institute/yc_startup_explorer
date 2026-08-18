# Investment Memo: Nextera Robotics / DIDGE.ai

**Batch:** S20 | **Founded:** 2015 | **Location:** Boston, MA | **Team:** 20 | **Status:** Active
**Website:** https://nexterarobotics.com/
**Founders:** Lana Graf, Alex Rand (CTO)

---

## 1. Industry Reality and Underlying Pain

Construction is the world's second-largest industry by economic output, approximately $13 trillion annually, and one of its least digitized. The average construction project runs 20% over budget and 80% over schedule. Project managers and site superintendents make decisions with information that is days or weeks old. Walk-throughs happen weekly at best, photographic documentation is spot-checked, and the persistent gap between what is actually installed and what is believed to be installed is where cost overruns, schedule slippage, quality failures, and safety incidents accumulate.

The structural problem is data collection: gathering accurate, comprehensive ground-truth site data has historically required human labor. Each approach is episodic, labor-intensive, and introduces human bias. Workers document what makes them look good and avoid documenting problems. Safety monitoring is entirely reactive: incidents are investigated after they occur, not predicted before they happen. Insurance claims and surety bond disputes are settled months later based on incomplete photographic records from the day of the incident.

## 2. Why This Problem Deserves a Company Now

Autonomous ground robotics has matured to the point where navigation in semi-structured environments, including construction sites with debris, temporary structures, changing floor plans, and heavy equipment, is commercially viable. Simultaneously, computer vision and vision-language models have crossed the accuracy threshold needed to interpret installed components against construction drawings, identify safety hazards, and detect schedule deviations without requiring a human reviewer for every image.

The convergence of low-cost LiDAR, improved simultaneous localization and mapping algorithms, and modern vision-language models means a system requiring $500K+ per installation three years ago can now be deployed at a fraction of that cost. Construction owners are simultaneously under increasing pressure from insurance carriers, lenders, and project owners to provide real-time, unbiased evidence of site conditions. The liability implications of construction incidents and the cost of rework create a clear ROI case at current technology economics.

## 3. What Customers Did Before

Before Didge, general contractors relied on: (a) periodic site walks by project managers and QC inspectors, labor-intensive, subjective, once-weekly at best, and subject to the inspector's attention and knowledge; (b) drone services from platforms like DroneDeploy or Skydio, useful for aerial progress mapping but outdated within days, providing no ground-level detail, requiring FAA coordination, and unable to enter enclosed building structures; (c) 360-degree camera wearables from OpenSpace, Reconstruct, or similar platforms, requiring workers to carry cameras on hard hats, with coverage inconsistent and selective, data quality depending on cooperation, and the system easily gamed by workers avoiding problem areas; (d) standard Procore or Autodesk Construction Cloud for issue tracking, reactive tools that record problems after they are found, not before they cause damage. Insurance carriers relied on episodic audits and GC-provided documentation in dispute situations, an obvious conflict of interest.

## 4. Product Mechanics

Didge deploys autonomous ground robots that navigate construction sites independently without requiring human operators. Robots capture continuous, high-resolution imagery and spatial data across every square inch of a jobsite, every day. The AI layer processes this raw capture into four functional outputs.

**Schedule and Progress Tracking:** Automatically calculates work-in-place percentages by trade. Detects production rate slowdowns before they cascade into schedule slippage. Enables independent verification of subcontractor billing against measured work completed, reducing disputes.

**Safety Monitoring:** Continuously monitors jobsite conditions, identifies unsafe behaviors such as improper PPE and proximity violations, and flags hazards in real time. Creates a feedback loop for crews to correct behavior proactively. Claims measurable reduction in high-risk behaviors within weeks of deployment.

**Quality Control:** Systematically inspects installed components against design drawings, checking for deviations, code violations, and conflicts. Flags issues early, before costly rework becomes necessary.

**Documentation and Reporting:** Generates automated progress, safety, and quality reports customizable by stakeholder. Creates a holistic data representation serving as a shared source of truth. Integrates natively with Procore, Autodesk, and Oracle project management platforms. Setup requires one day by the Didge team; robots are retrieved when the building is complete.

## 5. Key Wedge and Differentiation

Full autonomy at ground level is the core wedge. Every competing product requires a human operator or relies on episodic aerial overflights, neither delivering the continuous, unbiased, comprehensive ground-level record that Didge provides. The system's independence from worker cooperation is particularly important: an autonomous robot documents reality, not a curated version of it.

Daily whole-site capture creates a legally defensible, continuous documentary record that has significant value in insurance claims, surety disputes, and lien resolution. The integration with Procore and Autodesk ensures that Didge data flows into the systems of record that GC teams already use, reducing change management friction at the point of adoption. A customer testimonial describes a project running three months ahead of schedule, providing a concrete ROI anchor that supports premium pricing.

## 6. Customer Profile

Primary buyers are general contractors on mid-to-large commercial construction projects, likely projects with total value of $20M or more where the cost of schedule slippage and rework clearly justifies the service cost. Secondary buyers are construction owners including real estate developers, healthcare systems, government agencies, and REITs who want independent monitoring of GC performance rather than relying on the GC's self-reported documentation.

Insurance carriers and surety bond providers represent an emerging third buyer category with strong structural incentives: they bear the cost of claims and disputes and have direct financial interest in reducing incident frequency and accelerating dispute resolution. If carriers begin offering premium discounts or mandate Didge coverage as a bonding condition, this creates a powerful pull-through sales channel that bypasses the GC buying process entirely.

## 7. Business Model and Pricing

Likely a robotics-as-a-service model with per-project monthly subscription pricing. The setup and retrieval framing implies hardware is included in the service fee rather than sold separately, creating a recurring revenue model tied to project duration. Revenue per project likely scales with site size or project complexity. Project durations for commercial construction range from 12 to 36 months, providing long-duration subscription contracts per engagement.

The insurance carrier channel is potentially transformative: if carriers integrate Didge into risk assessment or offer premium discounts for monitored sites, Didge gains access to a distribution channel with high volume and existing budget allocation for risk mitigation tools.

## 8. Competitive Landscape

Direct competitors include OpenSpace (360-degree camera on worker hard hats, has raised significant venture capital and built GC brand recognition), Reconstruct (photogrammetry and AI for construction progress), DroneDeploy (aerial-only), and Versatile (sensor-based monitoring focused on cranes and equipment). The autonomous ground robot category specifically is less crowded at commercial scale, as most competitors require human operators.

Larger platform risks come from Boston Dynamics and other robotics hardware companies entering construction monitoring as AI software capabilities improve, and from Procore and Autodesk investing in computer vision features that replicate subset of Didge's functionality through hardware partnerships. The primary moat question is whether the autonomous navigation and data processing stack is proprietary enough to sustain differentiation as hardware costs fall and AI vision becomes a commodity capability.

## 9. Expansion Path

Near-term: Build reference customers in commercial construction and establish insurance carrier relationships that create pull-through sales demand. Each documented project success becomes a quantified ROI case for the next prospective customer.

Medium-term: Expand from site monitoring into predictive project management, using the accumulated site-level time series data to provide bidding assistance, subcontractor productivity benchmarking across projects, and early-warning risk scoring. Add materials tracking comparing delivered materials against bill of materials as an additional module.

Long-term: The dataset generated by continuous capture of thousands of construction projects across their full lifecycle becomes a proprietary training corpus for construction-specific AI models. No competitor can replicate this dataset without deploying the same robots at the same scale. This creates a data flywheel moat: more deployments generate better data, enabling better AI capabilities, justifying more deployments.

## 10. What Is Missing from Public Data

Robot hardware unit economics, including cost per robot, depreciation schedule, maintenance cost, and useful life, are not disclosed. Customer count and contract sizes are unknown. It is not clear whether Didge manufactures its own robots or integrates software onto a commercial robotics platform. This question has major implications for the competitive moat and capital requirements.

The timeline is unusual: the company was founded in 2015 and went through YC in Summer 2020, suggesting a five-year pre-YC gestation with unclear trajectory. At 20 people after six-plus years, growth has been measured. Revenue and growth rate are not publicly disclosed. Pricing structure is entirely opaque. The challenge of autonomous navigation in active construction sites is noted as solved but the technical approach is not described publicly.

## 11. Founder Interview Questions

1. The company was founded in 2015 and went through YC in S20, so what were the major pivots from the original concept to Didge's current construction focus, and what specific insight or customer conversation caused the current direction to crystallize?

2. Do you manufacture your own robots, build software on top of a commercial robotics platform like Boston Dynamics Spot or a custom hardware partner, and how does that choice affect your unit economics, competitive moat, and capital requirements?

3. What is the typical contract value per construction project, and what does the full sales cycle look like from first meeting through signed contract with a general contractor or project owner?

4. How do you handle the technical challenge of autonomous navigation in active construction environments including dust obscuring sensors, wet or uneven surfaces, temporary equipment blocking corridors, and floor plans changing week to week?

5. What is your customer retention rate across completed projects, and do GCs bring Didge back for their next project or expand from one site to multiple simultaneous sites?

6. Have any insurance carriers or surety bond providers begun integrating Didge site data into their risk assessments, underwriting decisions, or premium calculations, and what does that conversation look like?

7. What is your current revenue run rate and year-over-year growth, and what milestones are you targeting for the next 18 months that would trigger a fundraise or signal product-market fit?

8. How do you address labor union concerns on union construction sites, where autonomous monitoring systems may be perceived as surveillance tools or a threat to site inspection jobs?

9. What does the competitive landscape look like against OpenSpace specifically, as they have raised significant capital and built brand recognition among GCs, and where do you win and lose in head-to-head evaluations?

10. At what scale does the hardware fleet economics become self-sustaining, and is there a future version of this business where the robots are commoditized and the software and data layer is the primary source of margin?