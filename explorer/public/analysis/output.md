# Investment Memo: Output Biosciences

**YC Batch:** S21
**Stage:** Early-growth (8-person team, 4+ years operating)
**Location:** New York City, NY
**Tagline:** The foundation for the next era of biology
**Website:** https://www.outputbio.com/

---

## 1. Industry Reality and Underlying Pain

Drug discovery has one of the worst return-on-investment profiles of any industry: it takes 10 to 15 years and $2 to $3 billion on average to bring a single drug to market, with a clinical failure rate exceeding 90 percent. The vast majority of that failure occurs because our understanding of biology at the molecular level is incomplete. We do not know, with sufficient precision, how proteins fold and interact, how small molecules modulate those interactions, how those effects cascade through cellular systems, or why a compound that works in a mouse fails in a human.

The fundamental problem is that biological systems are extraordinarily complex and operate across multiple scales simultaneously -- from quantum-level molecular interactions to cellular signaling networks to whole-organism physiology. Current approaches address this complexity by specializing: structural biologists study protein shape, computational chemists model binding affinity, systems biologists model pathway dynamics, clinical researchers study patient outcomes. These disciplines rarely talk to each other in a formalized, machine-readable way. Each produces data in its own format with its own assumptions that cannot easily be integrated into a single unified model.

The result is that drug discovery remains heavily empirical and serendipitous: scientists generate and test hypotheses in cycles measured in months and years, with most hypotheses failing because the underlying biology was more complex than the model assumed. The promise of AI in drug discovery is to compress this cycle by building models that can reason over the full complexity of biological systems -- predicting not just whether a molecule will bind to a target, but whether that binding will have the desired downstream effect in the disease context of a real patient.

---

## 2. Why This Problem Deserves a Company Now

**Foundation model capability has reached a threshold.** The success of AlphaFold2 in 2020 demonstrated that deep learning could solve protein structure prediction at near-experimental accuracy -- a problem that had resisted 50 years of traditional approaches. This proved that biological complexity at the molecular level is, in principle, learnable from data. Output Biosciences is attempting to extend this into a system that reasons over biological interactions causally, not just correlationally.

**Biological data has reached scale.** The genomic revolution (cheap sequencing), protein structure databases (AlphaFold DB, PDB), molecular interaction databases, and decades of published experimental data have created training sets large enough to support foundation model approaches. Output specifically cites reasoning emerging from the molecules alone, suggesting their models learn biological principles emergently from molecular data rather than being hand-engineered with domain rules.

**The reasoning gap is unsolved.** Most current AI drug discovery tools are specialized predictors: they answer whether a molecule will bind to a protein or what the expression level of a gene is. Output Biosciences appears to be pursuing something more ambitious: models that can reason over biological interactions causally, enabling prediction of downstream effects that purely correlational models miss. This Mechanistic Reasoning framing positions them against tools like Schrodinger, Insilico Medicine, and Recursion -- which primarily offer improved prediction, not mechanistic understanding.

**Integrated AI labs are a defensible structure.** The model of building a fully integrated AI lab with proprietary models plus wet lab plus computational pipeline plus therapeutic programs creates synergistic advantages: models trained on internal experimental data, experiments designed by the models, and a continuous improvement loop that pure software companies cannot replicate.

---

## 3. What Customers Did Before

Output Biosciences describes itself as a fully integrated AI lab building its own therapeutic programs, not a platform that sells to pharma customers. The path traditional drug discovery takes:

**Target identification:** Often serendipitous or derived from academic research, with limited mechanistic understanding of why a target is disease-relevant.

**Hit finding:** High-throughput screening of large compound libraries (often more than 1 million compounds) to find binders. Expensive, slow, and produces many false positives.

**Lead optimization:** Medicinal chemists iteratively modify hit compounds using structure-activity relationships based on experimental feedback. Cycles of three to six months per iteration.

**ADMET prediction:** Late-stage computational prediction of absorption, distribution, metabolism, excretion, and toxicity -- often when expensive synthesis work has already been done.

AI tools from Schrodinger, Exscientia, Insilico, and Recursion have improved each of these steps incrementally. Output's claim is that their Mechanistic Reasoning models provide something qualitatively different: understanding of why a biological interaction occurs, enabling prediction of downstream effects that purely correlational models miss.

