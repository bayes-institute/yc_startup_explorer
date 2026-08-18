# Investment Memo: Thesis (Thesis Labs)

**YC Batch:** F25 | **Stage:** Pre-seed / Seed | **Location:** San Francisco, CA | **Team:** 3
**Website:** thesislabs.ai
**YC Partner:** Tom Blomfield
**Mission:** Automate AI R&D itself; build Darwin, a recursive self-improvement machine for scientific discovery

---

## 1. Industry Reality and Underlying Pain

The current practice of machine learning research is fundamentally manual, combinatorially expensive, and limited by human experimental throughput. Consider the actual workflow:

A researcher has a hypothesis about a new architecture modification, training trick, or data preprocessing approach. They write the experiment code, run it on compute, wait hours to days for results, interpret the output, form a new hypothesis, and repeat. The combinatorial space of possible experiments is astronomically large -- billions of possible configurations of architecture, training procedure, data curriculum, regularization strategy, and hyperparameters -- but researchers explore only a tiny fraction because each experiment is expensive and slow, and the next experiment is chosen by a human who can hold only so many hypotheses in mind simultaneously.

The consequence: most of the space goes unexplored. Breakthroughs happen when a researcher, by insight or serendipity, selects the right experiment from among billions of uninvestigated possibilities. AlphaFold required extraordinary human effort concentrated on a specific problem with a well-defined objective. The Transformer architecture came from a team of researchers with deep domain intuition making the right architectural bet at the right time. Neither outcome is systematic; both are fragile.

The deeper problem: AI research is eating itself. As models get larger and more complex, the human cognitive capacity to reason about their behavior and design improvements becomes proportionally more limited. The research practice that produced GPT-2 cannot, at the same cost, produce successors that are 100x better. The scaling curve for human AI research effort is flat; the complexity curve is exponential.

## 2. Why This Problem Deserves a Company Now

Three developments converge in 2025 to make this moment uniquely well-timed:

**Sufficient compute availability.** Running thousands or tens of thousands of ML experiments in parallel requires cloud compute at scale. That compute is now accessible and economically tractable for a well-funded research lab in a way it was not five years ago.

**Foundation models as hyperparameter.** The emergence of powerful foundation models means that AI-assisted experiment design -- using an LLM to reason about which experiments to run next -- is now possible. The researchers at Thesis can use AI to make AI R&D more efficient: a genuine recursive loop.

**AutoML has proven the concept; it has not proven the vision.** AutoML (Google AutoML, H2O.ai, DataRobot) demonstrated that automated search over model configurations creates value. But AutoML has been limited to narrow search spaces (hyperparameter optimization, architecture search) and shallow objectives (accuracy on a fixed dataset). Thesis's Darwin ambition -- searching vast combinatorial spaces of experiments with recursive self-improvement applied to the search policy itself -- is a qualitatively different and more powerful vision.

**Scientific domains are ready.** Biology (post-AlphaFold) and materials science have been identified as high-value targets for AI-driven discovery. Thesis is entering at the moment when the community has accepted AI as a genuine discovery tool but before the infrastructure for systematic AI-driven research has been built.

## 3. What Researchers Did Before

Prior to systems like Darwin, AI and scientific researchers:

- **Manual experimental iteration:** Designed experiments by intuition, ran them serially or in small parallel batches, interpreted results by hand, and updated hypotheses based on domain expertise
- **Bayesian hyperparameter optimization tools (Optuna, Weights & Biases Sweeps, Ray Tune):** Automated search over narrow hyperparameter spaces but not over architectural choices, data pipelines, or training procedures simultaneously
- **Neural Architecture Search (NAS):** Google AutoML and related work automated architecture search but required fixed training budgets and pre-defined search spaces; not applicable across the full experimental design space
- **Research replication studies:** Labs spent significant effort reproducing other teams' results to understand which claims were robust -- a fundamentally inefficient use of research capacity
- **Benchmark-chasing:** The culture of chasing specific benchmark improvements created incentives for local optimization rather than systematic exploration of the underlying space
- **Serendipitous discovery:** Major breakthroughs -- attention mechanisms, batch normalization, residual connections -- were discovered through a combination of insight and luck, not systematic search

The academic and industry research community has tolerated this because no alternative existed. Thesis's bet is that the alternative is now buildable.

## 4. Product Mechanics

