# 10x Science — VC Analyst Investment Memo

**YC Batch:** W26  
**Headquarters:** San Francisco, CA  
**Category:** AI-Native Drug Development / Protein Characterization / Biotech SaaS  
**Team:** 4 founders  
**Founded:** 2025  
**Website:** https://10xscience.com  
**Funding:** $4.8M seed round led by Initialized Capital, Y Combinator, Civilization Ventures, Founder Factor, and strategic angels (confirmed from website)  
**Data Confidence:** Medium-High — homepage and TechCrunch coverage available; product workflow not fully detailed publicly

---

## The Industry Reality and Underlying Pain

The drug discovery bottleneck has shifted. For the past decade, the hardest part of developing a new drug was identifying which molecule to pursue in the first place. AI has made significant inroads into that problem: generative design tools can now propose tens of thousands of candidate molecules for a given target, and structure prediction tools (AlphaFold et al.) can model protein-drug interactions computationally at a fidelity that would have been impossible five years ago. The result is that AI-powered drug discovery platforms are flooding development pipelines with candidates faster than anyone anticipated.

This has created a new and largely unacknowledged bottleneck: characterization. Before any protein therapeutic (monoclonal antibody, fusion protein, bispecific, engineered enzyme) can advance from early-stage screening to clinical development, scientists must deeply characterize it. Characterization means understanding a molecule not just at the level of "does it bind its target" but at the level of "is it stable, is it pure, does it have problematic glycan patterns, does it aggregate under physiological conditions, is the sequence correct, what are its physicochemical properties, will it survive formulation and storage." This work is required by regulatory agencies. It is how scientists and developers decide which candidates are worth advancing to the expensive and time-consuming IND-enabling studies that precede clinical trials.

The problem is that characterization, as currently practiced, is slow, manual, and does not scale. It involves running samples through mass spectrometers, analyzing the resulting complex spectral data, cross-referencing against reference databases, writing up interpretations, and making go/no-go decisions based on expert judgment. For a single candidate, this process can take weeks to months. For the 500 candidates that a modern AI-powered discovery platform generates simultaneously, it is a complete bottleneck. The pipeline cannot advance at the speed that AI-generated candidate generation now makes possible.

This is the problem 10x Science is solving. Their thesis is stated directly on the TechCrunch headline they link from their homepage: "AI is spitting out more potential drugs than ever. This startup wants to figure out which ones matter."

---

## Why This Problem Is Real and Why Now

The timing is a function of two simultaneous developments. First, AI-powered drug discovery has matured from a theoretical concept to an operational reality. Multiple companies (Recursion, Insilico, Exscientia, AbSci) are now running genuine AI-first drug discovery programs that generate candidates faster than traditional medicinal chemistry. The candidate generation throughput has genuinely increased — and the characterization bottleneck has genuinely become rate-limiting.

Second, the instrumentation and data science tools needed to automate characterization have also matured. Mass spectrometry for proteomics has become faster and more standardized. Data processing pipelines for complex spectra have become more automated. Machine learning models trained on protein characterization data can now extract insights from MS data that previously required expert manual interpretation.

The company's founders are not approaching this problem theoretically. They built the science of next-generation protein characterization in Carolyn Bertozzi's Nobel Prize-winning lab at Stanford. They published 47+ papers on the topic. They have 18+ years of combined domain expertise. When they say they can automate this workflow, they are not speculating about a domain they read about — they are automating the work they spent their careers doing.

---

## Founding Team: Why This Team

The founding team configuration is exceptionally unusual and directly matched to the problem:

**David Roberts (CEO):** Chemistry postdoc and Damon Runyon Cancer Research Fellow in Prof. Carolyn Bertozzi's lab at Stanford. Bertozzi won the 2022 Nobel Prize in Chemistry for bioorthogonal chemistry — the chemical tools that allow scientists to label and study biological molecules in living systems without disturbing them. Roberts has 1,600+ citations and an h-index of 23 — these are strong academic metrics for a young scientist, indicating genuinely impactful research output. His PhD was in materials chemistry and analytical chemistry at UW-Madison. He is the domain scientist who built the exact characterization methods 10x Science is now automating.