---

## 4. Product Mechanics

Public information is extremely limited -- the research page requires a login and the website is sparse. From what is available:

**Mechanistic Reasoning Models:** Output has built foundation models where reasoning over biological interactions at the molecular level emerges from the molecules alone. This suggests models trained on molecular interaction data (protein sequences, structures, small molecule properties, experimental binding and activity data) with an architecture that emphasizes interpretable, causal reasoning over molecular mechanisms. The "from the molecular level up to whole systems" language suggests multi-scale modeling: starting with molecular interactions and building up to cellular and system-level predictions.

**Fully Integrated Lab:** This typically means computational biology and AI model development in-house, wet lab capabilities for experimental validation of computational predictions, and a therapeutic program pipeline driven by the AI models -- with AI and biology informing each other in a closed loop.

**Research access:** The research page is gated behind email registration, suggesting Output is protecting early-stage findings while building a track record. This is common for AI biotech companies that do not yet want to publish before filing IP.

**Active hiring:** Eight open job postings at a company of 8 people (4-plus years old) suggests the company is transitioning from an early research phase to a scale-up phase with active drug programs.

---

## 5. Key Wedge and Differentiation

**Mechanistic Reasoning as a distinct paradigm:** Most AI drug discovery tools are discriminative -- they predict a property such as binding affinity or toxicity from molecular inputs. Output claims to build models that reason mechanistically, understanding the causal chain from molecular interaction to biological effect. If this works at the level claimed, it would enable prediction of off-target effects before synthesis, understanding of why a drug fails in a disease context even if it binds well to the target, and rational design of drugs that achieve specific downstream pathway effects.

**AGBI (Artificial General Biological Intelligence):** The company uses the term Artificial General Biological Intelligence to describe their ambition -- models that understand biology across all scales from molecules to whole systems. This is a bold long-term claim that, if achieved, would be transformatively valuable for drug discovery and biology research broadly.

**Fully integrated structure:** Unlike pure software AI companies that sell platforms or licenses, Output owns the entire stack from model to experiment to program. The models are continuously improved by real experimental results, and the therapeutic programs are designed by the most capable models available -- a self-reinforcing advantage over time.

---

## 6. Customer Profile

Output Biosciences appears to be primarily building proprietary drug programs rather than selling software or services to pharma. In this model:

**Primary near-term revenue source:** Research partnerships or licensing deals with large pharmaceutical companies. A pharma company might co-develop a drug candidate with Output in exchange for milestone payments and royalties, providing Output with non-dilutive capital while the pharma company gets access to novel biology.

**Primary long-term value creation:** IND filings and clinical programs based on Output's internally developed drug candidates, with the company either partnering at Phase 1 to 2 or advancing independently.

**Secondary potential:** Platform licensing to pharma or biotech for access to the Mechanistic Reasoning models and associated workflow, similar to how Schrodinger and Recursion generate platform revenue alongside their internal programs.

The eight open job postings could indicate hiring across computational biology, wet lab biology, and possibly early chemistry or clinical development roles -- suggesting the company is expanding capabilities across the full drug discovery spectrum.

---

## 7. Business Model and Pricing

For a fully integrated AI drug discovery company, the typical business model stages are:

**Stage 1 (likely current):** Equity-funded research with no revenue. Build models, identify targets, validate computationally, begin early experimental validation.

**Stage 2:** Research partnerships with pharma companies. Pharma pays for access to Output's models and co-develops specific programs. Revenue is milestone-based with upfront fees plus milestones and royalties.

**Stage 3:** Out-licensing of drug candidates at preclinical or Phase 1 stage. Early-stage out-licensing deals for AI-discovered drugs historically range from $50M to $500M in total deal value with $5M to $50M upfront.

**Stage 4 (long-term):** Platform licensing revenue similar to Schrodinger's SaaS model for computational chemistry tools.

The company has no public revenue data. No Crunchbase presence suggests limited disclosed funding, whether from equity rounds, grants, or pharma partnerships.

---

## 8. Competitive Landscape