Thesis is building Darwin, described as a "hill-climbing machine capable of searching vast combinatorial spaces of experiments." The core mechanics:

**Recursive experiment optimization:** Darwin uses the outcome of each experiment to optimize the selection and design of the next experiment. This is a form of Bayesian optimization or reinforcement learning applied to the meta-level problem of "which experiment should we run next."

**Self-improvement loop:** The search policy itself improves as Darwin runs more experiments. The system learns not just about the target problem (e.g., protein folding) but about how to search effectively -- a recursive property that creates compounding returns on experimental throughput.

**Domain targeting:** Thesis is initially directing Darwin at biology and materials science -- areas where the experimental search space is vast, the compute cost of each experiment is high but manageable, and the value of a breakthrough is enormous (drug discovery, novel materials for energy storage, semiconductors, etc.).

**Research infrastructure:** The company is building the experimental scaffold -- the pipeline from hypothesis to experiment design to execution to result interpretation to updated hypothesis -- in a way that is automated end-to-end.

The specific technical architecture is not publicly disclosed, but the academic foundation (AutoML, Bayesian optimization, reinforcement learning for experiment design, meta-learning) is well-established. The claim is in the ambition and execution: doing this at scale, across diverse experimental spaces, with recursive self-improvement.

## 5. Key Wedge and Differentiation

**Research lab as product.** Thesis is not building a software tool for researchers to use -- it is building an autonomous research lab. The wedge is the system itself, pointed at specific scientific domains. The output is discoveries, not software seats. This is a fundamentally different business model than typical enterprise SaaS.

**Recursive self-improvement as compounding moat.** If Darwin's search policy improves with each experiment, the system gets better the longer it runs. A competitor starting fresh starts behind -- because Thesis's system will have already explored and learned from millions of experiments. This is a data and learned-policy moat that deepens over time.

**Founder domain depth.** Sergio Charles brings AI R&D credentials from Google X, Nvidia, and Stanford AI Lab (Andrew Ng and Chelsea Finn -- two of the most respected names in ML research). This is the exact pedigree needed to build credibly in this space: close enough to frontier research to know what Darwin needs to be, with enough industry exposure to know what makes a research system operationally viable.

**Target domain selection.** Biology and materials science are high-value targets that are simultaneously under-explored by AI-driven automation and increasingly receptive to it. The commercial potential (drug discovery, novel battery materials, semiconductor design) is enormous and well-understood.

**Tom Blomfield (YC F25 partner) backing.** Blomfield built Monzo from scratch in a regulated, infrastructure-heavy category -- his pattern recognition on teams building hard things in adjacent spaces is relevant.

## 6. Customer Profile

Thesis's customer and partner profile is genuinely different from typical SaaS companies:

**Research phase (current):** The primary "customer" is the company itself -- Thesis funds Darwin's operation and directs it toward the domains it believes are highest value.

**Potential commercialization paths:**

- **Pharmaceutical companies:** Drug discovery is one of the most expensive and time-consuming research domains. A system that can explore protein-small molecule interactions or novel drug targets systematically would command premium pricing. Typical drug discovery partnerships run $10M-$100M+ over multi-year agreements.
- **Materials science companies / national labs:** Battery materials, semiconductor materials, and industrial materials R&D are expensive and slow. Companies like CATL, Samsung SDI, and TSMC, as well as national labs (NREL, Argonne), would pay for systematic discovery capability.
- **Government / defense:** DARPA and similar agencies fund frontier AI research and have a history of contracting with small, capability-dense research organizations.
- **Academic partnerships:** Top research universities may partner to apply Darwin to their own grand challenge problems.
- **Other AI companies:** Darwin's recursive self-improvement mechanism could, in theory, be applied to AI research itself -- helping other AI labs accelerate their own model development.

## 7. Business Model and Pricing

Not publicly disclosed. The possible business models include:

**Discovery royalties / milestone payments:** Partner with pharmaceutical or materials companies; Thesis receives milestone payments when Darwin discovers candidates that reach specific development stages.

**Research-as-a-Service:** License Darwin's time on specific problems -- a pharmaceutical company pays for a defined period of Darwin-directed search on their target molecule class.

**Joint venture / co-development:** Equity or IP co-ownership arrangements with large scientific companies who want exclusive access to specific discovery domains.

**Venture spinout model:** Thesis uses Darwin to discover compounds or materials with commercial potential, then spins them out as separate companies or licenses the IP to incumbents.

