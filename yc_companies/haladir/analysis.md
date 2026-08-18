# Haladir — VC Analyst Investment Memo

**YC Batch:** W26 | **Location:** San Francisco, CA | **Category:** Logistics / Supply Chain AI / Operations
**Team:** 4 (Jibran Hutchins, CEO; Quan Huynh; Preston Schmittou; Joseph Tso) | **Founded:** 2025 | **Website:** haladir.com
**Data Confidence:** Low-Medium — W26 batch company with one web page successfully crawled; no revenue metrics, no named customers, and limited public information about the founders' operational logistics backgrounds.

---

## Industry Reality and Underlying Pain

Global supply chain operations run on a patchwork of best-of-breed enterprise systems that were never designed to talk to each other. A mid-sized 3PL operating a regional fulfillment network may simultaneously run a WMS (warehouse management), TMS (transportation management), OMS (order management), YMS (yard management), LMS (labor management), IMS (inventory management), ERP, EDI, and WCS/WES systems — each with its own data schema, identifier conventions, and event semantics. A pallet tracked under one identifier in the WMS has no native relationship to the carrier booking reference in the TMS or the replenishment order in the ERP. The result is operational fragmentation at every critical decision point.

The human cost of this fragmentation is significant and largely invisible. Warehouse supervisors compensate with tribal knowledge — years of experience calibrating when to release picking waves, how to slot inventory for seasonal surges, which dock doors to assign to which carriers. Transportation planners rely on intuition when building consolidated loads. Labor schedulers use fixed shift templates because dynamic allocation requires real-time data synthesis across systems that no current tool provides in time. When these decisions go wrong — a mispicked wave, a missed carrier appointment, suboptimal inventory positioning — the costs cascade downstream and are rarely attributed back to their operational root cause.

The economics make this a large-prize problem. The US 3PL market exceeds $250B annually. Global logistics spend is estimated at $8-10T per year. Even a 2-3% improvement in operational efficiency at a large contract logistics provider represents tens of millions of dollars annually. The gap between what optimization theory promises and what logistics operators actually achieve is wide: vehicle routing algorithms have existed since the 1950s, but most carriers still build loads manually using tools that ignore real-time constraint changes. The software that could bridge this gap has historically required expensive multi-year implementation projects most operators cannot absorb.

Haladir attacks this gap directly: not a replacement WMS or TMS, but a decisional intelligence layer that sits above existing systems and makes them collectively smarter. This is technically harder than selling another point solution — it requires integrating with heterogeneous systems, reconciling messy operational data, and generating recommendations that operators will trust and act on. But if solved, it creates durable customer value and extreme switching costs, because the intelligence layer is trained specifically on each customer's operation.

## Why This Problem Deserves a Company Now

Several forces have converged to make this moment viable for a decisional AI layer in logistics. First, the integration infrastructure problem is largely solved. Modern iPaaS tools, standardized carrier APIs, EDI gateways, and WMS connector ecosystems mean that building above the existing stack no longer requires 18-month bespoke integration projects. A small team can connect to most enterprise logistics systems in weeks. Second, constraint solver technology — VRP, MILP, CP-SAT — has matured and is accessible via open-source libraries and cloud-hosted solvers, making operations-research-grade optimization deployable without building it from scratch.

Third, ML infrastructure has crossed a threshold that makes the process intelligence layer feasible at startup scale. Reconstructing a live digital twin of a warehouse floor from event logs through object-centric process mining required specialized teams and expensive tooling just three years ago. Today it is buildable by a small, technically strong team. The ability to detect workflow drift, attribute operational failures to specific root causes, and recommend corrections in near-real-time is genuinely new capability accessible to a startup.

Finally, the macro environment in logistics is forcing operators to prioritize technology. Labor costs have risen sharply. Carrier capacity fluctuates dramatically. E-commerce growth has stressed fulfillment infrastructure. Post-pandemic supply chain disruptions have made resilience a buyer priority alongside efficiency. Operations leaders who previously relied on headcount to absorb variability are now actively evaluating technology that can absorb it instead.

