# Investment Memo: Ligo Biosciences

**Batch:** S24 | **Status:** Active | **Team Size:** 4 | **Location:** San Francisco, CA
**Website:** ligo.bio | **Founders:** Edward Harris, Emily Egerton-Warburton, Arda Goreci
**YC Partner:** Diana Hu | **GitHub:** Open-source AlphaFold3 implementation

---

## 1. Industry Reality and Underlying Pain

The global chemical industry produces roughly $6 trillion in economic output annually while generating approximately 20% of industrial greenhouse gas emissions and consuming 15% of global energy. The industrial processes underlying this output - synthesizing pharmaceuticals, agricultural chemicals, specialty materials, food ingredients, and commodity chemicals - rely predominantly on chemical synthesis routes that require high temperatures, high pressures, toxic solvents, and petrochemical feedstocks. These routes are energy-intensive by design: forcing reactions to occur requires overcoming significant energy barriers.

Enzymes offer a fundamentally different path. Biological catalysts, evolved over billions of years to perform specific chemical transformations, operate under mild conditions (ambient temperature, aqueous environments, neutral pH), produce minimal waste, and can be produced renewably from microbial fermentation. A small number of enzyme-catalyzed processes have already penetrated industrial chemistry: high-fructose corn syrup production, certain pharmaceutical syntheses (statin intermediates, penicillin), and laundry detergent formulations all rely on engineered enzymes. The economic and environmental performance of these enzyme-based routes is demonstrably superior to the chemical alternatives they replaced.

The reason enzyme adoption has been limited to a few processes rather than widespread is the enzyme development bottleneck. Designing an enzyme that catalyzes a specific novel reaction - one nature has not evolved an enzyme for - requires years of trial-and-error iteration: hypothesis, protein engineering, wet-lab testing, analysis, repeat. The cost and timeline of this cycle make enzyme solutions economically unviable for most chemical targets. A pharmaceutical company might wait 5-10 years for a viable enzyme and spend tens of millions of dollars in development - at which point the chemical synthesis alternative, though inferior, is more predictable.

Ligo Biosciences' core premise: deep learning models that understand the principles of catalysis can collapse the enzyme design cycle from years to days, making enzymes economically viable for a vastly larger set of chemical reactions.

---

## 2. Why This Problem Deserves a Company Now

Three structural shifts have converged to make this the right moment:

**AlphaFold and the structure prediction revolution:** DeepMind's AlphaFold2 (2021) and AlphaFold3 (2024) demonstrated that protein structure can be predicted from sequence with near-experimental accuracy. This was not merely an incremental improvement - it was a paradigm shift that validated the proposition that deep learning can learn the physical principles underlying protein function. Ligo Biosciences published an open-source AlphaFold3 implementation (github.com/Ligo-Biosciences/AlphaFold3) that demonstrated Hacker News engagement and technical credibility in the research community.

**Scaling laws for biomolecular models:** The same scaling behaviors that have driven LLM capability improvements appear to apply to protein language models. Training on larger datasets with larger models continues to improve performance on protein function prediction tasks, including catalytic activity. This means that well-resourced teams building and training on proprietary enzyme datasets will achieve compounding model improvements.

**Industrial enzyme market growth:** Demand for sustainable chemistry is accelerating from both regulatory pressure (EU Green Deal, carbon pricing mechanisms) and corporate sustainability commitments. The enzyme market is growing at ~8% CAGR, but the addressable market expansion if enzyme design cycles shortened by 10x would be vastly larger.

**Wet-lab plus ML integration:** Ligo's founding team combines deep learning expertise (Arda Goreci, Oxford computational biology, Google Cloud Research Innovator) with wet-lab biochemistry (Emily Egerton-Warburton, Oxford biochemist with industrial biotech experience) and ML engineering (Edward Harris). The combination of computational and experimental capabilities in a 4-person team is unusual and signals the ability to create closed-loop systems where model predictions are validated and refined through experiment.

---

## 3. What Customers Did Before

Industrial chemical companies and pharmaceutical manufacturers seeking enzyme solutions have historically faced four options:

**Traditional directed evolution:** Systematic mutagenesis of an existing enzyme, testing variants, selecting the best, and repeating - the Nobel Prize-winning technique (Frances Arnold, 2018). Reliable but slow: 3-7 years for a production-ready industrial enzyme, requiring large wet-lab infrastructure.

