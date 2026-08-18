# 1910 (1910 Genetics / 1910.ai) — VC Analyst Investment Memo

**YC Batch:** W19  
**Headquarters:** Boston, MA  
**Category:** AI-Native Biotech / Multimodal Drug Discovery Platform  
**Team:** ~20 employees  
**Founded:** 2018  
**Website:** http://1910.ai (previously 1910genetics.com)  
**Data Confidence:** Medium-High — homepage crawled with product details; TechCrunch and Inc. coverage available; Microsoft partnership announcement public

---

## The Industry Reality and Underlying Pain

Drug discovery has a fundamental information problem. The human body is extraordinarily complex, and the interactions between drugs and biological systems happen across multiple simultaneous dimensions — genetic variation, protein structure, cellular signaling, metabolic pathways, immune responses. Historically, pharmaceutical companies have approached each of these dimensions separately, with separate experimental platforms, separate data systems, and separate scientific teams that rarely share information across modalities.

The result is a pipeline development process that is expensive, slow, and systematically prone to late-stage failure. The canonical statistics are sobering: approximately 90% of drug candidates that enter Phase I clinical trials fail to reach approval. Most fail in Phase II, after hundreds of millions of dollars have been spent on manufacturing, toxicology studies, and clinical operations. The primary reason for failure is not that the drugs are unsafe — it is that they do not work as expected. Efficacy failure in Phase II is typically a prediction failure: the preclinical models did not predict human response accurately enough.

1910 Genetics was founded in 2018 on a specific thesis: the prediction failures happen because drug discovery AI has been operating on insufficient data. Each modality — genomics, proteomics, structural biology, cellular imaging, metabolomics — has been siloed in separate datasets that have never been integrated. A model trained on genomics alone cannot capture the protein-level consequences of genetic variation. A model trained on structural biology cannot capture the metabolic consequences of drug-target engagement. The information needed to make reliable predictions exists across all these modalities simultaneously, and no system was integrating it.

1910 is building that integrating layer — what they call a "Multimodal AI Platform for Modality Agnostic Drug Discovery." The claim is audacious: not just better AI for a specific type of drug, but an infrastructure layer that can run discovery programs for both small molecules and biologics simultaneously, integrating data types that no single competitor integrates.

---

## Why 1910, and Why Now

The 2018 founding date is notable. 1910 was building AI drug discovery before it was fashionable — before Recursion went public, before Insilico announced billion-dollar pipeline deals, before "AI drug discovery" became a crowded category. Seven years in, the company has compounding advantages: more proprietary data, more refined models, more learning from experiments run, and deeper industry relationships than companies founded in 2021-2023.

The timing for the multimodal approach is also right because the enabling technologies have matured. High-throughput proteomics (can now generate protein-level data at scale), single-cell genomics (can now study gene expression at cellular resolution), cryo-EM (protein structures now routinely solvable for previously intractable targets), and AI model architectures capable of learning from heterogeneous data types have all advanced significantly in the past five years.

1910's specific competitive claim — "modality agnostic" drug discovery covering both small molecules and large molecules — is a response to the strategic limitation of first-generation AI drug discovery companies, which picked a lane: either small molecules (Schrödinger, Insilico) or biologics (Exscientia, Generate Biomedicines) but not both. The biology does not care about this distinction. Many disease targets are better addressed by one modality or the other, and the choice of modality should be data-driven, not predetermined by the platform.

---

## What Pharmaceutical Companies Did Before Platforms Like 1910

Traditional drug discovery at large pharma operates as a set of sequential, siloed steps: target identification (genomics/genetics team), hit finding (HTS compound library screening), lead optimization (medicinal chemistry), ADMET prediction (DMPK team), and candidate selection (multiple teams collaborating). Each step uses separate tools, separate databases, and separate scientific expertise.

The AI tools available before 1910 and its contemporaries were similarly fragmented: molecular docking software (Schrödinger, Autodock), quantitative structure-activity relationship (QSAR) models for ADMET prediction, and bioinformatics tools for target validation. None of these tools integrated across modalities — a medicinal chemist optimizing a small molecule's potency was not simultaneously receiving input from proteomics data on what protein conformational changes the molecule induces, or from metabolomics data on what metabolic pathways it perturbs.

