# Investment Memo: Marengo

**Batch:** S26 | **Stage:** Pre-seed / YC | **Location:** San Francisco, CA | **Team:** 3 | **Founded:** 2026

---

## 1. Industry Reality and Underlying Pain

Data center design is one of the most expensive, slowest, and most consequential engineering processes in the world. A hyperscale campus can cost USD 1-5 billion to build, and the design phase -- where site layout, power infrastructure, cooling systems, electrical packages, and equipment specifications are determined -- is the highest-leverage window for cost and schedule decisions. A wrong call at design freeze, months into a project, can propagate into hundreds of millions in change orders, delay, or stranded capital.

Today, engineering design for large capital projects is executed by EPC firms (engineering, procurement, construction), specialist design consultancies, and owner engineers -- using a process that has not fundamentally changed in decades. It involves siloed discipline teams (civil, structural, MEP, electrical), iterative design cycles that move sequentially rather than concurrently, and massive amounts of manual work translating requirements into schematics, specifications, and deliverables. A concept study that should take two weeks takes six. A feasibility comparison that should evaluate 50 configurations evaluates three. The result is that design becomes a bottleneck to capital deployment rather than an accelerant.

The demand shock from AI infrastructure buildout has made this problem acute and visible. Hyperscalers, colocation operators, and sovereign AI investors need to stand up hundreds of megawatts of capacity on compressed timelines. The engineering resources to do so -- experienced data center designers -- are among the scarcest in the global economy.

---

## 2. Why This Problem Deserves a Company Now

Three forces are converging:

**Supply-demand mismatch in engineering talent:** The pipeline of experienced data center engineers cannot be trained fast enough to meet demand. A mid-career data center engineer with 10 years of MEP and electrical experience commands USD 200K+ in the current market. Experienced design leads are functionally unavailable for new projects on short timelines.

**AI model capability for engineering reasoning:** Frontier models are now capable of structured reasoning over engineering trade-offs -- evaluating power density, cooling topology, procurement lead times, and energy use intensity against parametric inputs -- in ways that were not feasible two years ago. Combining this with structured engineering databases, simulation backends, and document generation pipelines creates a new possibility: an AI system that can explore the option space of a data center design more thoroughly than a human team, in a fraction of the time.

**Capital urgency:** Hyperscalers and sovereign AI funds are operating with start-construction-yesterday mentality. Design timelines that compress from 12 months to 6 months, or from 6 months to 3 months, represent hundreds of millions in accelerated revenue recognition and avoided opportunity cost. At that scale, a USD 5-10M/year software contract is trivially justified.

---

## 3. What Customers Did Before

Large data center developers historically used:

- **Tier-1 EPC firms (AECOM, Jacobs, Turner, Bechtel):** Full-service design-build engagements. Expensive (8-15% of project cost), slow, and often resource-constrained on specialized data center talent. Scope creep and change orders are endemic.
- **Specialist design consultancies (DLR Group, EXP):** Deep expertise but limited bandwidth and geographic reach. Cannot scale to meet current demand.
- **In-house engineering teams:** Large hyperscalers (AWS, Google, Microsoft) have built internal teams. Mid-size operators and sovereign developers do not have this option.
- **Excel and CAD-based manual process:** Even at sophisticated operators, concept-phase design often involves spreadsheet-based energy models, Revit or AutoCAD drawings, and PowerPoint deliverables. Traceability between requirement, assumption, calculation, and output is informal and fragile.

The stated Marengo claim -- double the speed, half the cost -- is credible as a concept-phase claim because the inefficiencies in current concept design are so large.

---

## 4. Product Mechanics

Based on available information, Marengo operates as a **decision support platform** for the concept and early design phase of capital projects, specifically data centers. The platform:

