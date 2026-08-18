# Godela â€” VC Investment Memo

**Batch:** P25 (Spring 2025)
**Stage:** Early-stage
**Location:** San Francisco, CA
**Team Size:** 10
**Website:** godela.ai
**YC URL:** https://www.ycombinator.com/companies/godela

---

## 1. Industry Reality and Underlying Pain

Engineering simulation is one of the most consequential bottlenecks in hardware product development. A mechanical engineer designing a data center cooling rack, an aerospace team iterating on a wing profile, or a semiconductor team optimizing die thermal dissipation all rely on the same fundamental tool: high-fidelity physics simulation. The dominant platforms â€” ANSYS Fluent, Siemens STAR-CCM+, COMSOL Multiphysics, Abaqus â€” are powerful but punishingly slow and expensive.

A single computational fluid dynamics (CFD) simulation can take hours to days on a high-performance computing cluster. Setting up geometry, meshing, defining boundary conditions, and validating solver convergence requires expert-level knowledge â€” often a PhD-trained simulation engineer. Large hardware companies staff entire simulation teams. Smaller companies either buy expensive consultant time or, more commonly, run a fraction of the experiments they need to run, making design decisions with incomplete information.

Physical prototyping adds another layer: a single hardware prototype in aerospace or semiconductor packaging can cost tens of thousands to hundreds of thousands of dollars and take weeks to fabricate. The result is that R&D cycles stretch to months when physics questions could theoretically be answered in minutes given the right tool.

The underlying pain is not that simulation is unavailable â€” it is that simulation is rationed. Engineers cannot afford to ask every question they want to ask.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2025 the right moment:

**Neural operator maturity.** The academic literature on physics-informed neural networks (PINNs), Fourier Neural Operators (FNO), and DeepONet has moved from proof-of-concept to demonstrably useful surrogate models on bounded physical domains. Training on existing simulation data â€” rather than first-principles physics â€” has proven to be a viable shortcut for parametric design spaces. Research from Harvard, Stanford, MIT, and industrial labs like Intel now shows that surrogate models can achieve near-solver accuracy for well-defined engineering problems.

**AI hardware demand explosion.** The AI infrastructure buildout is driving massive demand for data center thermal management. Hyperscalers are building at unprecedented scale, and thermal engineers are the bottleneck. Godela's data center thermals use case is not a future market â€” it is the highest-urgency problem in hardware engineering right now.

**Forbes recognition.** Being featured in Forbes as one of "Three Big Projects That Win The AI Prize In Silicon Valley" (Sep 2025) signals that the concept is penetrating mainstream technical consciousness, not just academic circles.

---

## 3. What Customers Did Before

Before Godela, engineers had three options:

**Traditional solvers:** ANSYS, COMSOL, Siemens STAR-CCM+. Weeks of setup and compute per design iteration. Requires simulation-specialist staff. HPC cluster access. Per-solver license fees that run $50Kâ€“$200K+ annually for enterprise packages.

**Physical prototypes:** Build it, test it. Week-to-month lead times. Costs range from thousands (PCB thermal test) to hundreds of thousands (aerospace structural testing). Provides ground truth but zero parametric insight.

**Internal reduced-order models:** Large aerospace/defense companies (Boeing, Lockheed, Raytheon) and semiconductor firms (Intel, NVIDIA) build proprietary surrogate models internally. This requires dedicated ML research teams and is inaccessible to any company without that scale of R&D investment.

The net result is that design iteration speed is gated by simulation capacity, not engineering intuition.

---

## 4. Product Mechanics

Godela operates as a three-stage platform:

**Train:** The customer uploads their existing simulation data â€” CFD runs, FEM results, experimental datasets. Godela trains a physics-constrained surrogate model on the specific system's governing behavior. The model learns the parameter space the customer has already explored.

**Explore:** Engineers interact via natural language queries. "Increase airflow in zone 3 by 15%." "What happens to peak temperature if I reduce the heatsink fin density by 20%?" The model returns physics-accurate answers in under one second, versus hours or days for a traditional solver run.

