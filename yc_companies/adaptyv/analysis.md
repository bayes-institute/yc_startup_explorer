# Adaptyv — VC Analyst Investment Memo

**YC Batch:** S21 | **Location:** Lausanne, Switzerland | **Category:** Synthetic Biology / AI Drug Discovery / Lab Automation
**Team:** 25 | **Founded:** 2021 | **Website:** https://www.adaptyvbio.com/
**Data Confidence:** Medium — YC profile, Forbes article, and detailed website provide good product and market signal; no public revenue figures or funding details beyond the S21 batch

---

## Industry Reality and Underlying Pain

Protein engineering sits at the intersection of two of the most significant scientific revolutions of the last decade: the maturation of AI-driven protein design tools (epitomized by AlphaFold2 and subsequent generative models like ProteinMPNN, RFdiffusion, and ESM) and the industrialization of synthetic biology. These tools have made it possible for computational biologists and protein designers to generate thousands of candidate protein sequences in silico in days — sequences that might function as therapeutic antibodies, industrial enzymes, biosensors, or novel biomaterials. The generative capability has grown exponentially; the experimental validation capability has not.

This is the core structural bottleneck that Adaptyv addresses. Every AI-generated protein design must be physically synthesized, expressed in a biological system, and tested for the target properties — binding affinity, stability, solubility, activity — before it can advance toward an application. This wet-lab validation step is the rate-limiting step in the protein design cycle. Traditional contract research organizations (CROs) can perform these assays, but they are slow (six to twelve weeks per round), expensive (tens of thousands of dollars per campaign), and manual — each experiment must be designed, quoted, executed, and reported through an opaque process that creates massive coordination overhead between the computational team requesting validation and the wet-lab team executing it. The data returned is often poorly formatted, inconsistently labeled, and not directly ingestible by the AI models that generated the designs in the first place.

The consequence is that most protein design efforts operate through only one or two experimental cycles per year — nowhere near the rapid iteration that genuine machine learning on protein structure-activity relationships would require. A group at a biotech or university with a promising protein engineering project effectively has its iteration speed capped by CRO throughput and format inconsistency. The best protein designs are never discovered because the feedback loop between design and experiment is too slow to climb the optimization landscape.

## Why This Problem Deserves a Company Now

The timing for Adaptyv is driven by the AI-first protein design revolution, which has created demand for experimental validation that outpaces anything the traditional CRO industry was built to serve. Before AlphaFold and its successors, a computational team might generate tens of candidate sequences per cycle. Today, generative models can produce tens of thousands of sequences in an afternoon, each of which is a plausible candidate for experimental testing. The CRO industry, designed for a world of slow, manual experiment design and execution, is catastrophically underequipped to handle this volume.

Simultaneously, laboratory automation technology has matured to the point where a fully robotic protein expression, purification, and characterization pipeline can be run at scale with minimal human intervention — reducing both cost and variability. The capital cost of building such a pipeline has declined significantly, while the software orchestration layer needed to manage automated experiments, track samples, and return clean data has become achievable at startup scale. Adaptyv is applying modern laboratory automation not to incremental efficiency gains in existing CRO workflows, but to the entirely new workflow that AI-first protein designers need.

## What Customers Did Before

Before Adaptyv, a protein design team at an academic lab, biotech startup, or established pharmaceutical company had two options for experimental validation: run experiments in-house or outsource to a traditional CRO. In-house experimentation requires expensive equipment, trained technical staff, and months of protocol development before the first reliable result — an investment that is prohibitive for computationally-focused groups who have chosen to invest in bioinformatics infrastructure rather than wet-lab capacity. Traditional CROs are accessible without capital investment, but the process is painful: request-for-quote submissions, multi-week quote turnaround times, non-standardized data formats, opaque experimental protocols, and six-to-twelve-week execution timelines that make even a single design-test-learn cycle a quarterly event.

The failure mode was not that the science was impossible but that the iteration speed was so slow that it was practically impossible to run the tight design-build-test-learn loops that machine learning on protein data requires. Teams resorted to testing only their top few candidates rather than a broad panel, which meant systematically biased training data for their AI models — and slower convergence on optimal protein designs.

## Product Mechanics

Adaptyv operates as a fully automated protein foundry — a cloud lab that accepts digital protein sequence submissions and returns experimental data within three weeks. The workflow is end-to-end digital: protein designers upload their sequences through a secure web portal, select the type of experimental data they need (binding assays, expression and solubility profiling, thermal stability, enzymatic activity), and receive a structured data package within three weeks. The fully automated lab handles all physical steps — gene synthesis, protein expression, purification, and characterization — without requiring any human intervention in the experimental execution layer.

The data quality layer is a critical differentiator. Rather than returning raw measurements that require the client team to clean, normalize, and label, Adaptyv returns clean, labeled data formatted for direct ingestion into AI models. This is not a trivial commitment — experimental data from protein assays has many sources of noise, batch effects, and format inconsistencies that make it difficult to aggregate across experiments. By standardizing the entire pipeline from synthesis to data package, Adaptyv makes it possible for protein design teams to accumulate round-over-round datasets that become the training foundation for increasingly accurate design models. The comprehensive API allows integration of Adaptyv's data directly into computational workflows, supporting fully automated design-build-test-learn loops.

The platform includes experiment management software for ordering, tracking, and analyzing results — replacing the email-based coordination overhead of traditional CRO relationships. The claim that Adaptyv has run more protein assays than anyone else in the world positions the company as accumulating proprietary data density that underpins their quality benchmarks and creates a data flywheel as more experiments feed back into process improvement.