**Direct competitors (AI-integrated biotech):**
- Recursion Pharmaceuticals: Publicly traded, more than $1 billion raised. High-content imaging approach to biological discovery; acquired Exscientia. Very well-capitalized.
- Insilico Medicine: AI-first drug discovery with in-house programs; first AI-designed drug in Phase 2 clinical trials. Pioneer of end-to-end AI drug discovery.
- Relay Therapeutics: Computationally-driven drug discovery focused on protein motion; publicly traded.
- Genesis Therapeutics and Valo Health: AI drug discovery with structural biology and generative chemistry focus.

**Platform competitors (selling tools to pharma):**
- Schrodinger: Physics-based computational chemistry platform with established enterprise relationships.
- BioNemo (NVIDIA): Foundation models for molecular biology made available to pharma as infrastructure.
- Isomorphic Labs (Google DeepMind spinout): Access to AlphaFold infrastructure and Google-scale compute.

**The existential competitive threat:** Isomorphic Labs has access to AlphaFold, Google-scale compute, and DeepMind talent. If they pursue the same mechanistic reasoning approach with superior resources, Output needs a significant head start in unique biological insights or experimental data to maintain differentiation.

---

## 9. Expansion Path

**Near-term:** Validate Mechanistic Reasoning models against published experimental data; file patents on novel biological insights generated by the models; establish first research partnership or grant funding.

**Medium-term:** Advance one to two internally developed drug candidates to IND stage; raise a Series A or B to fund IND-enabling studies; establish the track record that justifies pharma partnership conversations.

**Long-term (10-plus years):** Multiple drug programs in clinical development; platform licensing revenue from pharma; potential public offering or acquisition by large pharma if programs validate.

**Adjacent expansion:** The "from molecular level up to whole systems" framing suggests ambitions beyond small molecule drugs -- biologics such as antibodies and peptides, cell therapy target identification, and synthetic biology applications are all within scope of a true AGBI system.

---

## 10. What Is Missing from Public Data

- Founder identities: The company.yaml lists no founders, and the website provides no team information. This is highly unusual and makes evaluation very difficult.
- Scientific publications or preprints: A company claiming novel AI models for biology would typically publish research. No publications are visible, which may mean very early stage or deliberate stealth.
- Funding history: No disclosed rounds, no Crunchbase presence. Either bootstrapped, grant-funded, or in stealth fundraising.
- Drug programs: What specific diseases or targets is Output working on? Without this, it is impossible to assess the quality of the biology or the commercial opportunity.
- Validation data for Mechanistic Reasoning models: The core claim needs experimental or benchmark validation. None is public.
- Wet lab capabilities: "Fully integrated" implies experimental biology capability. Where and how large is the wet lab? What assays can they run?
- Distinction from AlphaFold ecosystem: How does Output's approach differ from or improve upon the AlphaFold-based tools now widely accessible?

---

## 11. Founder Interview Questions

1. Who are the founders and what are their backgrounds -- specifically, what is the mix of AI and ML research expertise and wet lab biology experience on the founding team?

2. What does Mechanistic Reasoning mean concretely -- can you give a specific example where your model predicted a biological outcome (such as a drug's mechanism of action or failure mode) that a purely correlational model would have missed, validated by experiment?

3. How do you define and measure AGBI progress -- what are the intermediate milestones between where you are today and a model that can reason over biology from molecular to whole-system scale?

4. What specific disease area or target class are you pursuing with your first internal program, and why?

5. You have 8 job postings at an 8-person company -- what roles are you hiring and what does the team look like 12 months from now in terms of size and expertise mix?

6. How does Output's approach differ from what Isomorphic Labs is building, and why would a pharma partner choose Output over a collaboration with Isomorphic?

7. What is your funding history and runway? How have you funded the research to date, and what milestones do you need to reach before your next fundraising event?

8. What are the earliest pieces of external validation -- benchmark performance, wet lab results, or partnership interest -- that you can share, and what do they demonstrate about the quality of your models?

9. Recursion, Insilico, and Exscientia all promised to compress drug discovery timelines, yet clinical success rates for AI-designed drugs remain similar to traditional approaches. What specifically does Output do differently that addresses the underlying biology problem rather than just the search efficiency problem?

10. What is the exit or value creation path you envision -- are you building toward an IPO, a pharma acquisition, or a licensing platform, and what milestone events would trigger each path?
