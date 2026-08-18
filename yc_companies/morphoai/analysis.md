# MorphoAI — VC Investment Memo

**Batch:** P25 (Spring 2025)
**Stage:** Pre-seed / YC
**Team:** 7 founders/employees
**Location:** New York City, NY
**Website:** https://morpho.ai
**Category:** AI-Powered CAD / Computational Design for Robotics and Machine Engineering

---

## 1. Industry Reality and Underlying Pain

Building a new robot or industrial machine from scratch is a multi-year, multi-million dollar process dominated by iterative mechanical design. Engineers begin with functional requirements (payload, speed, degrees of freedom, environmental constraints), then manually select components (actuators, gearboxes, sensors, structural members), assemble candidate designs, simulate performance, identify failures, and repeat. A single design iteration — from concept to simulation validation — can take weeks. A product ready for manufacturing certification may require dozens of such iterations.

The problem is that the design search space is enormous and human designers explore it sequentially. An engineer with twenty years of experience may intuitively consider ten to fifty design variants before landing on a manufacturable configuration. Computational tools that exist today (SolidWorks, CATIA, ANSYS) are simulation and modeling tools — they validate a design an engineer specifies but do not generate or search the design space intelligently.

The result: hardware R&D timelines are measured in years when the underlying physics might support good solutions discoverable in hours if the search were properly automated. Companies carry large mechanical engineering teams primarily to explore a design space that AI should be able to cover more systematically.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces create the current timing window. First, simulation fidelity and speed: physics simulation (rigid body, fluid dynamics, contact mechanics) has improved dramatically — what required supercomputers in 2010 runs in minutes on consumer hardware in 2025, enabling rapid evaluation of generated design candidates. Second, generative AI applied to structured domains: the GenAI revolution has demonstrated that models can search high-dimensional combinatorial spaces (protein folding, drug design, chip layout) in ways that dramatically outperform human search. Robotic and machine design is a similarly structured domain — parts have known physical properties, constraints are mathematically expressible, and objectives are measurable. Third, hardware manufacturing urgency: supply chain diversification, reshoring, and the robotics wave (warehouse automation, surgical robotics, agricultural automation, defense applications) have created simultaneous demand for hardware R&D acceleration.

MorphoAI's founders wrote the first academic papers on applying generative AI to robotic design composition from parts — they are not commercializing someone else's research. This is a first-principles advantage.

---

## 3. What Customers Did Before

Before computational design tools like MorphoAI:

- **Manual iterative design:** Mechanical engineers select components from catalogs, assemble designs in CAD, run structural and kinematic simulations, identify failure modes, revise, and repeat. For a novel machine class, this process runs 18-36 months from concept to manufacturing-ready design.
- **Design libraries and prior art:** Engineers start from existing designs and modify incrementally. This captures institutional knowledge but constrains the search space to neighborhoods of already-built machines, missing genuinely novel configurations.
- **Outsourced mechanical engineering:** OEMs contract design work to engineering services firms. Higher throughput but same fundamental sequential-human-search problem with added communication overhead.
- **Parametric optimization tools:** Ansys HFSS, Abaqus, and similar tools optimize parameters within a pre-specified design topology. They tune a given design but do not generate alternative topologies or component compositions.
- **Topology optimization and Generative Design:** Autodesk Fusion 360 and SOLIDWORKS Simulation include topology optimization that generates novel geometries for a given component under specified loads. This is a related capability but operates at the component level, not the system and assembly level that determines whether a machine achieves its functional requirements.

---

## 4. Product Mechanics

MorphoAI's platform takes three inputs and produces a ranked set of candidate machine designs:

1. **Parts under consideration:** The component library available for design (actuators, linkages, sensors, structural elements, gearboxes — whatever the OEM or system integrator has access to or can procure)
2. **Constraints:** Physical, manufacturing, cost, and safety constraints the design must satisfy (weight budget, footprint, power supply, environmental rating, regulatory certification requirements)
3. **Tasks at hand:** The functional requirements the machine must perform (pick-and-place at X kg, traverse terrain at Y speed, apply Z Newtons of force at W degrees of freedom)

