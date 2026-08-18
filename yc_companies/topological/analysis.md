# Topological — Investment Memo

**Batch:** YC S25
**Stage:** Pre-seed / Seed
**Location:** San Francisco, CA
**Team Size:** 2
**Tagline:** Physics-based foundation models for CAD optimization

---

## 1. Industry Reality and Underlying Pain

Mechanical engineering design is one of the last major technical disciplines not meaningfully accelerated by AI. Hardware teams at aerospace, defense, automotive, and industrial manufacturers operate on month-to-quarter design iteration cycles while software counterparts ship daily. The bottleneck is physics.

Topology optimization — finding the most materially efficient structure given loads, constraints, and boundary conditions — is essential in advanced product design. Weight reduction in aerospace saves fuel. Material efficiency lowers manufacturing cost. Structural performance in medical implants affects safety. The dominant classical methods (SIMP, level-set, evolutionary algorithms) rely on iterative finite element analysis (FEA) solvers. A single topology optimization run on a moderately complex geometry takes hours to days on high-end compute clusters. Complex multi-constraint problems can be intractable in practice.

The commercial tools that dominate — Altair OptiStruct, Ansys Topology Optimization, nTopology, MSC Nastran — are decades old at their core. They require deep expert knowledge to set up, offer no generative capability, and provide no manufacturability feedback during optimization. They generate structures that must then be re-examined for printability, machinability, or casting feasibility — often sending teams back through multiple manual revision loops.

The underlying pain is time-to-design-closure: hardware companies spend enormous engineering hours in simulation loops that could theoretically be compressed by orders of magnitude.

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this moment viable.

First, synthetic data generation at scale is now practical. Physics simulation data can be generated programmatically across thousands of geometry-and-load combinations, creating raw material for pre-training spatial foundation models without needing proprietary enterprise datasets.

Second, neural architectures for 3D geometric and physical reasoning have matured. Graph neural networks, point cloud transformers, and implicit neural representations have each demonstrated that learned models can approximate physics solvers at useful accuracy. The convergence of these architectures with modern pretraining pipelines opens the door to a foundation model that generalizes across geometries, materials, and loading conditions.

Third, hardware teams have demonstrated willingness to pay for speed. The success of Ansys, Dassault Systemes, and Siemens NX as high-margin enterprise software companies proves engineering simulation is a large, recurring, defensible spend.

The 1930x speed improvement is not a marginal gain — it collapses the optimization loop from the timescale of an engineering sprint to the timescale of a design review meeting, fundamentally changing how hardware teams iterate.

---

## 3. What Customers Did Before

Before Topological, hardware engineers had three options, all painful.

The dominant approach was running traditional FEA-based optimizers like Altair OptiStruct or Ansys Topology. These produce good results but require expert setup and long solve times. Most organizations dedicate specialized simulation engineers to run these tools rather than allowing design engineers to iterate directly, creating a handoff bottleneck.

The second approach was manual design intuition combined with selective simulation verification. Engineers design based on experience and rule of thumb, validating with FEA only at key review gates. This produces heavier, less optimized structures that over-engineer for safety margin to compensate for iteration scarcity.

The third approach was outsourcing optimization to specialist consultancies or running it on rented HPC clusters. This is expensive, slow, and creates IP concerns for aerospace and defense customers.

None of these approaches gave design engineers direct, fast, AI-assisted topology generation as an interactive part of their workflow.

---

## 4. Product Mechanics

Topological’s first model, UToP-v1, is a physics-informed neural network trained to perform topology optimization. The model takes as input a problem specification — geometry (design domain), load cases, boundary conditions, material properties, and manufacturing constraints — and outputs an optimized structural layout.

Key technical claims:
- Less than 5% compliance error vs. ground truth FEA validation (compliance is the standard energy-based metric for structural efficiency)
- 1930x faster than conventional iterative methods
- Incorporates manufacturability constraints — the model understands additive manufacturing, casting, or machining limitations as part of the solution space

The physics-based foundation model framing suggests pre-training on large-scale simulation datasets covering diverse geometries and loading conditions, enabling generalization beyond specific geometries seen during training. This is the key differentiator from prior deep learning topology optimization work, which was narrowly trained on fixed domain geometries.

The integration path into existing workflows is critical. Engineering teams use CAD platforms (SolidWorks, Catia, NX) and simulation environments (Ansys, Abaqus, Nastran). Topological’s value depends on whether UToP-v1 connects via API from within those environments or requires geometry import/export, which adds friction.

---

## 5. Key Wedge and Differentiation

Topological’s wedge is the combination of speed, physics fidelity, and manufacturability awareness in a single generative model, where prior tools forced a trade-off between at least two of these three properties.

The 1930x speed claim changes market behavior: optimization goes from a gated expert task to an interactive design capability. A design engineer can explore 50 structural variants in the time it previously took to run one. This democratizes the capability across a broader set of users within a hardware organization, not just FEA specialists.

Manufacturability integration is the defensibility layer. A model that outputs clean, print-ready or machinable designs without a secondary constraint-check loop generates direct workflow value. Competitors who bolt manufacturability on as a filter after optimization cannot match this without retraining their core models.

The physics-based foundation model framing positions Topological for model expansion: future models could cover thermal optimization, fluid dynamics, electromagnetic optimization, or multi-physics co-optimization — each a separate billion-dollar software market today.

The team’s pedigree (CS/MechE and CS/Physics/Math from Stanford, NASA physics simulation experience, RL and pretraining research background) is the near-term moat. This is a hard technical problem requiring deep expertise at the intersection of physics simulation, 3D geometry, and modern ML architectures.

---

