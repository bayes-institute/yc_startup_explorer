# Algen Biotechnologies -- VC Analyst Investment Memo

**YC Batch:** W20 | **Location:** San Francisco, CA | **Category:** AI Drug Discovery, CRISPR, Biotech
**Team:** 15 | **Founded:** 2018 | **Website:** algenbio.com
**Data Confidence:** Medium -- $555M AstraZeneca deal is a strong signal; website content sparse

---

## Industry Reality and Underlying Pain

Drug discovery has a fundamental productivity problem that has worsened despite massive increases in R&D spending. The pharmaceutical industry spent approximately $250 billion globally on R&D in 2023, yet the number of novel drugs approved per year has remained stubbornly low. The core inefficiency is target identification: identifying which biological mechanisms (genes, proteins, pathways) to inhibit or activate to treat a given disease, without causing unacceptable side effects. Traditional target identification relies on a combination of genetic epidemiology, biochemistry, and labor-intensive laboratory screening -- all of which are slow, expensive, and result in high failure rates in clinical trials (over 90% of drug candidates that enter Phase 1 fail to reach approval).

Algen Biotechnologies is focused on a specific class of therapeutic targets that has historically been underexplored: RNA messages. The central dogma of molecular biology describes information flowing from DNA to RNA (transcription) to protein (translation). Most drugs target proteins -- but RNA, the intermediate, represents a large class of potential therapeutic targets that are difficult to study using traditional biochemistry because RNA molecules are transient, context-dependent, and exist in specific cellular states. Understanding which RNA messages drive disease in specific cell types (single-cell resolution) requires both experimental throughput that traditional assays cannot provide and computational power to interpret the resulting data.

The CRISPR revolution changed the experimental feasibility of this problem. CRISPR screens -- where CRISPR is used to systematically modulate thousands of genes simultaneously and observe the phenotypic consequences -- can now be conducted at single-cell resolution using single-cell RNA sequencing (scRNA-seq) as the readout. This generates datasets of enormous size and complexity: millions of cells, each with the expression profile of thousands of genes, across many experimental conditions. Interpreting these datasets to identify true therapeutic signal from noise requires machine learning at a scale and sophistication that most pharmaceutical companies cannot deploy internally.

## Why This Problem Deserves a Company Now

Algen was founded in 2018 and participated in W20, at the beginning of the CRISPR therapeutic wave and the early days of single-cell genomics becoming a practical research tool. The convergence of three technologies -- CRISPR gene editing for systematic functional genomics, single-cell RNA sequencing for high-resolution phenotypic readout, and machine learning for pattern detection in biological data -- created a new class of target identification capability that was simply not possible with earlier tools.

The AstraZeneca deal announced in October 2025 ($555M total value, structured as upfront payment plus milestones, focused on immunology targets) is the clearest possible validation of this timing thesis. AstraZeneca is paying for access to Algen CRISPR and ML-based target discovery platform to accelerate its own immunology pipeline. A deal of this size from a top-5 pharma company signals that the platform has produced target candidates that AstraZeneca believes are clinically credible.

## What Customers Did Before

Pharmaceutical companies traditionally identified drug targets through a combination of human genetics (GWAS studies identifying disease-associated variants), biochemical pathway analysis, and competitive intelligence from academic publications. Target validation then required years of laboratory work to confirm that modulating the target produces the desired therapeutic effect without toxicity. This process is slow (5-10 years from target identification to first clinical candidate) and expensive (hundreds of millions of dollars per program).

For RNA-modulating therapeutics specifically, the previous approach relied on antisense oligonucleotides (ASOs) and siRNA, which are blunt instruments -- they suppress a specific RNA but do not help identify which RNA to target in the first place. The target identification problem is where the bottleneck was.

## Product Mechanics

Algen platform combines CRISPR-based functional genomics with single-cell RNA sequencing and machine learning to identify disease-driving RNA messages at single-cell resolution. In practice, this involves designing CRISPR screens to systematically modulate gene expression in disease-relevant cell types, capturing the single-cell transcriptomic readout to observe which RNA messages change in response, and using ML models to identify which changes are causally linked to disease phenotypes versus confounders.

The output of this platform is a prioritized list of RNA targets -- specific RNA molecules whose modulation is predicted to produce a therapeutic effect in a given disease context, with supporting evidence from the systematic functional genomics data. These targets can then be pursued therapeutically using ASO, siRNA, mRNA, or other RNA-modulating modalities. The company positions itself as first-in-class -- identifying targets that have not been previously recognized or drugged.

## Key Wedge and Differentiation

The wedge is the combination of CRISPR functional genomics (providing systematic, causally interpretable target data rather than correlational data from genetics alone) and single-cell resolution (allowing target identification in specific disease-relevant cell types rather than bulk tissue). Most competing platforms either use CRISPR without single-cell resolution, or use single-cell data without the systematic CRISPR perturbation that allows causal inference. The ML layer on top of this data is the computational moat -- it requires both biological domain expertise and ML engineering sophistication to extract meaningful therapeutic signal.