The algorithm searches the combinatorial space of component compositions, evaluates each candidate against constraints and task objectives through simulation, and surfaces the top configurations — "from 100s of possible design options" — for engineer review and refinement. The platform commercializes 10+ years of Harvard and MIT research led by the founding team. The founders wrote early papers on applying generative AI and optimization algorithms specifically to robotic design composition. Andrew Spielberg (CTO) focuses on simulation methods, design algorithms, and digital manufacturing processes — the core technical foundation.

The company has received a GBP 2.5MM grant from ARIA (Advanced Research and Invention Agency), the UK government's invention funding body, providing non-dilutive validation of the technical approach.

---

## 5. Key Wedge and Differentiation

**Academic IP depth:** The founders wrote the field-defining papers on AI-driven robotic design composition. This is not a company that licensed academic research — it is the research team commercializing their own work with a decade of compounding expertise. This is a substantial head start on any team attempting to replicate from scratch.

**System-level design versus component-level optimization:** Autodesk Generative Design and similar tools optimize component geometry. MorphoAI optimizes machine architecture — which components to include, how they connect, and what configuration achieves the task requirements. These are different problems with different solution approaches. System-level design search is harder, rarer, and more valuable.

**Hardware operations as distribution advantage:** Ayna Arora (CEO) has set up factories twice and has direct operational relationships in manufacturing — unusual for a software company and creates a channel into manufacturing environments that pure software founders lack.

**OEM and system integrator early customers:** Two paying customers in OEM and system integrator segments at this stage validates that industrial buyers will pay for computational design acceleration. Industrial B2B sales cycles are long; paying customers this early is a strong signal.

**ARIA grant as UK government endorsement:** A GBP 2.5MM grant from the UK's invention agency provides non-dilutive capital and signals independent technical validation by government research reviewers.

---

## 6. Customer Profile

**Primary: OEMs (Original Equipment Manufacturers)** building new product lines of robots or industrial machines — warehouse automation equipment manufacturers, collaborative robot manufacturers, agricultural equipment companies, medical device robotics companies. Pain: 18-36 month hardware development cycles that MorphoAI compresses.

**Secondary: System Integrators** who design custom robotic systems from components for specific industrial deployments (automotive assembly, food processing, logistics). Each custom deployment requires a novel mechanical design; accelerating that design phase improves project throughput and margin.

**Tertiary: Corporate R&D departments** at large industrial conglomerates (Bosch, Siemens, ABB, Rockwell Automation) who prototype new machine types as part of internal innovation programs.

The buyer is an engineering director or VP of R&D at an OEM or system integrator with direct P&L accountability for hardware development timelines and cost. The champion is a lead mechanical or systems engineer who has experienced the iteration cycle and sees MorphoAI as a force multiplier.

---

## 7. Business Model and Pricing

At this stage, pricing is almost certainly custom and contract-based. Two plausible structures:

**Software license (seat or project-based):** Annual or project license fee for access to the MorphoAI platform, with tiered pricing based on number of engineers, number of active projects, or compute consumed for design search. The standard enterprise CAD and PLM pricing model (PTC, Siemens, Dassault Systemes) uses seat-based licensing at $10K-$50K per seat per year.

**Design-as-a-service:** MorphoAI runs the design search on behalf of the client and delivers a set of validated candidate designs for an agreed price per project. Lower barrier to adoption but more capacity-constrained.

Given two paying customers in OEM and system integrator segments, initial ACV is likely in the range of $50K-$500K for project or pilot agreements. Enterprise hardware companies have high willingness to pay for anything that meaningfully compresses R&D timelines — the cost of six months of senior mechanical engineering time ($500K-$1M burdened) dwarfs software licensing fees.

---

## 8. Competitive Landscape

| Competitor | Position | Gap vs. MorphoAI |
|---|---|---|
| Autodesk Fusion 360 Generative Design | Component-level topology optimization | Single-component, not system and assembly level |
| SOLIDWORKS Simulation | Parametric optimization of specified designs | Does not generate novel configurations |
| Ansys | High-fidelity simulation | Validation tool, not design generation |
| Siemens NX | CAD plus simulation | Parametric, not generative at system level |
| Hadrian, Machina Labs | Manufacturing automation | Downstream of design; not in the design generation space |

