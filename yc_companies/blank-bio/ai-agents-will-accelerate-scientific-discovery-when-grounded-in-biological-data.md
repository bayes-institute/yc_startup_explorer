# AI agents will accelerate scientific discovery when grounded in biological data | Blank Bio

**URL:** https://www.blank.bio/ai-agents-will-accelerate-scientific-discovery-when-grounded-in-biological-data
**Description:** Grounding AI agents in transcriptomic data to reach disruptive hypotheses — a first look at Ladon, Blank Bio's bulk transcriptomics foundation model.

---

### Imagining the same concept in new contexts

One of the most common ways scientists formulate hypotheses is by recognizing the same concept in a new context: a drug's effect reappears in an unrelated disease; a pathway that patterns the embryo shows up again in cancer; a mechanism worked out in yeast explains something in humans. Information science long recognized this could be systematized. A pioneering example was literature-based discovery, first formalized by Don Swanson, who in 1986 built a software tool that scanned two disconnected bodies of literature for shared words in their titles. Fast-forward forty years, and we now have LLMs that read entire papers faster and better than humans, tasked to link concepts across different contexts to generate a hypothesis. But text is one lossy representation of the raw data, and much of scientific data never makes it into published text. The open problem is designing AI that formulates disruptive, not just incremental, scientific directions.

High-impact science is within reach for LLMs - if you ground them in data. Here we give Claude Science transcriptomic embeddings, generated from Ladon, spanning 20 years of public data, and use them to reach a plausible, unexplored disease mechanism that a domain expert independently flagged as worth pursuing.

An alternative example of biologists systematically searching for cross-context concepts is apparent in genomics. Sequencing lets us read the state of a cell in tens of thousands of dimensions, providing a molecular fingerprint for a phenotype. To turn that fingerprint into a hypothesis, biologists query the gene list from an assay against curated gene sets to find keywords for literature search. But like text, a gene list is one possible representation of the raw data, and public ontological and gene set databases do not curate every concept. What comes back is rarely satisfying - always good enough to report cosmetic keywords that already fit the experimental design but often too generic for revealing insights or exciting surprises.

### Querying the transcriptome universe

Is there a better representation of this high-dimensional data that captures biological concepts and makes the uncrowded, high-impact regions of hypothesis space easier to explore? This is one of our goals for building Ladon, a foundation model for bulk RNA-seq, built on millions of public samples spanning cell lines, mouse models, and human tissue across 20 years of experiments. Ladon learns an embedding that places each sample in a shared latent space where similar biology sit close together. The result is a map of biological states a user can query directly.

The existing transcriptome analysis pipeline reaches another study only after a chain of lossy hops: a thresholded gene list, then curated gene sets, then a keyword search of the literature. With an embedding query, your data lands in the latent space directly beside someone else's dataset, and the paper behind it. What makes this worth doing is what is already sitting in that map. A large share of public transcriptomics data is individual experiments where someone varied one element to isolate a biological program: a drug, a knockout, a single perturbation. Each is a concept captured directly in data, whether or not anyone curated it into a gene set or wrote it up as a finding. The map turns every one of them into something you can query.

We care about a specific concept two experiments share - a circular base - not the overall shape in which they differ. Expression and text are lossy views of those experiments. Through their expression, both cast the same circular shadow, allowing a match; through their text, the differing overall shape dominates the authors' language, and the match is lost.

### A case study

To see what this can buy you, let's take a poorly understood disease. Myalgic encephalomyelitis - better known as chronic fatigue syndrome (ME/CFS) - affects millions, many housebound or bedbound for years, some unable to tolerate light or sound. It overlaps heavily with long COVID: both are post-viral, and a substantial fraction of long COVID patients meet ME/CFS criteria. ME/CFS is defined entirely by symptoms - no molecular diagnosis, no treatment, no curated signature.

On Claude Science, we re-analyzed a previously published RNA-seq dataset from skeletal muscles of ME/CFS and control patients. Claude called Ladon MCP, our embedding-based concept-search tool for agents, and instantly returned the dataset's neighbors in latent space. At the top, we saw a long COVID study whose authors reported just two differentially expressed genes. Even if it were curated, this dataset would have been impossible to match with a differential expression gene list.

But similarities in immune, vascular, and metabolic abnormalities are already well documented between ME/CFS and long COVID, unsurprisingly. To make this more interesting, we asked Claude to read the papers corresponding to the top 300 neighbors and triage them. Crucially, we did not prompt it to choose what makes the most sense but rather to eliminate them to focus on novel directions. We further asked it to prioritize perturbational over observational studies, and cells over tissues to bias for simpler cell-level concepts rather than complex, systems-level ones.

