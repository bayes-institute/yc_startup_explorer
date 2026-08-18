# Investment Memo: WhiteLab Genomics

**Batch:** YC W22
**Stage:** Series A / Growth
**Location:** Paris, France
**Team Size:** 40
**Industries:** Artificial Intelligence, Gene Therapy, Cell Therapy, Genomics
**Website:** https://whitelabgx.com

---

## 1. Industry Reality and Underlying Pain

Gene and cell therapy represents the most promising and most capital-intensive frontier in modern medicine. AAV-based gene therapies, RNA therapies (mRNA, siRNA, ASOs), and cell therapies (CAR-T, in vivo CAR-T) are moving from rare disease orphan indications into broader oncology, CNS, and ophthalmology applications. The FDA has approved over 30 gene and cell therapy products since 2017, with hundreds more in clinical pipelines.

The core bottleneck is not the science - it is the experimental iteration cycle. Developing an effective genomic medicine requires selecting the right therapeutic target, designing the right delivery vector (AAV serotype, lipid nanoparticle formulation, lentiviral design), engineering the right payload, and optimizing bioproduction - all of which involve enormous experimental search spaces. Traditional wet-lab-only approaches require years of trial-and-error experiments costing tens of millions of dollars before reaching the clinic.

The success rate for genomic medicines entering Phase 1 is below 10% using standard approaches. The average development timeline for a gene therapy is 10-15 years from concept to approval. These numbers represent both the severity of the problem and the scale of the opportunity for computational acceleration.

---

## 2. Why This Problem Deserves a Company Now

Several forces converge to make computational genomic medicine design viable now:

First, protein language models (ESM-2, AlphaFold2, and successors) have created a new class of tools that can predict protein structure and function from sequence alone with unprecedented accuracy. This was not commercially viable before 2021. WhiteLab AAV capsid engineering work explicitly leverages ESM-2 combined with reinforcement learning.

Second, multiomics data generation has exploded. Single-cell RNA sequencing, spatial transcriptomics, proteomics, and mass cytometry have produced enormous datasets characterizing cell types, tissue distributions, and receptor expression at a resolution that enables in silico target identification. WhiteLab biomarker atlas (1,000+ datasets, 850+ cell types) is built on this infrastructure.

Third, regulatory agencies including the FDA have become more receptive to in silico evidence packages as part of IND submissions, reducing the friction of bringing computationally-designed candidates into clinical testing.

Fourth, large pharma (Sanofi, Novartis, Roche, AstraZeneca) are all actively building or licensing cell and gene therapy pipelines, creating demand for computational partners who can de-risk the earliest stages of discovery.

---

## 3. What Customers Did Before

Biopharmaceutical companies approaching genomic medicine development before WhiteLab:

- **Empirical screening** - synthesizing hundreds of AAV capsid variants or siRNA sequences and testing them in vitro and in vivo, burning through millions of dollars per round of experiments
- **Academic collaborations** - partnering with university labs for early-stage computational biology; slow, IP-complicated, and not optimized for pharma timelines
- **Internal computational biology teams** - major pharma companies have built their own ML groups, but these teams lack the specific proprietary data and specialized models for genomic medicine vector engineering
- **CRO partnerships** - traditional contract research organizations offering wet-lab-only services; no computational acceleration
- **Licensing designed AAV variants from academic labs** - slow, expensive, and limited to what the academic lab happened to generate

There is effectively no commercial platform offering the specific combination of in silico design, AI-optimized vector engineering, and experimental validation across AAV, lentiviral, and nanoparticle modalities that WhiteLab targets.

---

## 4. Product Mechanics

WhiteLab core product is the ALFRED platform (AI-Led Framework for Rational Exploration in Drug design), which operates across four integrated modules:

1. **Biomarker Atlas and Target Identification** - A curated atlas of 1,000+ datasets across 850+ cell types combining RNA sequencing, protein analysis, and ontology mapping. Used to identify tissue-specific receptors and delivery targets for therapeutic payloads.