**Optimize:** Godela runs automated design optimization across thousands of configurations â€” the example shown is 4,200 configurations evaluated in 18 minutes, with a 10.1% reduction in peak temperature. This is the highest-value mode: it converts the surrogate model from a query tool into a design recommendation engine.

Current domains: data center thermals, electronics cooling, aerodynamics, electromagnetics, structural analysis. The "Build Your Own" capability allows customers to onboard arbitrary physical systems.

Key technical claim: solver-level accuracy at seconds-level inference speed, after an upfront training phase on existing simulation data.

---

## 5. Key Wedge and Differentiation

**The wedge is data center thermals.** This is the highest-urgency engineering problem in 2025 â€” every AI chip company (NVIDIA, AMD, Intel), hyperscaler (AWS, Google, Microsoft, Meta), and data center OEM (Dell, HPE, Supermicro) is scrambling to design cooling infrastructure for next-generation GPU and TPU clusters. Thermal design is a rate-limiting bottleneck because the power density of AI chips has outpaced the ability of traditional CFD workflows to keep pace with iteration cycles. Godela's speed advantage is most impactful here.

**Differentiation from alternatives:**

- NVIDIA Modulus (open source, requires significant ML expertise, no product layer)
- Neural Concept, Monolith AI (focused on aerodynamics/automotive; European market; no natural language interface)
- ANSYS Discovery (real-time approximation, not surrogate model training on customer data)

Godela's specific differentiation: training on the customer's own simulation data (rather than general physics priors), natural language querying, and a product-layer that engineers can use without ML expertise. The workflow mirrors what a simulation expert does â€” but 100x faster and without requiring HPC access.

---

## 6. Customer Profile

**Primary buyer:** Thermal engineers, mechanical engineers, and aerospace engineers at hardware companies. The decision maker is typically a VP of Engineering, Head of Hardware, or Senior Principal Engineer.

**Initial target segment:** AI infrastructure companies (chip designers, server OEMs, data center operators) where thermal simulation is the immediate bottleneck. These companies have existing simulation data from prior CFD runs and the budget to pay for speed.

**Secondary segments:** Aerospace primes and Tier 1 suppliers (aerodynamics, structures), semiconductor packaging companies (electronics cooling), and automotive OEMs (electromagnetics for EV motor design).

**Buyer characteristics:** Technically sophisticated, already running traditional simulations (so they have training data), and acutely aware of the cost of simulation bottlenecks. They are not being sold on the concept of simulation â€” they are being sold on a faster, cheaper, more accessible version of what they already do.

---

## 7. Business Model and Pricing

No pricing data is publicly available. Based on the product architecture, the likely model is:

**Platform subscription + compute:** Annual or monthly SaaS fee per engineering team or per domain model, with usage-based compute charges for training and inference. This mirrors how companies like Weights and Biases or Runway price AI-intensive platforms.

**Enterprise contracts:** For large semiconductor and aerospace customers, multi-year enterprise agreements with dedicated model training and support are the natural commercial structure.

**Pricing anchors:** ANSYS enterprise licenses run $50Kâ€“$200K+ per year. A single HPC simulation job at a cloud compute provider costs $100â€“$10,000 depending on complexity. Godela's value is compressing thousands of simulation runs into a single trained model â€” the ROI case is clear: replace $2M/year of HPC compute with a $200K Godela subscription and get 100x faster iteration.

---

## 8. Competitive Landscape

**Traditional solvers (incumbents):**
- ANSYS (now Synopsys, approximately $35B acquisition) â€” dominant in FEM/CFD, but no surrogate model product
- Siemens Simcenter STAR-CCM+ â€” strong in automotive/aerospace
- COMSOL â€” strong in multiphysics, academic-heavy

