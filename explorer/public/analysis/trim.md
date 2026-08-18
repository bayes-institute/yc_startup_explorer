# Trim -- VC Investment Memo

**Batch:** W25 | **Stage:** Active | **Team:** 3 | **Location:** San Francisco
**Tagline:** A foundation model for physics
**Website:** https://trimresearch.com

---

## 1. Industry Reality and Underlying Pain

Physics simulation is the computational backbone of aerospace engineering (computational fluid dynamics for aircraft and turbine design), climate modeling (atmospheric and ocean circulation), autonomous vehicle path planning (real-time collision and trajectory prediction), materials science (molecular dynamics and structural analysis), geophysics (seismic analysis and gravitational wave detection), and drug discovery (protein folding dynamics).

Traditional numerical solvers--finite element methods, finite difference methods, spectral methods--discretize space and time on grids and iterate through each time step. The computational cost scales polynomially with grid resolution (quadratic in 2D, cubic in 3D) and exponentially with problem dimensionality. A 64x64 2D grid requires 4,096 operations per time step; a 128x128 grid requires 16,384. In 3D, a 128-cubed grid requires approximately 2 million operations. Trim published benchmark data makes this scaling problem concrete: training AI physics models with traditional transformer architecture is only possible with regrettably small grid sizes and time lengths, leaving a massive gap between what simulation-dependent industries need and what they can afford to run.

This creates three commercially painful constraints: iterative design workflows where engineers want to run thousands of simulations to explore parameter space but can only afford tens of runs; real-time applications like autonomous vehicle navigation where physics-accurate models are too slow to be useful; and previously computationally infeasible scientific tasks like gravitational wave detection at scale.

---

## 2. Why This Problem Deserves a Company Now

Two forces converge in 2024-2025 to make this tractable.

First, the transformer architecture success on sequential prediction tasks (language, code, image generation) has opened the question of whether attention mechanisms can replace numerical integration for physical systems. The Fourier Neural Operator (FNO) and related work from 2020-2022 demonstrated that neural networks can learn PDE solution operators, establishing the research foundation. However, standard transformer attention scales quadratically with sequence length, which makes it prohibitively expensive for large physics simulations. The innovation space is now about architectural solutions to this scaling problem--which is precisely where Trim contribution lives.

Second, the commercial demand for fast physics simulation has never been higher. Autonomous vehicle companies need real-time collision prediction. Climate tech companies need to run high-resolution climate scenarios faster than current HPC allows. Materials companies need to simulate molecular dynamics at scales that are computationally gated today. The gap between what simulation-dependent industries need and what traditional solvers can deliver economically is growing.

---

## 3. What Customers Did Before

Engineers and scientists relied on two categories of tools. Commercial FEA and CFD solvers (ANSYS, COMSOL, Siemens Star-CCM+, Fluent) are accurate but slow, expensive at $50,000-$500,000 per year for enterprise licenses, and require expert operator knowledge that limits who in an organization can run simulations. High-performance computing clusters (AWS HPC, national lab allocations) allow scale but require jobs to queue for hours and run for hours to days at significant compute cost, making iterative design exploration impractical.

In time-critical applications like AV navigation, physics-accurate simulation was simply not used--rule-based heuristics or simplified dynamics models were substituted instead. In design optimization, engineers ran a small number of high-fidelity simulations and extrapolated, missing the global optimum because they could not afford the sample density required to adequately explore parameter space.

---

## 4. Product Mechanics

Trim trains a foundation model (the Trim Transformer) for physics simulation using traditional physics simulations as training data--treating classical numerical solvers as teachers and training a neural surrogate to match their outputs at a fraction of the computational cost. This is conceptually analogous to knowledge distillation: the expensive traditional solver runs once to generate training data, and the learned model approximates the solver outputs at inference-time cost that is orders of magnitude lower.

The architecture uses Galerkin-type multi-linear attention, which scales linearly in both grid dimensions and grid size (versus quadratic scaling for standard attention). Published benchmarks on the Navier-Stokes fluid dynamics dataset demonstrate more than 90% reduction in memory usage versus a standard PyTorch transformer using softmax attention, 3.5x faster computation per epoch, and equivalent validation loss. As grid size and sequence length increase, these advantages become more pronounced.

The model is available as an open-source Python package (pip install trim-transformer) and is positioned as a "constant-time lossy lookup table" for physical systems. The "foundation model for physics" framing signals the ambition to train a single large model that generalizes across physical domains rather than training separate domain-specific surrogates for each application.

---

## 5. Key Wedge and Differentiation

The core technical wedge is the linear-attention architecture (Galerkin-type versus softmax attention), which solves the fundamental scaling problem that has prevented transformer-based physics models from operating on realistic grid sizes. At 90% memory reduction and 3.5x speed improvement on a standard benchmark while maintaining equivalent accuracy, the numbers are compelling if they generalize beyond fluid dynamics.

The open-source approach (pip install) creates developer adoption and academic validation without requiring a sales team, and allows the research community to stress-test the architecture claims before commercial deployment. The "foundation model" framing is the big strategic bet: if Trim can generalize across physical domains the way GPT generalizes across language tasks, the model becomes a platform rather than a single-use tool--a substantially more valuable position than a best-in-class fluid dynamics surrogate.

The founder background (NRC-licensed reactor operator, published quantum physics with Princeton, astrophysics with LLNL) provides domain credibility that pure ML practitioners lack and opens access to government and national lab funding programs and customer relationships.

---

## 6. Customer Profile