2. **Cell Surface Protein Identification** - A proprietary deep learning model (ensemble of 100 ESM-2 learners with cross-validation and hyperparameter optimization) that predicts whether a protein is located at the cell surface based solely on amino acid sequence.

3. **AAV Capsid Engineering** - Protein language models (fine-tuned ESM-2) combined with reinforcement learning to design novel AAV capsid sequences with improved tissue specificity, immune evasion, and manufacturability. The RL agent applies four actions (deletion, addition, substitution, inversion) over amino acid sequences with rewards tied to viable sequence generation.

4. **Payload Design and Non-Viral Vector Design** - In silico design for mRNA, siRNA, and nanoparticle delivery systems; supports CAR-T construct design and optimization.

The platform is integrated with wet lab validation capabilities through external academic and CRO partnerships to experimentally validate in silico designs, creating a closed-loop in silico / wet lab / model improvement cycle.

---

## 5. Key Wedge and Differentiation

WhiteLab wedge is the combination of:

- **Proprietary curated data** - the biomarker atlas and structural biology database are not replicable quickly; building 1,000+ datasets across 850+ cell types represents years of curation work and academic partnership
- **Domain-specific model architectures** - fine-tuned ESM-2 models for genomic medicine tasks are more specialized than general protein language models; the ensemble cell surface prediction model and RL-based AAV design pipeline represent genuine IP
- **Multi-modality coverage** - most computational biology platforms specialize in a single modality (AAV OR RNA OR non-viral); WhiteLab covers all three, making it a platform partner rather than a point solution
- **French TechBio ecosystem positioning** - WhiteLab has been selected for French Tech 2030, French Tech Health20, and organized TechBio France, giving it regulatory access and partnership advantage in a market where Sanofi, Debiopharm, and other major genomic medicine investors are based

Named partners include Sanofi, Debiopharm, Cytiva, Siren Biotechnology, Imagine Institut, and Institut de la Vision - a strong signal of commercial validation.

---

## 6. Customer Profile

**Primary customers:**
- Large pharma genomic medicine programs (Sanofi, Roche, Novartis, AstraZeneca) seeking to accelerate IND-enabling studies through computational pre-screening
- Mid-sized gene therapy biotechs that have validated a target but need to optimize delivery vector design before clinical trials
- Academic medical centers with translational programs (Imagine Institut, Institut de la Vision) that need computational support for moving discoveries toward clinical application
- Bioproduction and CDMO partners (Cytiva) seeking to optimize manufacturing processes for gene therapy vectors

**Deal structure:** WhiteLab appears to operate on research collaboration agreements - milestone-based deals where WhiteLab delivers in silico candidates or optimization recommendations in exchange for research fees and milestone payments. Some deals likely include downstream royalties or equity participation if candidates advance clinically.

---

## 7. Business Model and Pricing

Not publicly disclosed in detail, but the genomic medicine computational biology model typically follows one of these structures:

- **Research services model:** Pharma partners pay per-project fees for specific computational biology analyses (target identification, capsid engineering, payload design). Revenue is tied to project volume. Gross margins are reasonable but scale is limited by team capacity.
- **Platform licensing model:** Partners license access to ALFRED for internal use, with recurring SaaS-like fees plus milestone payments. Higher scalability but requires the platform to be sufficiently self-service.
- **Co-development with IP participation:** WhiteLab co-develops candidates with pharma partners and retains a royalty interest in clinical advancement. Higher risk but asymmetric upside if a WhiteLab-designed candidate reaches commercialization.

Given the team size of 40 people and the partner list including Sanofi and Debiopharm, the company is likely generating meaningful research services revenue and potentially some milestone payments.

---

## 8. Competitive Landscape

- **Recursion Pharmaceuticals** - AI drug discovery platform; focused on phenotypic drug discovery using imaging and multiomics; not specialized in vector engineering for gene therapy
- **Dyno Therapeutics** - direct competitor in AAV capsid engineering using ML; well-funded, partnered with Sarepta and AstraZeneca; represents the most comparable competitive threat to WhiteLab AAV work
- **Encoded Therapeutics** - AAV capsid engineering using directed evolution combined with ML; focused on CNS
- **4D Molecular Therapeutics** - directed evolution of AAV capsids; clinical stage
- **Absci** - AI protein design for biologics; broader than gene therapy but could expand into viral vector engineering
- **Inceptive Nucleics** - RNA design using deep learning; competes with WhiteLab RNA therapy module
- **Codon Biosciences** - AAV capsid engineering; direct competitor in the viral vector space