**Rational protein design:** Structure-guided mutation of specific active-site residues based on mechanistic hypotheses. Faster for small improvements on known enzyme scaffolds, but fails for de novo enzyme design on novel reactions where no natural template exists.

**Commercial enzyme development firms:** CROs like Codexis, Novozymes, and Arzeda offer enzyme engineering services. Expensive ($2-10M+ for a full development program), slow (2-5 years), and typically require the customer to define the reaction target clearly - not a generative design capability.

**Computational tools (Rosetta, FoldIt):** Earlier computational protein design tools existed but required deep expert knowledge to operate, took significant compute time, and had limited generalization to novel catalytic chemistries.

**Doing nothing / sticking with chemical synthesis:** For most chemical targets, the enzyme development cost and time made chemical synthesis the default choice, despite its environmental inferiority. The enzyme opportunity was simply inaccessible.

Ligo Biosciences is attempting to make the enzyme path viable for the large majority of chemical targets where it previously was not - by reducing design cycle time from years to days.

---

## 4. Product Mechanics

Ligo Biosciences is building generative models and experimental systems for enzyme design. Based on public information:

**Core model:** Deep learning models trained on enzyme sequences, structures, and functional data to learn the principles of catalysis. The models can propose enzyme designs for target reactions, predicting which sequence variants are likely to exhibit the desired catalytic activity.

**AlphaFold3-based architecture:** The open-source AlphaFold3 implementation demonstrates that the team has both the capability and the inclination to work with state-of-the-art structure prediction models as a foundation layer. AlphaFold3's ability to model protein-ligand interactions (crucial for understanding enzyme active site geometry) makes it a natural starting point for enzyme design models.

**Muon optimizer research:** The team's June 2026 research post ("How Muon Lost Its Geometry") reveals sophisticated ML engineering capability - identifying a systematic scaling error in a widely-adopted optimizer that affected trillion-parameter training runs. This directly concerns how to train biomolecular structure prediction models (like AlphaFold3-style networks) correctly at scale. The paper demonstrates the team's ability to contribute original, high-impact ML research while building their core product.

**Experimental feedback system:** The join page describes building "systems for programmable enzyme design across data, modeling, and experimental feedback" - suggesting an active wet-lab component that generates proprietary training data and validates computational predictions.

**Design-to-experiment cycle:** The proposed workflow collapses traditional enzyme development: computational model generates enzyme candidates, wet-lab tests candidates, results feed back into model training, improved model generates better candidates. The target is weekly enzyme design iterations rather than annual.

---

## 5. Key Wedge and Differentiation

Ligo Biosciences operates in a space where technical depth is the primary differentiator. The wedge is:

**Generative vs. optimization:** Most existing computational enzyme tools optimize existing enzyme scaffolds through iterative improvement. Ligo's stated capability is generative design - proposing enzyme sequences for target reactions where no natural template exists. This is a qualitatively different and harder problem, and solving it well would access a vastly larger market.

**Integrated experimental system:** Pure computational enzyme design companies depend on external CROs or customer wet-labs for experimental validation, creating a feedback delay of months. A team that runs its own experimental system can generate proprietary training data and close the design-experiment loop internally.

**ML research capability:** The Muon optimizer paper is a strong signal. A team that can identify scaling geometry errors in widely-deployed ML frameworks and publish the correct mathematical correction is operating at the frontier of ML engineering - not building downstream applications of existing tools. This depth matters for training large enzyme foundation models.

**Open-source strategy:** Publishing an open-source AlphaFold3 implementation (which drove Hacker News attention in September 2024) is a deliberate visibility play - it demonstrates capability, builds research credibility, and attracts talent. For a 4-person team in a research-heavy domain, research visibility functions as a form of enterprise sales credibility.

**Founder composition:** Edward Harris (ML engineering), Arda Goreci (computational biology, ML scaling research), Emily Egerton-Warburton (Oxford biochemistry, wet-lab experience in bacterial biofuel and vaccine design) - this founding team composition is rare. Most enzyme biotech companies are either pure wet-lab teams that build computational tools as an afterthought, or pure ML teams that lack the experimental capacity to validate and generate proprietary data.

---

## 6. Customer Profile