- **Creates a shared concept model** integrating site, shell, power, cooling, and equipment into a single structured representation visible across discipline teams. This addresses the silo problem where MEP, civil, and electrical teams work from divergent models.
- **Explores the option space** by generating and comparing hundreds of buildable configurations across schedule, capital, water, energy, and carbon metrics on a consistent basis. This replaces the manual process of evaluating 3-5 configurations with spreadsheet-based models.
- **Carries preferred basis into engineering packages** -- electrical packages, calculations, and equipment decisions -- maintaining traceability from concept decision to detailed design deliverable.
- **Integrates procurement and schedule constraints** into concept decisions, so that long-lead equipment availability and contractor capacity are visible before they become project-phase surprises.
- **Maintains data provenance:** Every figure traces to its originating requirement, assumption, or parameter. Designs are reviewed by licensed engineers who retain sign-off responsibility.

The licensed-engineer review layer is critical for regulatory compliance and client defensibility. This is not a fully automated output -- it is a human-augmented workflow where AI does the generative and comparative work and licensed professionals validate.

Data privacy is addressed explicitly: client data is never used to train shared models, and SOC 2 Type II and ISO 27001 certifications are in progress.

---

## 5. Key Wedge and Differentiation

Marengo wedge is the **data center sector specifically**, where the design language, equipment taxonomy, and constraint set are sufficiently standardized to enable AI-driven option generation at concept phase. This differs from general AEC software plays that attempt to cover all building types.

Key differentiators:

- **Vertical specificity:** Data centers have a finite set of cooling topologies (air-cooled, chiller plant, direct evaporative, direct liquid cooling), power architectures (utility feeds, switchgear, UPS topology, generator configuration), and density ranges. This bounded domain makes AI-driven design exploration tractable.
- **Option-space exploration at scale:** Comparing hundreds of configurations across multiple dimensions simultaneously is a capability that human teams cannot match. This is a genuine speed and quality advantage, not just automation of manual work.
- **Traceability and accountability:** The explicit architecture of maintaining audit trails from requirement to output, with licensed engineer sign-off, addresses the regulatory and liability concerns that block adoption by sophisticated enterprise clients.
- **Advisor network:** Former President of Saipem America and former President of Exyte Advanced Technology Facilities represent the exact enterprise sales relationships needed to access Tier 1 project pipelines.

---

## 6. Customer Profile

**Primary:** Large data center developers and hyperscale cloud providers who need to stand up significant capacity (50-500 MW) on compressed timelines. These organizations have capital allocated and construction timelines committed, for whom design velocity is a genuine constraint on revenue realization.

**Secondary:** Colocation operators expanding existing campuses; sovereign AI infrastructure funds (Middle East, Southeast Asia, Europe); EPC firms seeking to augment their design capacity without proportionally scaling headcount.

**Decision-maker:** VP of Engineering, Chief Development Officer, or Head of Capital Projects. These are technically credentialed buyers who will evaluate the product on engineering merit before commercial terms.

---

## 7. Business Model and Pricing

Business model is not disclosed publicly. Likely structures:

- **Per-project fee:** A concept study for a 100 MW data center might generate USD 200K-1M in engineering fees at traditional firms. Marengo could price at 30-50% of that rate (USD 60K-500K per project), delivering 2x the speed.
- **Annual platform license:** For operators running multiple concurrent projects, a USD 500K-2M annual subscription for platform access, with per-project deliverable fees on top.
- **Outcome-based pricing:** A percentage of demonstrated cost savings or schedule acceleration, which aligns incentives and is feasible given the traceability architecture.

At three team members and YC-stage, Marengo is almost certainly in the proof-of-concept or early pilot phase with 1-3 design engagements. The key question is whether initial engagements are paid and whether the design output is being used in live project decisions.

---

## 8. Competitive Landscape