The competitive landscape in AI-driven gene therapy design has intensified significantly since 2022. WhiteLab differentiation from Dyno Therapeutics likely lies in multi-modality coverage, European pharma relationships, and the non-viral vector and RNA design capability.

---

## 9. Expansion Path

1. **Deepen existing pharma partnerships** - convert research agreements into long-term platform licenses; aim for Sanofi to become a reference anchor customer
2. **Expand into bioproduction optimization** - AAV and lentiviral manufacturing is a multi-billion dollar market; WhiteLab has a stated bioproduction module in development
3. **In-house pipeline development** - use ALFRED to identify proprietary therapeutic candidates and develop them internally or in co-development joint ventures
4. **US market expansion** - partner with U.S. academic medical centers and mid-sized gene therapy companies; hire U.S.-based business development leadership
5. **Platform regulatory strategy** - work with FDA and EMA to establish in silico evidence packages as accepted components of IND submissions

The long-term prize is capturing royalties on clinically advanced genomic medicines designed using ALFRED - a business model that would generate non-linear returns on the platform investment.

---

## 10. What Is Missing from Public Data

- **Clinical validation** - the value of the platform ultimately depends on whether in silico-designed candidates actually work in humans; no clinical data on ALFRED-generated candidates is publicly available
- **Revenue figures** - no public ARR, deal values, or revenue trajectory disclosed
- **Competitive positioning vs. Dyno Therapeutics** - Dyno is the most funded direct competitor; how WhiteLab differentiates in head-to-head situations is unclear
- **Wet lab capabilities depth** - the website describes wet lab validation as available but the nature of this (in-house vs. partner CROs) is ambiguous
- **IP portfolio** - one patent on AAV capsid design is mentioned; the breadth and defensibility of the patent estate is unknown
- **Funding history and burn rate** - a 40-person team is expensive; total capital raised and runway are not publicly disclosed

---

## 11. Founder Interview Questions

1. ALFRED has designed candidates in silico - how many have advanced to wet lab validation, and of those, how many have demonstrated the predicted phenotypic characteristics (tissue targeting, immune evasion, efficacy markers) in animal models?

2. Dyno Therapeutics is the best-funded competitor in AI-driven AAV capsid engineering, with Sarepta and AstraZeneca as partners. In a head-to-head pitch against Dyno, what is your specific technical and commercial differentiation?

3. Your platform spans AAV, lentiviral, non-viral, RNA, and cell therapy modalities. Is this multi-modality a genuine integrated platform or a portfolio of loosely connected tools? Where is the deepest technical moat?

4. What is the commercial structure of your Sanofi partnership - is it a research services agreement, a platform license, or a co-development deal with milestone payments? What does a successful outcome of that partnership look like?

5. The genomic medicine field moves fast - AlphaFold3, ESM-3, and new protein engineering tools are released regularly. How do you maintain a technical edge when the underlying foundation models are open-source and available to all competitors?

6. Your biomarker atlas covers 850+ cell types across 1,000+ datasets. How much of this data is proprietary (generated by WhiteLab or exclusively licensed) vs. publicly available and accessible to competitors?

7. What is your current ARR and growth rate? How many active commercial partnerships do you have, and what is the average deal size?

8. You have 40 people in Paris - what is the team composition (ML engineers, computational biologists, wet lab scientists, business development), and what is the annual burn rate?

9. The ultimate value capture in drug development is royalties on approved drugs. Do any of your current partnerships include milestone or royalty provisions tied to clinical advancement?

10. France is your home base, but the largest genomic medicine investment is in the U.S. and UK. What is the specific plan and timeline to establish a meaningful commercial presence in the U.S. market?