**Andrew Reiter (COO):** BS from UNC-Chapel Hill, then the Broad Institute of MIT and Harvard (Steven Carr's Proteomics Platform lab — one of the leading mass spectrometry labs in the world), then PhD at Stanford co-advised by Bertozzi and Dr. Or Gozani. He brings Broad Institute-level mass spectrometry expertise directly into the company. He understands not just the biology but the analytical platform that generates characterization data.

**Vishnu Tejus (CTO):** 2x YC Founder. Built AI for go-to-market teams as the 2nd hire and founding engineer at Nooks. Then embedded himself in research labs at UW, UCSF, and Stanford — "forward deploying" himself as an AI engineer into scientific environments, publishing 2 papers and winning 4 national awards in under a year. This is the rare AI/ML engineer who has done enough wet lab work to understand the data he is building models on.

Together: two experimental scientists who literally invented the characterization methods being automated, plus an AI engineer who cross-trained in the science. This team configuration — domain experts building their own tool — is exactly what separates companies that have genuine scientific insight from companies that are applying AI to a domain they do not deeply understand.

**Stated commercial traction:** "We have strong commercial traction with enterprise pharma customers" — notable claim for a company founded in 2025. This implies paid contracts or paid pilots with pharmaceutical companies, not just LOIs.

---

## What Scientists Did Before 10x Science

Protein characterization currently looks like this in most biopharma organizations:

A scientist runs a sample through a mass spectrometer. The instrument generates a complex spectrum — thousands of peaks representing peptide fragments, glycan patterns, post-translational modifications. The scientist uses software tools (Byonic, Protein Metrics, Thermo software) to process the raw data, maps the peaks to expected sequences, identifies modifications, and writes up an interpretation document. This takes days to weeks per sample, depending on the complexity of the analysis.

For a large pharma company running 200 candidates in parallel at any given time, this characterization work requires a team of highly trained analytical scientists, each of whom may have a PhD in chemistry or biochemistry. These scientists are expensive, limited in throughput, and doing work that is fundamentally pattern recognition applied to spectra — work that trained AI models should be able to do faster and more consistently.

The prior tools (Byonic, Protein Metrics, PEAKS) are not AI tools in the modern sense. They are spectral analysis software that applies rule-based algorithms to match observed peaks to theoretical masses. They require expert manual interpretation. They cannot learn from previous analyses or apply insights from one project to another. They are tools that assist expert scientists rather than tools that replace or dramatically accelerate the analysis.

---

## Product Mechanics

Based on the homepage description and TechCrunch coverage, 10x Science's platform:

1. Takes input from protein therapeutic characterization experiments — primarily mass spectrometry data (peptide maps, glycan analysis, intact mass analysis, sequence verification)
2. Processes the raw instrument output through AI models trained on large datasets of protein characterization data
3. Generates interpretations that would previously require expert analytical scientists to produce manually — sequence confirmation, post-translational modification mapping, glycan profiling, purity assessment
4. Does this at 10x the speed of current tools, finding what current tools miss

The homepage states the product provides "Peptide mapping, upgraded for protein therapeutics. 10x faster processing. Find what current tools miss. No file conversions, no friction."

The "no file conversions, no friction" detail is revealing — it suggests the product is designed to accept instrument output directly in native formats without requiring data manipulation by the user. This is a genuine usability pain point in existing characterization workflows: different instruments produce different file formats, and getting data into analysis software often requires format conversion steps that add time and error risk.

The "deep memory" framing in the company description (platform has "deep memory to redefine how scientists understand and engineer biology") suggests the model retains context across experiments — learning from previous characterization results to improve future analyses, identifying patterns that span across programs and molecule types.

---

## Key Wedge: Founders Who Built the Science

The most defensible position in science-AI companies is "the scientists who invented the method are now automating it." That is exactly 10x Science's position. Roberts and Reiter did not discover protein characterization from a literature search — they are among the people who developed the next-generation methods for it in one of the world's leading labs.

This matters for two reasons. First, they understand the data at a depth that an AI company without this background cannot match. They know which peaks matter, which are artifacts, which patterns indicate a genuine problem vs. a measurement quirk. Their models are not trained on what is publicly documented — they are trained on intuitions and pattern recognition that come from years of hands-on analytical work.

Second, their Stanford/Bertozzi lab pedigree gives them instant credibility with enterprise pharma R&D organizations. A junior company without scientific credibility cannot walk into Pfizer's analytical department and ask for a paid pilot. A company founded by Bertozzi lab scientists with 47+ publications between them can.

---

## Business Model and Pricing

**Customer:** Enterprise pharmaceutical companies and biotech companies with active biologic drug development programs. Specifically the analytical development and characterization teams within those organizations.

**Buyer:** The head of analytical development, VP of biologics development, or CMC (chemistry, manufacturing, and controls) leadership at a pharma company.

**Revenue model (inferred):** Annual enterprise SaaS contract for platform access. Given the enterprise pharma market, contracts likely start at $200K-$1M+/year per account. The company likely offers tiered access based on number of active programs, number of users, and data volume.

**Seed funding of $4.8M** confirms this is a well-funded early-stage company with institutional backing. Initialized Capital leading the round signals credibility — Initialized has backed multiple deep tech companies and is not naive about biotech timelines.

**Value proposition for pricing:** A single analytical scientist with a PhD salary costs $150,000-$250,000/year. If 10x Science replaces or dramatically augments a team of analytical scientists, even $500K/year in platform fees is dramatically ROI-positive for a large pharma company running 50+ programs.

---

## Competitive Landscape

| Competitor | What They Do | Gap vs. 10x |
|---|---|---|
| Protein Metrics (Byos) | Rule-based spectral analysis for characterization | Not AI; requires expert interpretation; slow |
| Byonic | Database matching for protein modifications | Rule-based; no learning across experiments |
| PEAKS Studio | De novo sequencing and spectral analysis | Expert-required; no AI interpretation layer |
| Dotmatics / Elsevier | Scientific data management platforms | Data management; not characterization AI |
| Schrödinger / BioNeMo | Molecular simulation and design AI | Structural biology focus; not characterization |

10x Science is operating in a space where no direct AI-native competitor appears to have clearly established dominance yet. The existing tools are legacy software that predate the modern AI wave.

---

## Expansion Path

The characterization platform, once established for standard protein therapeutics, naturally expands across:

- **Modality expansion:** From standard mAbs → bispecifics → ADCs (antibody-drug conjugates) → mRNA therapeutics → cell and gene therapy characterization. Each modality has distinct characterization requirements, and expanding the model to cover more modalities expands the addressable customer base.
- **Workflow expansion:** Characterization is one step in a broader CMC (chemistry, manufacturing, and controls) analytical workflow. Adjacent steps include formulation development analytics, stability testing data analysis, and comparability studies (critical when a drug transfers between manufacturing sites). Each is another data-intensive, expert-interpretation-heavy workflow that could be automated.
- **Regulatory support:** As the FDA increasingly accepts AI-generated analytical data in drug submissions, 10x Science's platform could become the standard for generating characterization data packages for regulatory filings.

---

## What Is Missing from Public Data

- Specific product workflow: which analytical techniques are automated (peptide mapping specifically confirmed; others unclear), what the output format looks like, how users interact with the platform
- Whether the service model is software-only or includes an analytical services component (i.e., do they analyze customer samples, or do customers run the software themselves on their own data?)
- Regulatory positioning: whether FDA has issued any guidance on AI-generated protein characterization data in drug submissions
- Customer names from the "strong commercial traction with enterprise pharma customers" claim — confirmed traction but anonymous
- Team size and composition beyond the 4 founders

---

## Founder Interview Questions

1. The $4.8M seed round is confirmed. What does "strong commercial traction with enterprise pharma customers" mean in concrete terms — how many paying customers, and what is the typical contract value?

2. Is the product delivered as self-service software that customers run on their own data, or as an analytical service where customers send you data and receive interpretations? And which model has proven more attractive to enterprise pharma buyers?

3. Peptide mapping is specifically mentioned on the homepage. What other characterization workflows does the platform cover today — glycan profiling, intact mass analysis, HCP analysis, forced degradation studies?

4. The FDA increasingly wants to understand AI-generated data used in drug submissions. Have you had any conversations with FDA about how your platform's outputs fit into the analytical data packages submitted in IND or BLA filings?

5. The platform has "deep memory" — can you explain technically what that means? Is this a foundation model trained on protein characterization data, a retrieval-augmented system that references previous experiments, or something else?

6. The Bertozzi lab connection gives you enormous credibility with academic researchers. But pharma buyers are different — more conservative, more regulation-driven, more procurement-process oriented. How are you navigating the pharma sales process at 4 people?

7. Protein characterization is highly method-dependent. Pfizer might use different mass spectrometry platforms and methods than Genentech. How does your platform handle the diversity of instrument types, data formats, and analytical methods across different customer organizations?

8. What happens when your AI gets it wrong — when it misidentifies a modification or misses an impurity that a human expert would have caught? What is the error rate, and how does that affect liability in a drug development context?

9. Who are the 47+ publications' authors across your team — are all of them captured in your three scientists' publication records, and how does that publication record translate into the specific algorithms and models the platform uses?

10. What is the 5-year vision — is 10x Science a characterization platform, a broader CMC analytics platform, or are you building toward becoming a fully AI-enabled analytical CRO (contract research organization)?