Ligo Biosciences' primary customers will be industrial chemical manufacturers seeking enzyme-based alternatives to existing chemical synthesis routes:

**Pharmaceutical manufacturers:** Custom enzyme development for key process steps in API (active pharmaceutical ingredient) synthesis; highest willingness to pay, but complex regulatory requirements for manufacturing process validation.

**Specialty chemical companies:** Enzyme-catalyzed synthesis of fine chemicals, flavors, fragrances, and agricultural chemical intermediates where selectivity and sustainability are valued.

**Commodity chemical producers:** Large-volume chemical production where small improvements in enzyme performance translate to significant cost and energy savings; lower margin but high volume.

**Industrial biotechnology companies:** Companies already operating enzyme-based production processes (fermentation, biocatalysis) seeking improved enzyme performance for existing applications.

**Food ingredient manufacturers:** Enzyme-catalyzed production of specialty food ingredients under strict food-grade standards.

The typical buyer is a VP of Research and Development or Head of Process Chemistry at an established chemical or pharmaceutical company. The commercial model is likely contract-based - Ligo designs enzymes for specific customer target reactions, with milestone payments tied to enzyme performance outcomes.

---

## 7. Business Model and Pricing

Enzyme design businesses have historically operated on one of several models:

**Contract enzyme design services:** Customer pays for a design program targeting a specific reaction; fees structured around time-and-materials or milestone-based payments tied to performance thresholds. Revenue is project-based and lumpy.

**Licensing model:** Ligo designs a generically valuable enzyme and licenses the design IP to multiple manufacturers; predictable royalty revenue stream but requires upfront investment and commercial risk on the enzyme's utility.

**Product sale:** Ligo produces the enzyme (through fermentation) and sells it as a specialty product; highest margin potential but requires manufacturing infrastructure and working capital.

**Platform licensing:** Licensing access to the computational enzyme design platform itself to large chemical companies with internal R&D capabilities; SaaS-like recurring revenue but requires the platform to be sufficiently differentiated from what the customer could build internally.

At S24 with 4 people, Ligo is likely early in commercial validation - potentially running early paid pilot programs with a small number of industrial partners or pharma companies. Revenue is likely pre-$1M. The path to scale runs through demonstrating a specific enzyme design that succeeds in an industrial context, then using that reference case to drive larger contract programs.

---

## 8. Competitive Landscape

**Direct competitors:**

- **Arzeda:** Pioneer in computational enzyme design; uses Rosetta-based methods; more established but pre-generative-AI methodology; recent acquisition by Genomatica suggests consolidation dynamics
- **Codexis:** Public company (CDXS); leader in directed evolution-based enzyme engineering; strong IP and customer relationships; less computationally sophisticated in generative design
- **Novonesis (merged Novozymes and Chr. Hansen):** World's largest enzyme company; massive existing enzyme catalog; R&D budget significantly larger than any startup; risk of building competitive computational capabilities internally
- **Ginkgo Bioworks:** Broad synthetic biology platform including enzyme development; public; well-capitalized; not specialized in enzyme design but has relevant capabilities
- **Generate Biomedicines / EvolutionaryScale:** Protein generative model companies; not enzyme-specific but have relevant foundational model capability

**Research group competitors:**
- David Baker lab (UW) has published enzyme design work; academic groups can be both collaborators and future startup competition

**Ligo's competitive position:** Earlier stage and less resourced than most named competitors, but potentially more technically sophisticated in ML-native generative enzyme design. The research output (AlphaFold3 open-source, Muon optimizer paper) provides a signal of technical differentiation that pure commercial competitors cannot easily match.

---

## 9. Expansion Path

**Target reaction expansion:** Begin with specific high-value reaction classes where generative enzyme design has clear advantages over existing solutions (e.g., specific pharmaceutical process steps, novel chemical transformations with no natural enzyme template). Demonstrate success in 1-2 reaction classes before expanding to broader chemical space.

**Proprietary dataset accumulation:** Each design-experiment cycle generates proprietary enzyme sequence-structure-function data. This dataset becomes a compound competitive advantage - models trained on proprietary data outperform models trained only on publicly available data (PDB, UniProt, enzyme databases).

**Foundation model development:** With sufficient proprietary data and demonstrated model performance, the path leads to a general enzyme foundation model that can be applied across chemical space without bespoke development for each reaction class.