## 6. Customer Profile

Primary buyer: Engineering software decision-makers at hardware-intensive companies — VP of Engineering or Director of Simulation/CAE at companies in:

- Aerospace and defense (airframe manufacturers, satellite bus builders, UAV developers)
- Automotive OEMs and Tier 1 suppliers working on lightweighting
- Medical device manufacturers (implant design, surgical robotics)
- Consumer electronics with structural packaging constraints (AR/VR headsets, wearables)
- Industrial equipment and robotics manufacturers

The daily user is the mechanical or simulation engineer working in CAD/FEA environments. The economic buyer is the engineering manager or VP who controls simulation software licenses.

Early customers are likely additive manufacturing-forward shops where topology optimization is a core workflow, as these organizations have the highest willingness to adopt new optimization paradigms. Defense primes and aerospace OEMs have large budgets and high stakes but longer sales cycles and security requirements.

---

## 7. Business Model and Pricing

No pricing data is publicly available. The most natural models are:

**API-per-solve pricing**: Charge per topology optimization job submitted, similar to how cloud FEA services (SimScale, Rescale) price compute. Aligns price with value delivered and scales with customer usage.

**Enterprise SaaS subscription**: Annual license per seat or per team, similar to how Ansys and Altair sell. Target for larger customers who need predictable budgets and priority SLAs.

**CAD plugin / integration licensing**: Revenue share or license fees tied to integrations with SolidWorks, CATIA, or Ansys environments.

The software analog (Ansys, Altair) commands $15K to $100K+ per seat per year for advanced simulation licenses. If Topological can demonstrate equivalent or superior results at a fraction of the computational cost, similar per-seat pricing is defensible with a strong ROI argument based on simulation engineer time savings.

---

## 8. Competitive Landscape

**Direct topology optimization software:**
- Altair OptiStruct / Inspire: Market leader, FEA-based, deep CAD integration, expensive, slow
- Ansys Topology Optimization: Bundled with Ansys suite, similar limitations
- nTopology: Improved geometry workflow but not AI-generative, no speed breakthrough
- Frustum (acquired by PTC): Early ML-based topology startup, now embedded in PTC ecosystem

**AI-for-simulation startups:**
- Several academic spinouts have not yet commercialized at product scale
- No clear incumbent has shipped a physics-based foundation model for topology optimization at the performance levels Topological claims

**Key risk:** The major CAE vendors (Ansys, Altair, Siemens) have R&D budgets and customer relationships to develop competing AI capabilities. Historical precedent — Ansys’s slow AI adoption despite enormous R&D — suggests a 3 to 5 year window before incumbents close the gap.

---

## 9. Expansion Path

Near term: Establish UToP-v1 as the standard for structural topology optimization across additive manufacturing use cases. Build deep integrations with SolidWorks, Ansys, and Fusion 360 to embed in existing engineer workflows.

Medium term: Expand the foundation model family. UToP-v1 covers structural compliance optimization. Next models could cover thermal management, fluid domain topology, electromagnetic shielding geometry, and packaging optimization — each a separately valuable product sold to the same hardware engineering buyer.

Longer term: Become the computational design platform layer for hardware teams — the equivalent of GitHub Copilot for software engineers, but for physics-constrained design. This could include full design-space exploration from functional specifications and real-time design feedback during the CAD modeling process.

---

## 10. What Is Missing from Public Data

- No revenue or customer count disclosed
- No detail on which CAD or simulation platforms UToP-v1 currently integrates with
- No information on training data composition or scale (synthetic vs. real-world FEA outputs)
- Unclear whether the 1930x speed benchmark generalizes across diverse problem types or is specific to a fixed geometry class
- No manufacturing constraint coverage specifics (additive only? CNC? injection molding?)
- No mention of uncertainty quantification — does the model report confidence on its outputs?
- Go-to-market strategy (direct sales, channel partners, integration partnerships) is absent
- No detail on early customer engagements or pilots

---

## 11. Founder Interview Questions

1. UToP-v1 reports less than 5% compliance error — is this measured against a fixed benchmark geometry set, across diverse geometry types, or validated on actual customer engineering problems? What is the tail behavior on complex multi-constraint scenarios?

2. How was the training dataset constructed? Was it entirely synthetic (auto-generated FEA outputs), or did you incorporate proprietary datasets from engineering partners, and how does composition affect generalization to novel geometries?

3. What manufacturing constraints does the current model encode — only additive manufacturing, or also CNC, casting, or injection molding — and how are those constraints represented internally versus applied as a post-processing filter?

4. When an engineer uses UToP-v1 today, what does the workflow look like end-to-end? Does it connect directly to a CAD environment, or does it require geometry export, model submission, and result re-import?

5. Who are your first three paying customers or pilots, what was the design problem they submitted, and what happened to their design process as a result?

6. The large CAE vendors (Ansys, Altair) have announced AI roadmaps. What does your 18-month technical lead look like, and what would it take for a well-resourced incumbent to close the gap?

7. Topology optimization is one problem class. Which physics domain do you expand to next — thermal, fluids, electromagnetic — and does your current architecture generalize there or require a new model architecture for each?

8. Defense and aerospace are natural buyers given weight-reduction stakes but have long certification and security requirements. Are you pursuing commercial industrial or medical device customers first, and what does your security posture look like for regulated industries?

9. The 1930x speed claim eliminates the iteration bottleneck — have you validated that design engineers (not just FEA specialists) actually use the tool differently when they have fast optimization, or does speed alone not change the workflow?

10. What does the company look like in 24 months in the scenario where one of the major CAE platforms acquires a competing AI topology startup versus the scenario where it does not?