- **Autodesk and Bentley Systems:** AEC software incumbents. Strong in detailed design and documentation, weak in concept-phase option exploration and AI-driven trade-off analysis. Not purpose-built for data centers.
- **ALICE Technologies and Buildots:** Construction simulation and monitoring AI. Adjacent but not concept-design focused.
- **eSUB and Procore:** Construction project management. Downstream of where Marengo operates.
- **Specialized data center design consultancies (DLR Group, EXP):** The direct competitive substitute. Human teams, constrained capacity, higher cost per project.
- **Hyperscaler internal teams:** Google, Microsoft, and Amazon have internal design teams, but mid-tier operators and sovereign developers do not. This is the accessible market.
- **Emerging AI design tools:** Very early stage. No clear direct competitor with Marengo specific data center vertical focus and traceability architecture.

The risk is that a large EPC firm (AECOM, Jacobs) builds or acquires a similar capability and bundles it with existing client relationships. The counter-argument is that large EPCs are structurally incapable of cannibalizing their own engineering headcount revenue.

---

## 9. Expansion Path

**Near term:** Establish 3-5 paid reference engagements with marquee data center developers. Use these to establish the double-speed, half-cost claim with documented evidence.

**Medium term:** Expand from concept-phase design to detailed engineering package generation -- electrical calculations, equipment specifications, procurement packages. Each downstream phase represents additional revenue per project and deeper lock-in.

**Long term:** Generalize the platform beyond data centers to adjacent capital-intensive infrastructure verticals: semiconductor fabs, battery gigafactories, grid-scale energy storage facilities. Each faces the same demand shock and engineering talent scarcity.

**International expansion:** Sovereign AI infrastructure investments in the Middle East, Southeast Asia, and Europe represent a first-generation market where engineering capacity is even more constrained than in the US.

---

## 10. What Is Missing from Public Data

- **Paid customer count and names:** No disclosed reference customers. Critical for validating that the product has been used in live design decisions.
- **Accuracy and quality of generated designs:** The core bet is that AI-generated data center concepts are technically sound. No third-party validation or published case studies available.
- **Team engineering depth:** Emil Ares is a Cambridge physicist with UK Space Agency background; Gad Marconi is an ML researcher with astrodynamics experience. Neither has published data center design experience. How are they bridging to domain expertise beyond advisors?
- **Revenue or contract pipeline:** No disclosed revenue. Are early engagements paid or pilot?
- **Licensed engineer partnerships:** The product explicitly requires licensed engineer sign-off. Who are these engineers, and are they partners, employees, or customers?
- **Regulatory pathway:** In jurisdictions with strict PE stamping requirements, what is the compliance architecture?

---

## 11. Founder Interview Questions

1. Can you walk us through a completed data center concept study -- what did the input look like, how many configurations did the system generate, and how did the client use the output in their actual project decision?

2. Neither founder has published data center engineering experience. Who are the licensed engineers involved in validating your outputs, and are they employees, partners, or advisors with an equity stake?

3. You claim double the speed and half the cost -- relative to what baseline? Is this compared to a Tier-1 EPC firm, a specialist consultancy, or an in-house team, and do you have a documented case study to support this?

4. What does your current customer pipeline look like -- number of active discussions, stage, and whether any are paid engagements or pilots?

5. How do you handle PE stamp requirements for engineering deliverables, and have you encountered any jurisdictions or clients where the AI-generated design output created legal or regulatory friction?

6. The advisor network is impressive (former Saipem and Exyte presidents). Are these advisors actively sourcing and closing engagements, or are they more reputational validators?

7. What is the technical architecture of the option-space exploration -- are you using simulation tools (EnergyPlus, ETAP, etc.) under the hood, LLM-based reasoning, or purpose-built engineering models?

8. How are you thinking about pricing -- per project, annual platform, or outcome-based -- and what are early conversations with customers telling you about their willingness to pay?

9. What happens when a data center developer wants to use your concept output for their next project in a different geography or with a different utility connection? Is the platform reusable across projects, or does each engagement start fresh?

10. The most obvious expansion after data centers is semiconductor fabs and gigafactories. When do you plan to pursue those verticals, and what would you need to see in the data center business to justify that expansion?
