# Investment Memo: Polymath Robotics

**Batch:** S22 | **Founded:** 2021 | **Team:** 13 | **Location:** San Francisco, CA
**Tagline:** General Autonomy for Industrial Vehicles

---

## 1. Industry Reality and Underlying Pain

The off-highway vehicle market -- tractors, mining trucks, bulldozers, forklifts, yard trucks, forestry equipment, military ground vehicles -- operates in environments where automation would deliver enormous economic and safety value, but where the cost and complexity of building autonomous systems from scratch has made it commercially impractical for most operators and equipment manufacturers.

The underlying pain exists at two levels. For OEMs (original equipment manufacturers), adding autonomy to a vehicle product line requires building an entire autonomy stack: perception (sensors and sensor fusion), localization (GPS-denied operation in mines, indoor facilities), path planning, motion control, safety systems (collision avoidance, emergency stop, watchdog timers), fleet management, remote operation, and the software update infrastructure to keep all of it current. This is a multi-year, multi-million-dollar engineering program that most mid-sized OEMs cannot staff or fund.

For fleet operators (mining companies, port operators, agricultural co-ops, defense contractors), the situation is different but equally painful. They want to automate specific vehicles or specific operations, but commissioning an autonomous system typically requires hiring a full robotics team, choosing and integrating sensing hardware, developing software, handling safety certification, and maintaining the system over its lifecycle. This is not their core business, and the expertise is scarce and expensive.

The result is that off-highway automation -- despite being technically achievable for many well-defined, geofenced environments -- remains far less deployed than the economic case would justify. Labor costs in mining and agriculture are rising, labor availability is declining (particularly for dangerous and remote roles), and the safety case for removing humans from hazardous environments is compelling.

---

## 2. Why This Problem Deserves a Company Now

Four factors have converged to make 2021-2026 the right moment:

**AI and sensor costs**: LiDAR, cameras, and compute costs have dropped dramatically. A sensor suite that would have cost $500K in 2015 now costs under $50K. This makes the economics of retrofitting existing vehicles viable for a much larger population of operators.

**ROS ecosystem maturity**: The Robot Operating System (ROS/ROS2) has become the de facto standard middleware for robotics applications. A company with deep ROS expertise can interoperate with a broad ecosystem of sensors, actuators, and tools without rebuilding from scratch.

**The AWS-for-robotics model**: The infrastructure-as-a-service model for robotics software -- where teams pay for a production-grade autonomy stack rather than building it themselves -- is now understood and valued by the market.

**Labor and safety macro trends**: Across mining, agriculture, and defense, labor scarcity and safety requirements are intensifying simultaneously. Automation that was previously a "nice to have" is increasingly a "need to have."

Stefan Seltz-Axmacher's experience co-founding Starsky Robotics (first unmanned truck on a public highway) gave him first-principles exposure to what it actually takes to get a vehicle autonomous in a real-world environment -- and more importantly, where the hard parts are.

---

## 3. What Customers Did Before

Before Polymath Robotics, OEMs and fleet operators pursuing off-highway automation faced three options:

**Build in-house**: Hire a robotics team (roboticists command $150-300K+ in compensation), choose and integrate sensors, develop software, handle safety certification, and maintain everything internally. Accessible only to the largest OEMs.

**Commission a custom system**: Contract with a robotics integrator to build a custom automation solution for a specific vehicle and environment. Expensive, slow (18-36 month timelines), non-transferable to new vehicles or environments, and creates ongoing maintenance dependency on the integrator.

**Wait**: The most common choice. Operators who want automation but cannot justify the cost or risk of the above options simply continue using human operators, often struggling to recruit and retain people for dangerous or remote roles.

**Academic/open-source attempts**: Some companies have tried to assemble autonomy stacks from open-source ROS packages, which requires significant integration expertise and leaves production reliability uncertain.

---

## 4. Product Mechanics

Polymath Robotics provides a modular autonomy software platform that OEMs and fleet operators install on their vehicles via a retrofit kit or direct OEM integration. The platform architecture is built on several layers:

**Hardware abstraction layer (Drive-by-Wire HAL)**: Standardizes communication between the software stack and the vehicle's steering, braking, and throttle control systems, enabling the same software to run on vehicles with different physical control architectures. This is foundational to the "vehicle-agnostic" promise.

**Modular autonomy stack**: Eight categories of plug-and-play modules that teams can select based on their specific needs:
- API and Remote Operation (REST API control, teleop interface)
- Perception (obstacle detection, environmental understanding)
- Behaviors and Tasks (patrol, follow, mission execution)
- Infrastructure and Ops (fleet monitoring, OTA updates)
- Safety Layer (collision avoidance, system watchdogs, failover)
- Navigation and Planning (path planning in dynamic environments)
- Motion and Drive Control (precise vehicle actuation)
- Localization (GPS and GPS-denied positioning)