Near-term customers are likely research labs and AI and ML teams at engineering companies already experimenting with neural surrogates for simulation: aerospace OEMs, autonomous vehicle companies, climate tech startups, and computational materials science groups. The open-source package is a developer adoption channel that leads to paid API access or on-premise deployment contracts for production-scale use.

Longer-term enterprise customers include organizations currently running expensive commercial FEA and CFD workflows for design iteration who want a faster alternative, autonomous vehicle companies that need real-time physics-accurate prediction rather than simplified dynamics models, and defense and national lab contractors that run computationally expensive simulations where speed improvements directly translate to faster research cycles.

---

## 7. Business Model and Pricing

Not yet publicly disclosed, and as a W25 company with 3 people, likely pre-revenue or in early customer discovery. Plausible models include API-based pricing (per simulation run or per compute hour), analogous to OpenAI API pricing; enterprise license for on-premise deployment of the foundation model; and government research grants and SBIR or STTR funding through DOE or DOD programs (Emanuel Gordis background at NRC and LLNL likely facilitates access to these channels).

The open-source model is primarily a distribution strategy rather than a revenue model--it builds community adoption, attracts academic validation, and creates a pipeline of commercial users who eventually need production-grade infrastructure, fine-tuned domain models, or support contracts.

---

## 8. Competitive Landscape

Academic and research: DeepMind GraphCast (weather prediction), NVIDIA FourCastNet (atmospheric modeling), Meta ESM (protein structure). These are domain-specific rather than general-purpose physics models, which is the key positioning distinction.

Commercial: Ansys SimAI (ANSYS neural surrogate offering for CFD), Cadence Clarity (EM simulation with ML acceleration). Both are backed by incumbent CAE vendors with existing enterprise relationships and domain-specific training data advantages.

Startups: Pasteur Labs (scientific AI, raised $100M+), Genesis Therapeutics (drug discovery simulation), Extropic (physical AI chips). The most important competitive question is whether a general-purpose physics foundation model is achievable or whether domain-specific models will dominate each vertical. If domain-specific models win, Trim TAM is much smaller than the foundation model thesis implies.

---

## 9. Expansion Path

The roadmap likely progresses through physical domains in order of commercial demand and data availability: fluid dynamics (Navier-Stokes) is already demonstrated; structural mechanics (FEA for materials and components); heat transfer and thermal management (electronics, aerospace); electromagnetics (antenna design, radar cross-section); multi-physics coupling (fluid-structure interaction for aerospace and automotive applications).

Each new domain expands TAM and creates a compounding advantage if the foundation model approach allows transfer learning across domains. The gravitational wave detection use case, if commercializable through collaboration with LIGO or Virgo, would be a prestigious proof point that opens government and national lab channels with substantial budget.

A potential second-order opportunity is becoming the default simulation layer for AI-native design tools--next-generation CAD and generative design platforms that need embedded physics prediction to evaluate design variants without routing each one through a traditional solver.

---

## 10. What Is Missing from Public Data

This is an extremely early-stage research company. There are no disclosed customers, revenue, or commercial pilots. The Trim Transformer has been released as open source but there is no data on adoption rate, download count, or external validation beyond the internal Navier-Stokes benchmark.

The founder team appears to be one person (Emanuel Gordis)--no co-founder is listed in the company data, which is a significant risk for a technically ambitious company attempting to build a physics foundation model spanning multiple physical domains. The generalization claim (one model for all physics) is the most important and least validated aspect of the thesis. Performance beyond fluid dynamics has not been published. It is also not clear whether the Galerkin attention scales to 3D problems at production resolution.

---

## 11. Founder Interview Questions

1. You appear to be a solo founder--do you have co-founders or key hires in progress, and what does the team composition need to look like to build a physics foundation model at production scale across multiple physical domains?

2. The Navier-Stokes benchmark is compelling--how does the Trim Transformer perform on a second physical domain such as structural mechanics or electromagnetics, and when will you have published results on cross-domain generalization?

3. What is your current revenue or first commercial customer, and is there a paid pilot underway with an aerospace, AV, or climate tech company that can validate the performance claims in a production context?

4. The foundation model thesis requires enormous amounts of training data from traditional simulators--how much simulation data have you generated so far, what physical domains does it cover, and what does the compute cost of training at meaningful scale look like?

5. ANSYS has launched SimAI and NVIDIA has FourCastNet--how does the Trim Transformer performance compare to these on their target domains, and why would an engineering team choose Trim over a model backed by an incumbent CAE vendor with existing enterprise relationships?

6. Emanuel Gordis background includes NRC reactor operator certification and LLNL astrophysics research--are there specific government or national lab funding opportunities (SBIR, DOE, DARPA) that are already in process, and what customer relationships exist through those channels?

7. The "constant-time lossy lookup table" framing implies accuracy tradeoffs--what is the acceptable accuracy loss for commercial applications, and have you quantified where the model breaks down or produces unreliable outputs?

8. What does go-to-market look like for a physics foundation model--do you sell an API, an on-premise model, a fine-tuned domain model, a SaaS simulation interface, or some combination?

9. The autonomous vehicle use case (real-time path planning) and the gravitational wave detection use case are at opposite ends of the latency and precision spectrum--which customer archetype do you plan to prioritize first for commercial development, and why?

10. If the foundation model approach fails to generalize across physical domains and domain-specific models prove superior for each vertical, what is the fallback strategy--do you become a best-in-class fluid dynamics surrogate, or does the thesis require multi-domain generalization to be commercially viable at scale?