## Key Wedge and Differentiation

Adaptyv's differentiation is the end-to-end automated pipeline designed specifically for AI-first protein design teams — not a faster CRO, but a fundamentally different service built around the digital-to-physical data loop that generative biology requires. Traditional CROs are built for project-based experimental work with defined endpoints; Adaptyv is built for continuous, iterative validation cycles that produce training data rather than just project answers. The three-week turnaround is roughly 50-75% faster than most CROs for comparable assays, and the clean labeled data output is a capability most CROs do not offer at all.

The Lausanne, Switzerland location is strategically important: EPFL (where co-founder Daniel Nakhaee-Zadeh Gutierrez has academic connections) is one of Europe's leading computational biology institutions, and the Swiss biotech ecosystem provides access to both talent and a dense community of potential customers in pharma (Roche, Novartis) and academic protein design labs. The founding team's academic background spanning Harvard, Leeds, KAIST, and EPFL across immunoengineering, synthetic biology, and computational biology is directly relevant to building credibility with the researcher audience that evaluates protein data services on scientific rigor.

## Customer Profile

The primary customer is a computational protein design team — typically at a biotech startup, academic research group, or a dedicated protein engineering team within a larger pharmaceutical company. The buyer is the principal investigator, research director, or head of protein engineering who controls the experimental validation budget. The user is a computational biologist or protein engineer who manages the design-build-test cycle and is evaluated on the speed and quality of their design iterations. Evaluation is driven by turnaround time, assay quality, data format compatibility with existing computational infrastructure, and price per experiment.

The Forbes article coverage and the specific emphasis on "the world's best protein design teams" in the website copy suggest Adaptyv has attracted customers at the frontier of AI-driven protein engineering — groups that are running generative models and need high-throughput validation, not groups doing traditional single-protein characterization work.

## Business Model and Pricing

Adaptyv almost certainly charges per experiment or per protein sequence tested, with pricing varying by assay type and panel size (inferred). A binding affinity assay for a panel of 100 protein variants is more expensive than an expression screen for the same panel, which is in turn priced differently from thermal stability profiling. Revenue likely follows an order-based model where customers submit panels of designs for specific assays on a per-campaign basis, with potential for subscription or retainer pricing for high-volume customers who are running continuous design cycles (inference). The Forbes article coverage in 2023 suggests the company had reached enough customer traction to generate press-worthy credibility by that point.

## Competitive Landscape

The primary competitors are traditional CROs with protein characterization capabilities — Twist Bioscience (which offers DNA synthesis at scale and is expanding into protein testing), Proteros Biostructures, and specialized antibody CROs. In the cloud lab space, Emerald Cloud Lab and Strateos offer remote-access automation but are broader in scope and not specifically optimized for AI-first protein design teams. New entrants in the AI biology services space — Inductive Bio, Tierra Biosciences — are also building automated synthesis and testing platforms. The differentiation question is which combination of speed, data quality, assay menu, and API integration is most valued by the computational biology customer, a question that Adaptyv has clearly thought carefully about given the specificity of their product positioning.

## Expansion Path

The natural expansion from protein characterization into earlier and later steps of the drug development pipeline is significant. Upstream, Adaptyv could offer computational design services — suggesting sequences to test based on their accumulated experimental data — effectively becoming a design-plus-validation partner. Downstream, expansion into cell-based assays, in vitro efficacy testing, and eventually ADMET profiling would move the platform further toward the clinic. The proprietary dataset accumulated across thousands of protein campaigns is a potential strategic asset — either as a training foundation for Adaptyv's own protein design models or as a licensable resource for pharma partners. Geographic expansion to serve the US biotech cluster (San Francisco, Boston) more directly may require building a US facility given the logistics constraints of international sample shipping.

## What Is Missing from Public Data

No revenue or ARR figures are public. Funding beyond YC S21 is not disclosed (a Series A or bridge has likely been raised given 25 employees and 2+ years of operation, but details are not public). The assay menu breadth and per-assay pricing are not detailed. Customer count and notable customer names are not disclosed. The throughput capacity of the automated lab — how many protein sequences can be processed simultaneously — is not stated.

## Founder Interview Questions

1. You claim to have run more protein assays than anyone else in the world — what does that claim look like quantitatively, and how does it translate to proprietary data that competitors cannot replicate?
2. Three-week turnaround is your headline metric — what is the actual distribution of turnaround times across assay types, and where does the process still have manual bottlenecks?
3. With 25 people in Lausanne and a capital-intensive automated lab infrastructure, what does the funding history look like since S21, and how are you thinking about the next raise?
4. The clean, labeled data output is described as directly ingestible by AI models — what specifically does that mean in practice, and do you maintain a standardized data schema across all customers or does it vary?
5. AlphaFold and generative protein design have expanded the potential customer base enormously — who is actually buying today: academic groups, biotech startups, or pharma? What is the mix?
6. You reference "the world's best protein design teams" — can you name any customers, and what does a typical annual spend look like from a high-volume protein design team?
7. The three-week turnaround assumes all samples arrive in good condition and all experiments succeed on first attempt — what is the failure rate, and how do you handle re-runs operationally and commercially?
8. Emerald Cloud Lab offers a broader remote-access automation platform — in what head-to-head situations have you competed with them, and what drove the customer to choose Adaptyv?
9. The API is a critical differentiator for teams running automated design-build-test loops — how many customers are using the API versus the web portal, and what does a fully integrated workflow look like?
10. The proprietary dataset you are accumulating — is that data aggregated across customers with consent, or is each customer's data siloed, and do you have any plans to build Adaptyv's own protein design models on top of it?