The right business model for this category is closer to a biotech or deep tech commercialization play than a SaaS subscription model. Revenue events may be lumpy and milestone-driven rather than recurring monthly.

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. Thesis |
|---|---|---|
| Google DeepMind | AlphaFold, GNoME, AlphaChip | Not commercialized; proprietary to Google ecosystem |
| Recursion Pharmaceuticals | AI-driven drug discovery | Bio-specific; not a general AI R&D automation system |
| Insilico Medicine | AI drug discovery | Domain-specific; not recursive self-improvement at meta level |
| Absci | Generative AI for protein design | Narrow scope (proteins); not general ML R&D automation |
| Sakana AI | Evolutionary/AI Scientist model | Academic framing; not systematic hill-climbing at scale |
| AutoML (H2O, DataRobot) | Automated ML for enterprise | Narrow search spaces; not research-grade recursive improvement |

Thesis's claim is uniqueness at the systems level: not just AutoML for specific tasks, but a recursive self-improving research machine capable of searching vast experimental spaces across diverse scientific domains. No directly comparable commercial entity exists at this scope.

## 9. Expansion Path

**Phase 1 (Current):** Build Darwin, demonstrate it can systematically search a meaningful combinatorial space in biology or materials science, produce at least one non-obvious discovery that validates the system.

**Phase 2:** Enter into research partnership agreements with pharmaceutical or materials companies, directing Darwin at specific high-value problems in exchange for milestone payments or IP arrangements. This validates commercial viability.

**Phase 3:** Generalize Darwin across multiple scientific domains simultaneously, increasing search velocity and the breadth of targets it can address.

**Phase 4:** Apply Darwin to AI research itself -- using the system to discover new architectures, training procedures, or data strategies that advance the frontier of AI capability. This is the most ambitious application: the machine that discovers the next Transformer.

**Exit scenarios:** Acquisition by a major AI lab looking to internalize Darwin's recursive improvement capability; acquisition by a pharmaceutical giant seeking proprietary discovery infrastructure; IPO if multiple discovery verticals achieve commercial scale.

## 10. What Is Missing from Public Data

- **Darwin capability today:** No disclosed benchmarks, experiments, or results -- what has the system actually been run on, and what has it found?
- **Technical architecture:** The specific ML approach underlying Darwin (Bayesian optimization, RL, meta-learning, or novel methods?) is not disclosed
- **Time horizon to commercial partnership:** How far away is a first revenue event, and what are the milestones between now and that event?
- **Compute requirements and burn rate:** Running Darwin at meaningful experimental throughput requires significant GPU compute
- **IP strategy:** How does Thesis protect discoveries? Patents, trade secret, or license to partners?
- **Biology vs. materials science priority:** Which domain does Darwin tackle first, and why?
- **Scientific advisory board:** Who are the domain experts advising on biology and materials science targets?
- **Luigi Charles background:** How does prior stablecoin payments infrastructure experience translate to building an autonomous AI research lab?

## 11. Founder Interview Questions

1. What has Darwin actually been run on so far -- what is the most complex experiment it has successfully executed, and what did it find?
2. The recursive self-improvement claim is the core of the thesis -- can you explain the specific mechanism by which Darwin's search policy improves from one experiment to the next?
3. You are targeting biology and materials science -- what is the first specific domain (e.g., protein-ligand binding, battery electrolyte design) and why did you choose it as the starting point?
4. How do you think about the "research lab vs. software company" business model question -- do you intend to commercialize discoveries directly, license Darwin to partners, or a combination?
5. Google DeepMind has AlphaFold, GNoME, and AlphaChip -- what does Darwin do that their internal systems do not, and why will they not simply build what you are building?
6. What is the compute budget for running Darwin at meaningful experimental throughput, and how much of the seed capital is earmarked for compute vs. team?
7. Sergio brings Google X, Nvidia, and Stanford AI Lab credentials -- what specific insight from that experience drove the conviction that recursive self-improvement on the experiment selection policy is the right technical bet?
8. What is the IP strategy when Darwin discovers something valuable -- patent, trade secret, or exclusive license to a commercial partner?
9. If Darwin's mechanism works for biology and materials science, it should in principle work for AI research itself (discovering new architectures, training methods). Is that a planned application, and if so, when?
10. What does the next 18 months look like -- what is the technical milestone you need to hit to raise a Series A, and what is the target round size and investor profile?