## What Customers Did Before

Without a decisional AI layer, logistics operators rely on expensive consulting, internal data teams, and embedded operational expertise. Large 3PLs like DHL, XPO, and Ceva hire teams of operations researchers who build custom optimization tools for specific customer engagements — expensive, slow, and non-transferable across clients. Smaller 3PLs cannot afford this and operate at perpetually suboptimal efficiency. WMS and TMS vendors have added optimization modules (Blue Yonder AI layer, Manhattan Active Omni), but these are single-system views that cannot coordinate decisions across the full operational stack. Supply chain visibility vendors (FourKites, project44, Kinaxis) provide data but not solver-grade decision execution.

In practice, wave release decisions are made by a warehouse manager walking the floor. Vehicle routing is built in a spreadsheet. Dock door assignment follows fixed rules of thumb. Labor allocation is based on a fixed headcount schedule, not real-time order velocity. The gap between "we have dashboards" and "we have automatically executed optimized decisions" is enormous and largely unfilled by any current commercial product.

## Product Mechanics

Haladir's "Nomos" framework operates as a continuously correcting five-stage pipeline. Stage one (Data Infrastructure) integrates and reconciles data across WMS, TMS, OMS, YMS, ERP, data lakehouses, and other systems into a unified operational graph where SKUs, orders, shipments, lanes, pallets, and shifts are first-class objects with reconciled identifiers and timestamps. Stage two (Process Intelligence) applies object-centric process mining to reconstruct a live digital twin of the operation, tracking multiple object types simultaneously to map actual work flow against expected workflow. Stage three (Models and Optimization) layers ML predictions — demand forecasting, dwell time estimation, ETA prediction, no-show risk scoring — into constraint solvers covering VRP, pick-path optimization, wave release, dock-door assignment, slotting, labor allocation, and inventory positioning.

Stage four (Implementation) supports multiple delivery modes: operator review for high-stakes calls, direct push into downstream systems (WMS, TMS, YMS, OMS) for well-constrained decisions, and AI agents for multi-system coordination across carriers and customers. The delivery mode mix shifts as the system proves itself on specific decision types. Stage five (Monitoring and Observability) provides real-time decision traceability from inputs to action, recommended-versus-executed comparison with override capture, and failure attribution back to specific root causes — data drift, workflow drift, forecast error, or solver infeasibility. The framework is custom-scoped per customer engagement, with integrations, models, and decision classes tuned to each operation.

## Key Wedge and Differentiation

The core wedge is the data unification layer. Once Haladir has integrated into a customer's operational stack and built the operational graph, the switching cost becomes extreme — replacing it would require re-integrating every connected system and retraining every custom model. The digital twin and custom ML models encode institutional knowledge about that specific operation that cannot easily be transferred to a competitor. This is a fundamentally stickier moat than a typical SaaS subscription.

The differentiation from existing alternatives is the breadth of decisional scope combined with cross-system data integration. WMS vendors optimize within the warehouse. TMS vendors optimize transportation. No commercially available product has cleanly integrated across WMS, TMS, OMS, YMS, ERP, and carrier data to produce coordinated decisions spanning the full supply chain. The five-stage framework also creates a natural land-and-expand dynamic: start with data infrastructure and process intelligence (which provide immediate visibility value), then layer in models and optimization as trust develops, then expand to autonomous AI agent execution.

## Customer Profile

Primary targets are global and regional 3PLs and contract logistics providers — operators spanning warehousing and fulfillment, cold-chain storage, air freight, ocean freight, and trucking. These customers have multiple clients and facilities, making the value of optimization multiplicative across their network. Secondary targets are brand-owned and independent distribution networks (DTC fulfillment, wholesale replenishment, retail allocation, multi-DC inventory positioning) and BCOs managing global freight spend and carrier performance. The ideal early customer is a 3PL with five or more facilities managing multiple enterprise clients — enough operational complexity to justify the implementation investment and enough throughput for optimization to produce material dollar savings.