The consequence was a prediction gap: decisions were made based on incomplete information, and the gap revealed itself in Phase II trial failures. The goal of platforms like 1910 is to close that prediction gap by integrating more information types into earlier-stage decisions.

---

## Product: The ITO Platform and AI Models

From the 1910.ai homepage, the company describes its platform as "ITO™" — infrastructure that integrates wet lab, computational, and proxy data to "reliably drug the undruggable." The specific named AI models include:

**PEGASUS™:** An AI model that "unlocks polarity in cell-permeable cyclic peptides." This is a sophisticated medicinal chemistry AI targeting macrocyclic peptide drugs — a class of molecules that occupy the chemical space between small molecules and biologics, capable of hitting targets (protein-protein interactions, intracellular targets) that neither traditional small molecules nor biologics can efficiently address. The specific technical challenge PEGASUS addresses — cell permeability of cyclic peptides — is one of the hardest problems in the field.

**CANDID-CNS™:** An AI model that "unlocks stereochemistry and beyond Rule of 5 to predict CNS penetration of small molecules." CNS drug development is notoriously difficult because the blood-brain barrier restricts what molecules can reach the brain. CANDID-CNS appears to be a model that predicts CNS penetration for non-traditional molecules (beyond Lipinski's Rule of 5 — the standard medicinal chemistry heuristics for drug-likeness).

These specific model names indicate the company has built targeted AI tools for specific hard problems in drug discovery, not just a general machine learning platform. This specificity is both a product decision and a marketing decision: named, proprietary AI models with specific claims are more credible to pharma buyers than generic "AI drug discovery platform" positioning.

**The Microsoft Partnership (February 2024):** Microsoft and 1910 Genetics announced a partnership to build "the infrastructure layer for drug discovery and development using AI and high-performance computing." This is a significant signal of the company's computational ambition. Microsoft Azure's HPC infrastructure is used for the most computationally intensive AI training and inference workloads. The partnership implies 1910 is running models at a scale that requires enterprise cloud infrastructure — not a small academic-style computation.

**NIH Phase I STTR Grant (2021):** For discovery of novel non-opioid drugs for chronic pain. This validates two things: (1) the technology has merit in government peer-review evaluation, and (2) the company is pursuing a specific therapeutic application (non-opioid pain) with clear public health relevance and significant market value.

---

## Business Model

1910 likely operates across three revenue streams, each with different risk and timeline profiles:

**1. Internal pipeline — potential licensing:** 1910 is discovering its own drug candidates using its platform. If successful, these candidates can be licensed to pharma companies for milestone payments and royalties, or taken to IND and then partnered at a more advanced stage for significantly higher deal values. This is the highest-risk, highest-upside component.

**2. Platform partnerships:** Pharma companies pay to use 1910's ITO platform and AI models for their own target portfolios. These are likely structured as research collaboration agreements with annual fees plus milestone payments tied to platform-enabled discoveries. The Microsoft partnership may have facilitated introductions to Microsoft's pharma customer base.

**3. Non-dilutive government funding:** NIH grants (STTR, SBIR, NCI) are a meaningful capital source for early-stage drug discovery biotechs. 1910 has demonstrated the ability to win competitive NIH funding, reducing dilution while advancing specific programs.

The 20-employee team size at this stage (7 years in) suggests the company has been disciplined about burn — running a serious computational and wet lab operation without excessive headcount growth. This is consistent with a company that has not raised a mega-round but has sustained operations on a combination of grants, platform fees, and strategic investment.

---

## Key Wedge: Modality Agnosticism and the Multimodal Data Advantage

The specific competitive claim that 1910 makes — "modality agnostic" discovery across small molecules and large molecules — matters because it reflects a scientific reality that most AI drug discovery companies ignore for commercial reasons: the optimal therapeutic modality for a given target is often not known at the outset of a drug discovery program.

A platform that can simultaneously evaluate whether a target is best addressed by a small molecule, a cyclic peptide, or a biologic — and can run the computational and experimental workflows for all three simultaneously — is genuinely more scientifically powerful than one that pre-commits to a single modality. The PEGASUS model (cyclic peptides) is evidence of this: cyclic peptides occupy a modality space that most small molecule companies ignore and most biologics companies cannot address.

The "multimodal data" claim — integrating genomics, proteomics, transcriptomics, cellular imaging, and structural biology into a unified model — is the hardest and most defensible part of the platform if it is actually working. Integrating heterogeneous biological data types at scale is a hard data engineering and ML problem. A company that has been working on this for seven years has a compounding data advantage that a 2023-founded competitor cannot replicate quickly.

---

## Competitive Landscape

The AI drug discovery landscape is crowded with well-funded competitors:

| Company | Focus | Differentiation vs. 1910 |
|---|---|---|
| Recursion Pharmaceuticals | Cellular imaging + ML | Phenotypic screening focus; public company; large scale |
| Insilico Medicine | Small molecule generative AI | Small molecule only; specific therapeutic areas |
| Exscientia (acquired by Recursion) | AI-designed small molecules | Small molecule; merged with Recursion |
| Generate Biomedicines | Protein and antibody design | Biologics only; different modality |
| Isomorphic Labs (DeepMind) | Structure-based drug design | AlphaFold pedigree; limited public detail |
| BenevolentAI | Target identification + small molecules | Narrower scope; public company challenges |
| AbSci | AI antibody design | Biologics/antibody focus |

1910's "modality agnostic" positioning is the clearest differentiation: it is claiming to do what none of the above competitors claims — run discovery programs across small molecules, cyclic peptides, and biologics on the same data infrastructure. The verifiability of this claim requires looking at actual pipeline programs, which are not fully public.

---

## What Is Missing from Public Data

- Specific pipeline programs (beyond the pain/non-opioid program) not disclosed
- Revenue structure and ARR not disclosed
- Whether any 1910-discovered compound has advanced to IND-enabling studies
- Specific AI model architectures — "multimodal" is described but the technical implementation is not public
- The specific scope of the Microsoft partnership — paid compute contract, co-development arrangement, or strategic investment?
- Team composition beyond the founder/CEO — who is the chief scientist, who heads computational biology, who leads the wet lab?
- Current fundraising status — has the company raised institutional equity capital beyond the YC batch?

---

## Founder Interview Questions

1. PEGASUS and CANDID-CNS are named proprietary models. Have any candidates discovered or prioritized by these models advanced to IND-enabling studies — and what is the earliest-stage compound that demonstrates real-world validation of the platform's predictive capability?

2. The Microsoft partnership is notable. What specifically does it provide — cloud computing credits, technical collaboration on model architecture, go-to-market access to pharma customers, or equity investment? And what has it materially enabled that you could not have done otherwise?

3. You have been operating since 2018 — seven years. You have 20 people and have not made a public announcement of a large fundraise. What is the capital structure and what has sustained the company operationally over that period?

4. "Modality agnostic" is the core claim. Can you walk me through a specific example where the platform generated a drug candidate for a target and the platform itself recommended pursuing a macrocyclic peptide over a small molecule — and the data that drove that decision?

5. The NIH pain program is public. How is that program progressing, and have any of the non-opioid candidates advanced to lead status or IND-enabling studies?

6. Integrating multiple biological data modalities sounds powerful in theory. In practice, multimodal biological data is messy, heterogeneous, and hard to align. What has been the hardest data integration challenge, and how did you solve it?

7. You describe yourselves as "the only AI-native biotech." Recursion Pharmaceuticals is also AI-native and has 1,000+ employees and is public. What is the specific differentiation between what you do and what Recursion does?

8. What is the target profile for a pharma partnership — which therapeutic area, which target class, which deal structure — and have you signed any partnerships that you can describe in general terms?

9. You mention "small and large molecule therapeutics" and now cyclic peptides via PEGASUS. Is the platform truly capable of all three modalities today, or is one modality more mature than the others?

10. What is the exit vision — building a standalone company with multiple marketed drugs, becoming an AI drug discovery platform that powers the industry, or positioning for acquisition by a major pharma or tech company?