No existing commercial product specifically addresses system-level machine design generation from component libraries under task and constraint specifications. This is the field the founders created academically, and no commercial product has replicated it.

---

## 9. Expansion Path

**Near-term:** Deepen the OEM and system integrator segments with 5-10 additional paying customers. Build reference cases across two or three machine categories to demonstrate generalizability of the platform.

**12-24 months:** Expand from physical design search to manufacturing process design — integrating design-for-manufacturability constraints into the search algorithm reduces engineering rework between MorphoAI output and actual production. This pulls MorphoAI downstream toward CAM (computer-aided manufacturing) territory.

**24-36 months:** Digital twin integration. As designed machines are built and operated, operational performance data can be fed back into the design search engine to improve future design quality for similar tasks. This creates a data flywheel: more manufactured designs drive better simulation models which drive better future designs.

**Long-term:** Defense and aerospace applications. The UK ARIA relationship and the fundamental capability — generating novel machine configurations under strict constraints — is highly relevant to defense procurement, where design timelines and costs are structurally inefficient. High margin, high barriers to entry, and a pathway enabled by the founders' government relationships.

---

## 10. What Is Missing from Public Data

- Revenue, ACV of the two paying customers, and whether revenue is recurring or project-based
- The specific robotic or machine categories the two paying customers are building — which market segments MorphoAI has validated commercial traction in
- Technical performance benchmarks: how many design candidates does the algorithm evaluate per hour, what percentage of top-ranked candidates prove manufacturable, and how design quality compares between MorphoAI-generated and traditionally-designed machines
- Whether Andrew Spielberg has published recent papers (post-2022) validating the current technical approach
- Ayna's two prior manufacturing companies: what sectors, what scale, and what happened to each
- The ARIA grant deliverables: what does MorphoAI owe the UK government in terms of milestones, IP rights, or geography restrictions on commercialization
- How much of the GBP 2.5MM ARIA grant has been received versus is milestone-contingent
- The team of 7: what are the other five team members' backgrounds and roles

---

## 11. Founder Interview Questions

1. You describe taking in "parts under consideration, constraints, and tasks at hand" to generate design options. Walk me through a concrete example with a real machine type: what are the exact inputs, what does the algorithm produce, and how does an engineer validate and refine the output before proceeding to manufacturing?

2. You claim to be commercializing 10+ years of Harvard and MIT research. Andrew — which specific papers are the foundation, and what is the delta between the academic approach and what is deployed in the commercial product today?

3. Your two paying customers are in OEM and system integrator segments. What machines are they building, what was the design timeline before MorphoAI, what timeline improvement did MorphoAI deliver, and are these customers on recurring contracts or one-time project agreements?

4. Ayna — you founded two businesses in manufacturing technology and set up factories each time. How do those operational experiences inform what you are building at MorphoAI, and does either prior company represent a competitive or channel relationship?

5. The ARIA grant of GBP 2.5MM — what are the grant terms? Are there IP licensing restrictions, geography exclusivity provisions, or milestone deliverables attached to the funding, and how does this interact with commercializing in the US market?

6. Computational design search requires a simulation environment to evaluate candidates. What simulation engines does MorphoAI use, how accurate are they relative to physical testing, and what are the failure modes when the simulation model diverges from physical reality?

7. Your platform requires a "parts under consideration" input. How do you handle the parts libraries that OEMs maintain (often proprietary, often not digitized consistently), and what is the data onboarding burden for a new customer with an unstructured existing parts catalog?

8. Defense and aerospace are natural downstream applications for generative machine design. Has MorphoAI engaged with any defense primes or government procurement programs beyond the ARIA grant, and is this a deliberate strategic path or a future consideration?

9. The IP in your platform — the design search algorithms and simulation integration — is it patented, patent-pending, or trade-secret protected? How defensible is it against a well-resourced incumbent like Siemens or Autodesk deciding to build this capability natively into their product suites?

10. Andrew, you describe your research interests as simulation methods, design algorithms, and digital manufacturing processes. The long-term moat for MorphoAI likely comes from proprietary simulation data and feedback loops from manufactured products. How are you thinking about building that data flywheel, and what do your customers need to agree to in order to enable it?