**Platform licensing:** Once the foundation model demonstrates generalization, licensing it to industrial partners with internal R&D capabilities creates a recurring revenue stream that scales without proportional headcount growth.

**Vertical integration into enzyme production:** If Ligo designs enzymes that achieve commercial production standards, the option to produce and sell enzyme products directly (rather than only licensing designs) becomes available - higher margin but requires manufacturing partnerships or infrastructure.

**Climate impact pathway:** As the model capability expands and the cost per enzyme design drops, the economics improve for lower-margin commodity chemical applications where the environmental impact is largest. This is the long-term version of the company's vision - enzyme-catalyzed green chemistry at industrial scale.

---

## 10. What Is Missing from Public Data

Almost all commercial information is absent, which is expected for a 4-person S24 company in deep tech:

- **Experimental validation data:** No public data on whether Ligo's computationally designed enzymes actually work in wet-lab testing. This is the critical first proof point - a predicted enzyme that shows measurable catalytic activity on the target reaction validates the core technology.
- **Customer or partner relationships:** No named commercial partners or pilot customers disclosed. The first signed industrial agreement would be a significant signal.
- **Revenue status:** Pre-revenue or very early revenue; size and source not disclosed.
- **Model benchmark data:** How does Ligo's enzyme design model perform on standard benchmark datasets (ProteinGym, enzyme activity prediction benchmarks) versus Arzeda, published academic methods, or existing tools?
- **Wet-lab infrastructure:** What experimental capacity does the team have - are they running experiments in a shared lab, through an external CRO, or beginning to build internal capacity? The answer determines the speed of the design-experiment feedback loop.
- **Equity and funding history:** No public funding round disclosed beyond YC participation.
- **The role of Edward Harris:** Harris's background is described only as "deep learning for enzyme design" - limited public information about his specific research background and contributions.

---

## 11. Founder Interview Questions

1. Your AlphaFold3 open-source implementation generated significant Hacker News traction. Has this translated into any direct commercial inquiries or industrial partnerships, or is it primarily a talent and research credibility signal?

2. Emily, you have hands-on wet-lab experience with bacterial biofuel production and vaccine design. Have you run any experimental tests on computationally designed enzyme candidates - and if so, what did you find? Specifically, how many designed enzymes showed measurable catalytic activity on a target reaction?

3. Arda, the Muon optimizer post is sophisticated ML research - you identified a scaling geometry error that affected trillion-parameter training runs. How directly does correct Muon scaling with rectangular matrices (specifically the fan-in/fan-out correction) affect your enzyme design training, and can you walk me through how AlphaFold3-style architectures benefit from your findings?

4. The enzyme design to experimental validation to model retraining loop is central to your defensibility thesis. How long does one full cycle take today, and what is your target cycle time in 12 months?

5. The chemical industry produces 20% of industrial greenhouse gases and you are building enzyme alternatives. But the closest commercial analogs (Codexis, Arzeda) have found their primary customers in pharmaceutical synthesis, not commodity chemicals - because pharma can pay for development and commodity chemicals cannot. How are you thinking about this tension in your go-to-market?

6. You are a 4-person team competing in a space where Novonesis has thousands of scientists and decades of enzyme IP, and Ginkgo has hundreds of millions in capital. What is the specific technical capability that you have today that none of them have - and how long before they acquire or build it?

7. Diana Hu is your YC partner. What was her specific skepticism about the enzyme design thesis when you pitched, and what did you show or tell her to overcome it?

8. Your join page says you are building systems for programmable enzyme design across data, modeling, and experimental feedback and want to hire engineers, data scientists, researchers, and wet-lab biologists. What is the current split of effort between the computational and experimental sides of the lab, and how does that need to shift over the next 6 months?

9. The first industrial customer for a new enzyme design capability faces significant validation burden - they need to trust that a computationally designed enzyme will be stable, selective, scalable in fermentation, and safe for their process. What is your proposed validation package for a first commercial partner, and what milestone triggers payment?

10. If your model works as designed, you can reduce enzyme development time from years to days. Who benefits more from that compression - a large chemical company that currently runs its own enzyme development programs, or a company that could not afford enzyme development at all before Ligo? And which of those is your first target customer?