The founder profile strengthens this: CEO Chun-Hao Huang is described as a bioengineer from the Jennifer Doudna Lab (the Nobel Prize-winning CRISPR lab at UC Berkeley), and CBO Christine Du is described as a biotech commercialization expert. The combination of world-class CRISPR scientific pedigree with commercial expertise is the right founding team for a platform play that needs to both generate high-quality science and translate it into pharma partnerships.

## Customer Profile

The customer is a large pharmaceutical company with significant R&D budgets in therapeutic areas where RNA-targeting therapeutics are relevant. AstraZeneca in immunology is the confirmed case. Oncology, rare disease, neurology, and cardiovascular disease are other logical targets for expansion. The deal structure (collaboration plus milestones) is standard for platform-pharma partnerships -- the pharma company pays for access to the platform and validated targets, and Algen receives milestone payments as those targets advance through development.

## Business Model and Pricing

Algen operates on a pharma partnership model: upfront license and collaboration fees plus development milestone payments and eventually royalties on approved drugs. The AstraZeneca deal of $555M total value is the clearest data point on deal size, though the breakdown between upfront and milestones is not publicly disclosed. This model creates lumpy but potentially enormous revenue -- a single milestone payment can be $50M+ for a Phase 1 entry. The business is capital-intensive during the discovery phase but the economics of a single royalty-bearing approved drug can justify years of platform investment.

## Competitive Landscape

The CRISPR-based drug discovery space is competitive and well-funded. Recursion Pharmaceuticals (public) uses ML on imaging data to identify drug targets. Insitro (Daphne Koller) uses ML on genomics and cellular imaging. Sana Biotechnology focuses on in vivo cell engineering. Maze Therapeutics uses functional genomics for rare disease target identification. Specifically for RNA-targeting approaches, Arrowhead Pharmaceuticals, Ionis Pharmaceuticals, and Alnylam Pharmaceuticals are established players in ASO/siRNA therapeutics, though they are not primarily platform companies.

The differentiation Algen must maintain is the specific combination of CRISPR single-cell screens and RNA target identification -- if Recursion or Insitro pivot to incorporate this approach, they bring more resources. The first-mover advantage on immunology targets (validated by the AstraZeneca deal) is meaningful but not permanent.

## Expansion Path

The AstraZeneca deal is likely not the last pharma partnership -- it is the first. The standard playbook for platform companies in this space is to execute multiple parallel partnerships across different therapeutic areas and company partners, using each partnership to fund platform development and generate validation that attracts the next partnership. Cancer (immuno-oncology specifically) is a natural second therapeutic area given the immunology expertise evidenced by the AstraZeneca focus. Rare diseases are another logical area where RNA-targeting therapeutics have shown strong clinical validation (Alnylam approved drugs in rare genetic conditions).

## What Is Missing from Public Data

The Algen website is sparse with essentially placeholder content (the crawled content contained Lorem ipsum). Key unknowns include: the specific structure of the AstraZeneca deal (upfront vs milestones breakdown), how many target programs are in the Algen pipeline, whether Algen retains any co-development rights on AstraZeneca-partnered programs, the specific RNA target classes being pursued in immunology, and the platform validation state beyond the AstraZeneca deal.

## Founder Interview Questions

1. The AstraZeneca deal is $555M total value -- what is the upfront component, and what milestones would need to be hit to realize the full value?
2. How many RNA targets has your platform identified and validated to date, and at what stage of validation are the most advanced ones?
3. What is the specific CRISPR screen design that produces single-cell resolution data, and how does this differ technically from what Recursion or Insitro are doing?
4. Does Algen retain any co-development or co-commercialization rights on programs partnered with AstraZeneca, or is this a pure target licensing arrangement?
5. You are partnered with AstraZeneca in immunology -- are you running parallel discussions with other pharma companies in oncology or rare disease, and what is your target for additional partnership revenue in the next 12 months?
6. The Doudna Lab connection is a powerful credibility signal -- what aspects of the Algen platform are directly derived from Jennifer Doudna Lab research, and is there an IP relationship with UC Berkeley?
7. What is the typical timeline from CRISPR screen to validated target candidate in your current workflow, and what is the cost per target identified?
8. How do you build proprietary ML models for biological data interpretation, and what data advantages do you have relative to competitors?
9. The Abu Dhabi Life Sciences Innovation Summit shortlisted you as a finalist in 2024 -- are you pursuing partnership or funding opportunities in the Middle East alongside the AstraZeneca deal?
10. With 15 people and a $555M deal, you appear resource-constrained relative to the scope of the partnership -- how are you structuring the team to deliver on AstraZeneca commitments while continuing to build the platform?
