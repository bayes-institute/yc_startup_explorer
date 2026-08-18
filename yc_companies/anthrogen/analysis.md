# Anthrogen — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** San Francisco, CA | **Category:** AI, Deep Learning, Biotech, Protein Design
**Team:** 6 | **Founded:** 2024 | **Website:** anthrogen.com
**Data Confidence:** Medium — website crawled with substantive content about the Odyssey model and research approach; investor list is public

---

## Industry Reality and Underlying Pain

Protein design is one of the most consequential technical challenges in all of science. Proteins are the molecular machines that perform essentially every function in biology — they catalyze chemical reactions, provide structural support, transmit signals, transport molecules, and defend against pathogens. Designing a new protein with a specified function has historically required either random mutagenesis and selection (evolutionary approaches that take months and generate mostly failures), or rational design based on incomplete structural understanding (computationally guided approaches that improved in the 2010s but remained slow and costly).

The consequences of this limitation are measurable. Developing a new therapeutic protein — an antibody, an enzyme replacement, a fusion protein — takes an average of 12-15 years from initial discovery to approval and costs over $1 billion. Industrial enzymes used in chemical manufacturing, food processing, and bioremediation are dramatically less efficient than theoretically possible because finding enzymes with the specific activity and stability required for industrial conditions is an empirical trial-and-error process. Agricultural biotechnology moves slowly because designing proteins that confer drought tolerance or pest resistance in crops requires testing thousands of candidates before finding something that works.

AlphaFold2's release in 2020 was the first dramatic demonstration that AI could solve a fundamental protein biology problem — structure prediction from sequence — at a level that surpassed the methods developed over decades of experimental structural biology. This created justified excitement about whether AI could solve the harder problem of protein design: generating new sequences that fold into structures with desired functions.

## Why This Problem Deserves a Company Now

The technical breakthrough enabling Anthrogen's approach is the maturation of protein language models — foundation models trained on the enormous corpus of known protein sequences and structures. Just as large language models trained on text learned to generate coherent, contextually appropriate text, protein language models trained on sequence and structure data learn the statistical regularities that distinguish functional proteins from non-functional sequences. The key insight, which ESM-2, ESM-3, and now Anthrogen's Odyssey model embody, is that this statistical understanding can be used generatively — to produce novel sequences that satisfy specified functional constraints.

Anthrogen's specific claim is that Odyssey is the world's largest protein language model at 102 billion parameters, with novel architectural frameworks for more robust scaling and generalization. The model supports "multi-objective design goals" — meaning it can simultaneously optimize for multiple properties such as thermostability, solubility, activity, and selectivity, rather than optimizing for one property at the expense of others. This multi-objective capability is critical for real-world applications where proteins must satisfy multiple constraints simultaneously.

The timing is right because three things have converged: the model architecture and training infrastructure to build protein foundation models at this scale, the experimental infrastructure to validate designed proteins at throughput, and the pharmaceutical and industrial markets that will pay significant prices for designed proteins that meet challenging specifications.

## What Customers Did Before

Pharmaceutical companies designing proteins relied on a combination of computational tools (Rosetta for structure-based design, various homology modeling approaches) and wet lab empirical work — generating large libraries of protein variants and screening them for desired activity. The experimental screening workflow is expensive, slow, and success rates are low. For a company designing an improved antibody, the process of generating diversity, expressing candidates, and screening for binding and other properties can take 12-18 months and consume millions of dollars in reagent and personnel costs before a suitable candidate is identified.

Industrial enzyme developers face a similar challenge. Finding an enzyme variant with improved thermostability for a high-temperature manufacturing process, or with altered substrate specificity for a new reaction, requires expensive directed evolution campaigns that are not guaranteed to succeed.

## Product Mechanics

Anthrogen's product is the Odyssey platform — a family of protein language models scaled to 102 billion parameters. The platform takes functional specifications as input and generates protein sequences predicted to satisfy those specifications. The company describes a "damp lab" approach that grounds model predictions in massively parallelized experimentation — rather than purely computational design, Anthrogen validates designed proteins in wet lab experiments and uses those results to improve the models. This experimental grounding is the key quality control mechanism that distinguishes a research-grade protein design service from a speculative computational offering.

The Odyssey API is in early access, suggesting the commercial model is a design services offering where customers submit functional requirements and receive designed protein candidates, potentially with experimental validation data. The "network behind biological intelligence" framing suggests a broader vision of Anthrogen as infrastructure for the biologics discovery ecosystem rather than a single-product company.

## Key Wedge and Differentiation

The 102 billion parameter scale is the headline differentiator, but the more important claimed advantages are the novel architectural frameworks for robust scaling and the multi-objective design capability. Most protein language models optimize for single properties (stability, activity, or binding) because multi-objective optimization is harder. Real protein design problems require hitting multiple specifications simultaneously, which is what makes Anthrogen's multi-objective framing technically meaningful.