**AI physics startups:**
- Neural Concept â€” aerodynamics focus, European, geometry-based deep learning
- Monolith AI â€” UK-based, general surrogate modeling, funded but limited US penetration
- Simulation Intelligence â€” academic spinout, early
- Autodesk Forma / Generative Design â€” downstream, architectural focus

**Big tech:**
- NVIDIA Modulus â€” open source physics ML framework, requires deep ML expertise to use
- Google DeepMind physics research â€” research stage

**Godela's defensibility:** Customer-specific trained models create switching costs. Once a company's simulation portfolio is converted into a Godela model, the model embeds institutional knowledge that cannot be easily replicated elsewhere. The more simulations a customer has run, the better their Godela model becomes â€” creating a data flywheel within each customer relationship.

---

## 9. Expansion Path

**Phase 1 (2025â€“2026):** Land in data center thermals with AI infrastructure companies. Build reference customers at NVIDIA, AMD, or hyperscaler hardware teams.

**Phase 2 (2026â€“2027):** Expand to adjacent domains â€” electronics cooling (natural extension), semiconductor thermal (same buyer profile), aerospace aerodynamics. Add multi-domain co-simulation capability.

**Phase 3 (2027+):** Platform play â€” a marketplace or model hub where simulation models trained by one customer can be generalized and licensed to others. This is the network-effect version of the business: Godela becomes the repository of physics intelligence across physical domains.

**Adjacent opportunity:** Real-time control systems. A trained surrogate model could drive real-time hardware control decisions (e.g., adaptive cooling in a data center), moving from design tool to operational intelligence.

---

## 10. What Is Missing from Public Data

- Accuracy benchmarks: No published data comparing Godela's surrogate model accuracy to ANSYS or STAR-CCM+ on specific problem types. This is the core technical claim and needs validation.
- Training data requirements: How much simulation data does a customer need before a useful model can be trained? This is a key adoption barrier.
- Customer names and revenue: No disclosed customers or ARR.
- Pricing: No pricing data.
- Model generalization: Whether Godela's models are customer-specific or can generalize across similar physical systems â€” critical for the business model.
- Error handling: How the system communicates uncertainty when queried outside the training distribution.
- Forbes signal: The Sep 2025 Forbes mention is notable but the article content is unknown â€” whether it covers technical depth or is a profile piece matters.

---

## 11. Founder Interview Questions

1. What is Godela's measured accuracy gap versus ANSYS Fluent or STAR-CCM+ on your first three production customer problems, and how do you handle cases where the surrogate model is queried outside its training distribution?

2. How much existing simulation data does a customer need to upload before the trained model becomes useful? What is the minimum viable dataset size you have validated?

3. Data center thermals is the current wedge â€” which specific companies are paying customers today, and what does the contract structure look like (flat SaaS, compute usage, or hybrid)?

4. The Forbes mention implies external validation, but how are you differentiating Godela from NVIDIA Modulus, which is free and open source? What is the buyer's counterargument when they ask why they would not just hire a couple of ML engineers to do this in-house?

5. Cinnamon built AI products at Google and hardware at Apple â€” what specific product intuitions from those companies are shaping Godela's go-to-market, and what mistakes from Big Tech product development are you actively avoiding?

6. Abhijit built surrogate models for semiconductor manufacturing at Intel â€” how many of Intel's simulation pain points directly map to what Godela is building, and have any of those former Intel colleagues become early customers or design partners?

7. The three-stage workflow (Train, Explore, Optimize) assumes customers have existing simulation data. How do you serve customers who want to start from scratch â€” a startup building novel hardware with no prior simulation history?

8. Physics simulation is a regulated domain in aerospace and defense â€” how do you plan to address certification requirements (DO-178C, MIL-SPEC) that may require explainability and validation of AI-generated results?

9. What is the path to multi-physics co-simulation â€” for example, thermal-structural coupling â€” and how does the model architecture handle the interaction between multiple physical domains?

10. You are 10 people in P25. What does the company look like in 18 months, and what is the single metric you are most focused on driving between now and your next raise?