## Business Model and Pricing

No public pricing information is available. Given the custom-scoped implementation model described, Haladir likely uses enterprise SaaS pricing with significant implementation components. Estimated ACV for a mid-sized 3PL engagement: $150K-$500K, with larger enterprise deals potentially exceeding $1M annually. Pricing is likely structured around number of facilities, order volume, or decision types automated. Software gross margins should be strong once implementation is complete, but per-customer implementation costs are likely high in early stages given the custom integration and model-training work required per deployment.

## Competitive Landscape

Established WMS and TMS vendors (Manhattan Associates, Blue Yonder, SAP EWM, Oracle SCM) have AI optimization modules but offer single-system views that cannot coordinate cross-stack decisions. Supply chain visibility platforms (FourKites, project44, Shippeo) provide tracking data but not solver-grade optimization. Route optimization point solutions (OptimoRoute, Circuit, Wise Systems) address VRP narrowly without broader operational context. Supply chain AI planning startups — Aera Technology, o9 Solutions, Coupa — target planning horizons of weeks to months, not real-time operational decisions. Consulting firms (Accenture Supply Chain, McKinsey Operations) deliver what Haladir delivers manually at 10x the cost and without continuous learning. The cross-system decisional layer at the operational execution level is genuinely undercrowded as a product category.

## Expansion Path

The natural expansion follows the operational hierarchy: start with warehouse optimization (WMS integrations, wave release, pick-path, labor allocation) because it produces visible, measurable results quickly. Expand to yard and transportation optimization (dock-door assignment, VRP, carrier coordination). Add international freight optimization (ocean and air freight decisions for BCOs). Expand geographically into European and APAC 3PL markets. Over time, offer the operational graph and digital twin as a platform layer for third-party optimization applications, positioning Haladir as the operational data infrastructure for the logistics industry — a large and defensible long-term position.

## What Is Missing from Public Data

No revenue figures, customer names, or traction metrics are publicly available. The founders' operational backgrounds in logistics are unclear — Carnegie Mellon, Princeton, and general CS backgrounds are listed, but prior experience in supply chain operations research, WMS integration, or 3PL technology operations is unverified. The technical depth of the constraint solvers relative to off-the-shelf OR libraries (Google OR-Tools, Gurobi, CPLEX) is unknown — solver quality is where optimization startups most commonly fall short in practice. How the custom implementation model scales as a business — whether standardized connector libraries reduce per-customer implementation costs over time — is a critical unknown. No competitive win stories or customer testimonials are in the public record.

## Founder Interview Questions

1. What is your specific prior experience with logistics operations, supply chain data systems, or operations research, and how did those backgrounds directly shape the Nomos five-stage architecture?
2. How many paying customers or active pilot deployments do you have today, and what measurable operational improvements have been documented and attributable to Haladir recommendations?
3. Walk through your first customer implementation: which systems did you integrate, how long did integration take end-to-end, and which decision types are currently being automated versus reviewed by operators?
4. How do you build trust with floor operators who see Haladir recommendations that conflict with their intuition? What does adoption typically look like in the first 90 days of a deployment?
5. What is your constraint solver technology stack — off-the-shelf solvers (Gurobi, OR-Tools, CPLEX) or custom-built — and what performance advantage do you have over optimization modules already bundled inside Blue Yonder or Manhattan Associates?
6. What is the average end-to-end implementation timeline per new customer, and where is the primary bottleneck — system integrations, model training, or operator change management?
7. What does the unit economics model look like per customer: customer acquisition cost, implementation cost, and annualized revenue for a representative 3PL engagement?
8. How do you handle customers whose data is too messy or sparse for your ML models to produce reliable predictions? What is your minimum viable data quality threshold for a deployment?
9. Who are your most direct competitive threats, and in deals you have lost or are competing for, what is the primary objection or competing solution?
10. What is the land-and-expand playbook — do you typically start with one facility or one decision class, and what does revenue growth look like for a typical customer over a 24-month relationship?
