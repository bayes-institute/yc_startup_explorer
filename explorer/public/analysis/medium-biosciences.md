# Investment Memo: Medium Biosciences

**Batch:** S21 | **Stage:** Active (seed-stage) | **Location:** San Francisco | **Team:** 6 | **Founded:** 2021

---

## 1. Industry Reality and Underlying Pain

Affinity reagents, including antibodies, nanobodies, and other binding proteins, are the foundational tools of modern biological research and diagnostics. They are used in everything from basic immunology experiments to diagnostic assays to therapeutic applications. The market for research-grade antibodies and affinity reagents is estimated at $3-5B annually, growing at 6-8% per year driven by expanding life sciences R&D spend and the proliferation of proteomics, spatial biology, and diagnostic development.

The problem is that getting a high-quality affinity reagent for a specific target is painful, slow, and often fails. Traditional antibody development relies on immunizing animals, harvesting hybridomas, screening thousands of clones, and validating what works, a process that takes 3-12 months, costs $20,000-$200,000+, and frequently produces reagents that do not work reliably across applications or antibody lots. Even catalog antibodies from established suppliers have notorious reproducibility problems: a 2016 Nature analysis estimated that roughly 50% of commercially available antibodies fail to perform as described.

For diagnostic developers, the problem is more acute: they need reagents with very specific binding kinetics, cross-reactivity profiles, and lot-to-lot consistency that generic catalog products rarely provide.

---

## 2. Why This Problem Deserves a Company Now

The convergence of computational protein design, structural prediction (AlphaFold2, RFdiffusion, ProteinMPNN), and high-throughput experimental screening has made AI-guided affinity reagent design a technically viable approach for the first time. The AlphaFold2 release in 2021, the same year Medium Biosciences was founded, represented the opening of a new era where protein structure prediction is no longer the rate-limiting step.

Companies that can combine computational design of candidate binders using AI tools, high-throughput experimental validation, and iterative learning from experimental feedback can now produce validated, high-performance affinity reagents in weeks rather than months.

The timing is right for another reason: the life sciences tools market is expanding rapidly due to GLP-1 drug development, spatial biology platforms (10x Genomics, Vizgen), proteomics (Olink, SomaScan), and the proliferation of novel diagnostic modalities. All of these generate demand for reagents against novel targets that catalog suppliers have not yet characterized.

---

## 3. What Customers Did Before

Research teams and diagnostic developers needing custom affinity reagents have historically had three options:

- Commercial antibody catalogs (Abcam, Cell Signaling, R&D Systems, Thermo Fisher): Broad coverage for well-studied targets, but often fail for novel targets, rare splice variants, or applications requiring specific binding properties. Reproducibility problems are well-documented.
- Custom antibody CROs (GenScript, Creative Biolabs, ProSci): Traditional immunization and hybridoma approach. Takes 3-12 months, significant cost, and no guarantee of success for difficult targets.
- In-house development: Large pharma and biotech companies maintain internal antibody teams. Expensive, slow, and a distraction from core drug development work.

The common thread: slow, expensive, and unreliable for non-standard targets.

---

## 4. Product Mechanics

Medium Biosciences uses AI-driven protein design to design affinity reagents computationally, then experimentally validates them. The workflow:

1. Customer provides a target (protein, epitope, antigen with specific binding requirements)
2. Medium uses computational design tools to generate candidate binder sequences
3. Candidates are synthesized and screened experimentally for binding affinity, specificity, and application-relevant performance
4. Validated reagents are delivered to the customer with experimental data

The key claim is delivery in weeks, not months, a compressed cycle time relative to traditional immunization approaches. For diagnostic developers in particular, this speed advantage directly accelerates their product development timelines.

The founders are MIT-trained (Hassan Kane: CS/AI; Adil Yusuf: CS/Biology), positioned to bridge computational design and experimental biology, which is the critical dual competency in this space.

Advisor quality is strong: Emily LeProust (CEO of Twist Bioscience), Melissa Starovasnik (ex-VP Protein Sciences at Genentech), and Debora Marks (Professor at Harvard Medical School, a pioneer in evolutionary protein structure analysis). These are substantive advisors with deep connections into the life sciences tools ecosystem.

---

## 5. Key Wedge and Differentiation

The wedge is speed-to-validated-reagent for novel or difficult targets. This is the pain point where traditional suppliers fail most consistently: well-studied targets have existing catalog options, but novel targets, hard antigens, and application-specific requirements leave customers with no good off-the-shelf solution.

AI-guided design provides two specific advantages over traditional approaches. First, it can generate candidate binders for targets where immunization-based methods struggle, such as conserved epitopes where immune tolerance suppresses antibody generation, toxic antigens, and conformational epitopes. Second, it can rationally optimize binding properties including affinity, selectivity, and stability rather than relying on random clone screening.

The network effect over time: as Medium validates more reagent-target pairs, their training data improves, their design cycle shortens, and their success rate increases. This learning flywheel is the basis for a durable technical moat.

---

## 6. Customer Profile

Two primary segments:

Academic and biotech research teams: Need high-quality reagents for novel targets in basic and translational research. High volume of requests, moderate individual deal sizes ($5,000-$50,000 per project), fast sales cycles. Value speed and reliability over price optimization.

Diagnostic developers: Companies building new diagnostic assays (IVD, point-of-care, multiplex panels) that require reagents with specific binding kinetics, cross-reactivity, and lot-to-lot consistency. Larger deal sizes, longer relationships, and higher willingness to pay for performance guarantees. This is likely the higher-margin segment.

---

## 7. Business Model and Pricing

Project-based fee-for-service: customers pay for AI-designed, experimentally validated reagents on a per-project basis. This is the standard model for custom CRO services in the life sciences.

Revenue model evolution likely follows this path:
- Phase 1 (current): Fee-for-service custom design projects. Revenue per project, moderate throughput.
- Phase 2: Catalog of AI-designed reagents for targets in high demand. Recurring revenue from reagent sales, much better unit economics.
- Phase 3: Platform licensing or partnership with diagnostic companies that embed Medium design capabilities into their development workflow.

The catalog model is the unlock: once Medium has validated a reagent for a given target, that reagent can be sold repeatedly to many customers, transforming a services business into a product business.

---

## 8. Competitive Landscape

- Twist Bioscience: DNA synthesis enabler expanding into antibody discovery. Advisor Emily LeProust presence suggests a relationship; Twist is more likely a supply chain partner than a competitor.
- Absci: AI-driven antibody design focused on therapeutics rather than research reagents. Different customer segment.
- BigHat Biosciences: AI antibody design primarily targeting therapeutic antibody development.
- GenScript, Creative Biolabs: Traditional custom CRO competitors with massive existing customer bases. Incumbents, but slow to adopt computational design at scale.
- Abcam (now part of Danaher): Dominant catalog provider. Not directly competing in custom design but sits in the adjacent market.

The key competitive question is whether traditional CROs will add AI-design capabilities internally, and whether the big platforms (Thermo Fisher, Merck Life Science) will acquire into this space.

---

## 9. Expansion Path

Near-term: Build a validated catalog of AI-designed reagents for high-demand targets. Transform the current project-by-project revenue model into recurring reagent sales. Focus on spatial biology and multiplex diagnostics as high-growth application segments.

Medium-term: Partner with diagnostic developers as a preferred reagent design partner embedded into their IVD development workflow. These are multi-year relationships with high retention.

Long-term: Expand from affinity reagents into adjacent protein design applications including enzymes, biosensors, and protein-based therapeutics discovery tools. The computational design infrastructure transfers to many protein engineering problems.

Platform opportunity: License the design and screening platform to large pharma companies that want internal AI-designed reagent capability without building the infrastructure themselves.

---

## 10. What Is Missing from Public Data

- Revenue and customer traction: No disclosed ARR, number of customers, or project volume. The company is 5 years post-founding at seed stage, and the absence of a growth financing round is a data point worth exploring.
- Technical validation: No published benchmarks comparing Medium reagent performance against traditional custom CRO outputs or catalog alternatives.
- Specific AI methodology: What design tools are they using, whether proprietary models, open-source tools like RFdiffusion and ProteinMPNN, or a combination?
- Catalog progress: Is there any public-facing catalog of available AI-designed reagents, or is everything still custom project-based?
- Customer names: "Trusted by leading teams" is vague. Academic labs, biotech, or diagnostic developers?

---

## 11. Founder Interview Questions

1. You are now 5 years post-founding at a team of 6. Can you walk us through the revenue trajectory, and what has been the main growth constraint?

2. What is your experimental validation throughput today, how many candidate binders can you screen per week, and how does that limit the number of projects you can take on simultaneously?

3. How are you thinking about the transition from fee-for-service projects to a catalog model? Do you have a catalog today, and what are the economics of a catalog sale vs. a custom project?

4. Which specific AI-guided protein design tools are you using? Are you building proprietary models, using open-source tools like RFdiffusion and ProteinMPNN, or some hybrid? What is genuinely proprietary vs. assembled from public tools?

5. What is your success rate for delivering a validated, high-performance reagent on a custom project, and how does that compare to what customers would expect from a traditional CRO?

6. Your advisors include Emily LeProust (Twist) and Melissa Starovasnik (ex-Genentech). How actively involved are they, and have those relationships translated into business development opportunities?

7. Your strongest customer segment, is it academic labs, biotech research teams, or diagnostic developers? Which has the highest repeat purchase rate, and which are you optimizing for in the next 12 months?

8. How do you think about the risk that GenScript or Creative Biolabs adds a computational design tier to their existing CRO services and undercuts you on price with their existing customer relationships?

9. Spatial biology and multiplex diagnostics are high-growth application areas that need validated multi-target reagent panels. Are you actively targeting these segments, and do you have any customers in these areas today?

10. What would it take to get from your current team size and throughput to a state where Medium Biosciences has defensibly processed enough design-validation cycles to have a training data advantage over any new computational entrant?