**REST API**: Customers control autonomous vehicles via a standard REST API, meaning existing software systems can command vehicles without learning a new control paradigm.

**Remote bringup**: The ability to calibrate and test the system remotely -- without sending a team to the physical site -- dramatically reduces the cost and time of deploying across distributed fleets.

**Retrofit pathway**: A Polymath-certified partner installs drive-by-wire actuators, sensors, and compute on the existing vehicle. Customers do not need to buy new equipment -- a critical economic consideration for industries with long capital equipment lifecycles.

---

## 5. Key Wedge and Differentiation

The wedge is the modular, API-driven architecture that allows Polymath to serve OEMs (who need deep integration into vehicle design) and fleet operators (who need quick deployment on existing equipment) with the same underlying platform.

Key differentiators:

1. **Vehicle and sensor agnosticism**: The HAL-based architecture means Polymath does not tie customers to a specific hardware supplier. This is a genuine competitive advantage versus bespoke systems.

2. **Modular approach**: Customers can use only the components they need, which reduces implementation complexity and creates a land-and-expand motion.

3. **Remote bringup**: The ability to deploy and iterate on vehicle software without sending engineers to the field is a structural cost advantage in industries where sites are remote. This also creates scalability that site-bound competitors cannot match.

4. **Production-grade safety foundation**: The safety layer (collision avoidance, watchdog systems, health monitoring) is already built. This is one of the hardest parts of autonomous systems to get right and one of the most resource-intensive to develop.

5. **Founder credibility**: Stefan Seltz-Axmacher ran Starsky Robotics to a first-on-highway milestone. This failure-informed experience is paradoxically more credible in the industrial robotics world than a founder who has only succeeded -- they understand the real technical and operational risks.

6. **Advisory network**: Kyle Vogt (Cruise), Darren Liccardo (Tesla Autopilot founding director), Oliver Cameron (Voyage), Matt Sweeney (Uber ATG), and Noah Ready-Campbell (Built Robotics CEO) represent leading autonomy minds as advisors.

---

## 6. Customer Profile

**OEM buyer**: Head of Engineering or VP of Product at an industrial vehicle OEM (agricultural equipment, mining equipment, material handling, defense) looking to add autonomous capabilities to their product line without building an internal robotics team.

**Fleet operator buyer**: Head of Operations or VP of Technology at a mining company, port operator, logistics company, or defense contractor seeking to automate specific vehicles or operations.

**Defense sector**: Government procurement for unmanned ground vehicles (UGVs) for military applications -- distinct buyer with different procurement timelines (long) but different budget constraints (more flexible) and contract stability (multi-year).

**Profile by sector:**
- Agriculture: Large commercial farming operations or co-ops, often in partnership with equipment OEMs
- Mining: Mid-to-large surface and underground mining operations concerned with safety in hazardous environments
- Defense: Government prime contractors or defense agencies for UGV programs
- Logistics: Yard truck automation for intermodal facilities and port operators (the ConGlobal case study confirms this)

---

## 7. Business Model and Pricing

The company has described itself as a "SaaS-based startup," suggesting a software subscription model rather than a per-unit hardware model.

Likely model: **Per-vehicle SaaS subscription** where customers pay a recurring fee per autonomous vehicle running the Polymath stack, with pricing varying by module configuration (more modules = higher price) and possibly by vehicle class.

For defense and government contracts, a more traditional contract-based model with annual or multi-year agreements is likely.

At 13 employees and with "rapidly growing revenue" indicated in the company description, the business appears to be generating meaningful revenue. The ConGlobal case study (yard truck automation) is evidence of a production deployment generating ongoing subscription revenue.

The per-vehicle model aligns Polymath's incentives with customer success: as customers automate more vehicles, Polymath's revenue grows proportionally without proportional headcount growth.

---

## 8. Competitive Landscape

**Built Robotics**: The most directly comparable company -- autonomous construction and mining equipment software. Noah Ready-Campbell is a Polymath advisor, suggesting a collegial relationship, though the companies serve overlapping verticals.

**Verdant Robotics, Carbon Robotics**: Agriculture-specific autonomy companies, more specialized than Polymath's generalist positioning.

**Hexagon Mining (HxGN MineOperate)**: Large enterprise mining technology provider with autonomous haul truck capability. Much larger and more expensive -- serves the top tier of mining operations.

**Caterpillar Command, Komatsu FrontRunner**: OEM-native autonomous systems for mining haul trucks. Direct competitive threats in mining but require new equipment purchase and are not retrofit-compatible.

**Clearpath Robotics (now Rockwell Automation)**: Research and industrial robotics platforms. Ilia Baranov's background at Clearpath is relevant context. Acquired by Rockwell in 2023, adding distribution but potentially slowing product evolution.