The experimental grounding (the "damp lab" approach) is a second differentiator. Purely computational protein design platforms can generate sequences that look plausible to a model but fail in wet lab validation. By building an experimental validation loop into the core research process, Anthrogen is generating training signal that improves model quality iteratively — a compounding advantage if it works as described.

The investor profile — Box Group, Collab Fund, Paul Graham personally, Regen Ventures, and others — suggests a sophisticated set of early believers, though the $4M seed is modest for a company claiming to build the largest protein language model in existence.

## Customer Profile

The primary buyers are pharmaceutical and biotech companies developing therapeutic proteins (antibodies, enzymes, fusion proteins, peptides), industrial biotechnology companies developing enzymes for manufacturing, and research institutions working on protein engineering. The buyer in a pharmaceutical context is the Head of Protein Engineering or VP of Discovery Biology. The evaluation process is likely a pilot engagement where Anthrogen designs proteins against a specification the customer provides and the customer validates the designed candidates in their own lab.

A secondary customer segment is academic research — protein engineers at universities who need designed protein candidates for their research and are willing to pay for a better starting point than random mutagenesis.

## Business Model and Pricing

The commercial model is not explicitly described in public data but is (inferred) a design services model at launch, transitioning to a platform subscription or API pricing model as the customer base scales. The early access API suggests per-design or per-query pricing initially. For pharmaceutical customers, design services contracts could be structured as milestone-based agreements tied to experimental validation outcomes. No pricing data is available from the crawled website.

## Competitive Landscape

The protein design AI space has attracted substantial investment and includes well-funded competitors. Ginkgo Bioworks (public company) has a massive protein engineering platform with both AI and wet lab capabilities. EvolutionaryScale has raised $142M specifically for protein language models and has produced ESM-3, which is a direct predecessor technology to the Odyssey model. Generate:Biomedicines has raised over $370M for AI-driven protein design with a focus on therapeutics. Profluent Bio is designing proteins for gene editing. Baker lab spinouts including David Baker's Institute for Protein Design have commercialized aspects of Rosetta. Recursion Pharmaceuticals uses AI for drug discovery including protein-related targets.

Against these competitors, Anthrogen's primary differentiator would need to be demonstrated model performance on real design challenges — the 102 billion parameter claim is meaningful only if that scale translates to better designed proteins than competitors can produce.

## Expansion Path

From the current research and early-access API stage, the natural expansion is into design-for-hire partnerships with pharmaceutical companies working on specific therapeutic programs. A successful early partnership where Anthrogen designs a protein that performs well in preclinical validation would be a significant proof point that justifies higher-value subsequent partnerships.

The longer-term vision of building "the network behind biological intelligence" suggests Anthrogen sees itself as infrastructure — potentially moving from a services model toward a platform where the Odyssey models are accessed through APIs by pharmaceutical companies, CDMOs, and research tools.

## What Is Missing from Public Data

The most important missing data is benchmarking against competitors. The 102 billion parameter claim is verifiable in principle but the performance implications — does larger scale produce better designs on real protein design challenges? — require head-to-head experimental comparison. Published research from Anthrogen would help establish credibility but the research note on the website describes the model release without peer-reviewed validation data being cited. Customer case studies or design outcomes are not disclosed. Revenue (if any) is not disclosed. The team composition beyond the two founders at the 6-person team size is not specified.

## Founder Interview Questions

1. Odyssey is described as the world's largest protein language model at 102 billion parameters — what is the specific benchmark on which you outperform ESM-3 or other protein language models, and is that benchmark published?
2. Your "damp lab" approach involves experimental validation — what is your current throughput in terms of proteins designed and experimentally validated per week, and what is the hit rate against specified functional criteria?
3. The multi-objective design capability is a key differentiator — can you give a specific example of a design challenge where hitting multiple objectives simultaneously was required, and what did Odyssey produce?
4. The $4M seed is modest for a company building 100B+ parameter models — what is your compute infrastructure and how are you funding model training?
5. Generate:Biomedicines, EvolutionaryScale, and Ginkgo have each raised significantly more capital and have larger teams — in a direct design competition on a pharmaceutical-grade protein design challenge, where is Anthrogen's advantage?
6. The API is in early access — do you have paying customers, and if so, what is the design challenge and what were the results of experimental validation of your designs?
7. How are you thinking about the business model — pure design services, platform subscription, or eventually developing your own therapeutic candidates?
8. The founding team is two people who dropped out of Columbia — what is the current team composition at 6 people and what expertise does the full team cover?
9. Paul Graham personally invested, which is unusual — what was his specific reasoning for investing in a protein design company?
10. The "observation to intervention" and "archive to causality" language on your website is evocative but abstract — can you translate that into a specific technical capability and a specific market application?