The goal here is to generate a list of candidates that provide one or two outliers that seed the next iteration of the research. Here's the shortlist of ~10 that it recommended:

GSE	SIM	PERTURBATION	BIOLOGY TESTED	THEME	SPECIES	CELL
GSE152329	0.901	CCl4 (hepatotoxin)	liver fibrosis / injury	FIBROSIS	mouse	mouse liver (in vivo)
GSE148725	0.895	benralizumab (anti-IL5Rα)	eosinophil / IL-5 immunity	IMMUNE	human	whole blood (asthma pts)
GSE270568	0.895	docetaxel / cisplatin	polyploid stress survival	STRESS	human	MDA-MB-231, PC3 lines
GSE230362	0.886	CDK7 inhibitor	CDK7 transcriptional addiction	PROLIFERATION	human	MCF7/T47D ER+ lines
GSE151159	0.886	dasatinib (SRC/ABL)	glycolysis + immune activation	IMMUNE	human	primary CLL lymphocytes
GSE195571	0.882	FOXA1 knockdown	hypoxia / HIF1A program	METABOLIC	human	prostate cancer line
GSE137851	0.882	HOXB-AS3 lncRNA KD	ribosomal RNA transcription	RNA-PROCESSING	human	AML myeloblasts
GSE266333	0.878	miR-134/433/487b	cardiomyocyte miRNA regulation	PROLIFERATION	human	iPSC-cardiomyocytes
GSE211200	0.876	dyskerin (DKC1) KD	mRNA pseudouridylation / translation	RNA-PROCESSING	human	U2OS osteosarcoma

As intended, these perturbants have no apparent tie to ME/CFS and come from unrelated contexts. What concepts could plausibly connect them to ME/CFS? One narrative we found attractive, from two of the highlighted studies: cellular senescence. Dasatinib is a leukemia drug, but it also clears senescent cells. Dyskerin is a core component of the telomerase complex, so it is critical for telomeres and thus senescence. Has anyone investigated cellular senescence as a potential mechanism for ME/CFS? No one yet has, but the hypothesis has very recently been proposed. The appeal is that known viral triggers can induce senescence, its persistence could explain the other abnormalities, and it points to potential interventions. So, explicitly through a data bridge, we reached a direction a domain expert had independently judged worth pursuing.

### Where we are headed

Absolute expression is dominated by context – cell line, tissue, species, batch – so a naive nearest-neighbor search returns more of the same context (like another muscle study), not the concept (a shared program like senescence). To query the concept, we match the geometry so that two studies in different contexts sharing the same biological program can be found. A key feature of our approach is that we do not require a contrast label: the match comes from geometry alone. Its limitation is the same: retrieval fails when the concept of interest is weak in that geometry, and a nuisance dominates instead. We are working on querying by variation along a specified contrast to better isolate the informative concepts from nuisance.

Naive embedding space search returns context neighbors - same tissue, species, cell type. Concept search matches a dataset's geometry instead, finding experiments that share a biological program even when their context is far apart.

Another challenge we are working on is evaluation. Hypothesis quality has no ground truth that can be validated prospectively on a practical timescale. Retrospective benchmarks are just as hard - the task is high-sensitivity detection of rare positives against an effectively infinite negative space. Any "known" is both tiny and biased toward already-written. We cannot purely tune this offline - real-world scientist feedback is what will build and evaluate its usefulness.

### Work with us!

A good hypothesis triangulates novelty, cogency, and reality, while an LLM has direct access to none of them. It can only thread them together through coherence, which is why asking it alone for a genuine surprise feels uneasy. One fix may be to ground the reasoning in a constrained space of concepts - letting it loose to read and triage at a scale no person can, but keeping it conditional on the data. We believe this could unlock immediate value from current AI for science to help accelerate disruptive research for everyone. If you're working with RNA-seq and want a searchable map over your own proprietary data alongside the public universe, we'd love to collaborate!

---
## Images

![Two side-by-side embedding plots, each cloud a dataset. Left, labelled context: a dashed circle around the black query picks up orange context neighbours in the same local cluster. Right, labelled concept: the query's elongated geometry is matched to a blue cluster of concept neighbours far across the map.](images/01_fig-context-concept.png)
![A lamp casts a cone and a cylinder as two different silhouettes onto a Text wall (a triangle and a rectangle) but as the same circular shadow onto an Expression floor. Two studies share the circular base but differ in overall shape.](images/02_fig-shared-biology.svg)
![A novelty-versus-grounded-in-data quadrant. Grounding LLMs in data moves them from the trivial and hallucination quadrants toward the high-impact science quadrant.](images/03_fig-hypothesis-space.svg)