The competitive position is strong in the mid-market across multiple verticals, where neither the OEM-native solutions (too expensive and specific) nor custom integrators (too slow and non-transferable) are adequate.

---

## 9. Expansion Path

**Fleet scaling within existing customers**: The land-and-expand motion is strong -- a customer who automates 5 vehicles has every incentive to automate 50 if the first deployment succeeds. Per-vehicle SaaS scales revenue without proportional cost.

**Defense expansion**: Defense contracts are slower to initiate but larger and stickier. The modular, API-driven architecture is well-suited to government programs that need certified, auditable software.

**OEM partnerships**: Embedding the Polymath stack into an OEM's standard vehicle configuration (rather than as a retrofit afterthought) would dramatically accelerate deployment. An OEM partnership with a major agricultural or material handling equipment manufacturer would be a category-defining milestone.

**International markets**: Mining automation in Australia, Chile, and Canada; agricultural automation in Brazil, Australia, and Europe; port automation in Asia -- the off-highway autonomy market is global, and Polymath's software-centric, remote-bringup model scales internationally without proportional field team expansion.

**Data and fleet intelligence layer**: As more vehicles run on the Polymath stack, the company accumulates operational data on vehicle performance, route efficiency, and failure modes across diverse environments. This data is potentially valuable for improving autonomy algorithms and as a benchmarking product for the industry.

---

## 10. What Is Missing from Public Data

- **ARR and revenue growth rate**: "Rapidly growing revenue" is stated but not quantified. At 13 people, understanding whether this is $1M or $10M ARR changes the investment math substantially.
- **Vehicle count on platform**: "More robots than engineers" is evocative but vague. How many vehicles are running Polymath software in production?
- **Churn and contract length**: Are customers on monthly subscriptions or multi-year agreements? Churn in robotics deployments can be low (high switching cost once deployed) or high (if the system does not perform reliably in production).
- **Defense revenue composition**: How much of current revenue comes from defense contracts versus commercial? Defense revenue has different characteristics (more stable, less scalable, longer sales cycles).
- **The ConGlobal case study details**: ConGlobal is a major intermodal logistics company. Understanding the scope of this deployment (number of vehicles, contract value, performance metrics) would be highly instructive.
- **Technical debt from Starsky**: Stefan's learnings from Starsky's wind-down are informative, but it is worth understanding how much of the technical approach at Polymath reflects validated learnings versus a fresh start.
- **Safety incident history**: Any safety incidents with deployed autonomous vehicles in production environments would be critical to surface and understand.
- **Path to profitability**: At 13 employees and "rapidly growing" revenue, is the company cash-flow positive, burning significantly, or near breakeven?

---

## 11. Founder Interview Questions

1. Stefan, you co-founded Starsky Robotics and ran the first unmanned truck on a public highway before the company wound down. What were the 2-3 most important lessons from that experience that directly shaped how you designed Polymath's technical architecture and business model?

2. You describe being "on more robots than we have engineers" -- can you give us a concrete sense of scale? How many vehicles are running Polymath software in active production today, across how many customers and industry verticals?

3. The remote bringup capability is described as a key differentiator. Walk us through exactly how this works -- when a customer in a mine in Chile deploys a new vehicle, what is the process, how long does it take, and what is the on-site versus remote labor requirement?

4. The ConGlobal case study (yard truck automation at an intermodal logistics facility) is the most concrete public evidence of a production deployment. What were the before-and-after metrics for ConGlobal, and how long did it take from contract to operational deployment?

5. How do you think about the competitive dynamic with Built Robotics, given that Noah Ready-Campbell is an advisor? Are there verticals where you actively compete, and if so, what determines win/loss?

6. The defense market moves slowly but has large contract values. What is the status of your defense business, and do you see it as a core revenue pillar or a strategic complement to commercial operations?

7. Ilia, your background includes Amazon Lab126 and Clearpath Robotics, and you maintained the PR2 ROS repo after Willow Garage shut down. How deeply is the Polymath stack built on ROS, and as ROS2 becomes the standard, what is your migration path and associated technical debt?

8. Your modular architecture means customers can use only the modules they need. In practice, what is the average module adoption at a customer and what is the upsell motion to get them to add more modules over time?

9. At 13 people with 2 open job postings, you appear to be relatively lean for the scope of the platform. What is the constraint on growth -- is it revenue, technical maturity, sales capacity, or a deliberate choice to maintain a small, high-talent team?

10. Business Insider named Polymath one of the 30 early-stage startups most likely to become a unicorn in 2026. What is your own assessment of the path to that scale -- what milestone or market event would put you clearly on a unicorn trajectory, and what is the single biggest risk to getting there?
