# Atlas Discovery -- VC Analyst Investment Memo

**YC Batch:** Summer 2026 | **Location:** San Francisco, CA | **Category:** AI Drug Discovery / Biotech
**Team:** 3 (Sanjukta Bhattacharya, Shaamil Karim) | **Founded:** 2026 | **Website:** https://atlasdiscovery.bio
**Data Confidence:** Medium -- website and blog crawled with substantive content on the thesis; no product screenshots or customer references; extremely early stage (S26 batch)

---

## Industry Reality and Underlying Pain

Nine out of ten drugs fail in clinical trials. This is the central fact that Atlas Discovery is built around, and it represents one of the most expensive failures in modern science. The global pharmaceutical industry spends over $250 billion annually on R&D, and the average cost to bring a single drug to market has reached approximately $2.6 billion when accounting for the cost of all the drugs that fail. The majority of these failures occur in Phase II and Phase III clinical trials -- late-stage studies that have already consumed years of preclinical work and hundreds of millions of dollars.

The root cause Atlas Discovery identifies is what the scientific community calls the "translational gap." Animal models (mice, rats, non-human primates) and in vitro cell cultures cannot reliably predict how human patients will respond to a drug. Human biology is too heterogeneous -- too variable across individuals, genetic backgrounds, disease subtypes, and comorbidities -- for any simplified model to capture. A drug that cures every mouse with a particular cancer may work in 20% of human patients, fail in 50%, and cause adverse events in the remaining 30%. Neither the mice nor the cell cultures warned you that this would happen.

This translational failure is not just a scientific problem; it is an economic and humanitarian one. Drugs that would benefit specific patient subpopulations fail in broad-population trials because the signal is diluted by non-responders. Compounds that were abandoned because they "failed" in trials may work perfectly well for the 20% of patients whose biology makes them responsive -- but the field has no way to identify those patients in advance. As Atlas Discovery's blog articulates: "effectiveness is a property defined over a group, in which response is expected to be as heterogeneous as the patients themselves. If response could be predicted at the individual level, based on all the data collected for a patient, rather than at the level of a group characteristic of a clinical trial, we could determine the correct subsets of patients for which a drug works."

The disconnect between preclinical data and human outcomes is particularly vicious because the data problem is not a lack of data. Clinical trials generate enormous datasets: genomics, transcriptomics, proteomics, clinical lab values, imaging results, patient-reported outcomes, and adverse event profiles. The problem is that this data sits in disconnected silos -- data from one trial cannot easily be combined with data from another; preclinical data is not linked to the clinical outcomes it was meant to predict; and individual patient response data is not systematically connected to the biological features that might explain that response.

## Why This Problem Deserves a Company Now

The enabling condition that makes this problem tractable in 2026 is the convergence of large-scale genomic databases, foundation model architectures capable of learning from heterogeneous biological data, and the accumulated wealth of clinical trial data that has never been comprehensively integrated.

Foundation models have demonstrated that training on large, heterogeneous datasets without task-specific supervision can yield representations that transfer remarkably well to downstream tasks -- this is the insight from GPT, CLIP, and their descendants. Applied to biology, this suggests that training on all available patient-level data (genomics, clinical measurements, drug responses) without specifying in advance what prediction task matters could yield a model that learns the fundamental structure of human biological response. Atlas Discovery's described approach -- "foundation models of patient drug response trained on pre-clinical and clinical data" -- is exactly this: train a model on the full spectrum of available biological and clinical data, then use it to predict patient response to drugs in future trials.

The founder profiles reinforce the timing argument. Sanjukta Bhattacharya ("excited about making biology a tractable problem") and Shaamil Karim ("excited about AI for predictive biology") reflect the generation of researchers who trained on both advanced biology and modern ML simultaneously, and who believe the combination can close gaps that either field alone could not. The S26 batch suggests this is a very early-stage company, likely in the thesis development and initial model training phase.

## What Customers Did Before

Pharmaceutical companies currently manage the translational gap through several imperfect approaches. Biomarker-driven patient stratification is the most developed: oncology drugs are increasingly approved with companion diagnostics that identify the patient subpopulation most likely to respond (e.g., HER2+ testing for trastuzumab, KRAS mutation testing for certain colorectal cancer drugs). But developing a reliable companion diagnostic typically adds 3-5 years and $100M to a drug program.

A second approach is adaptive trial design: using interim data from early phases to refine patient selection criteria before completing the trial. This is more efficient than traditional sequential trials but requires upfront statistical design investment and is still limited by the predictive signals available.

What no company can currently do is train a model on the accumulated history of drug response data across all trials and patients, identify the multi-modal biological signatures of response at the individual level, and prospectively predict who will respond to a new drug before a trial begins. This is Atlas Discovery's stated ambition. Currently, each drug program must build its own response prediction model from scratch using its own limited data -- there is no shared foundation model of human drug response that can transfer knowledge from one program to the next.

## Product Mechanics

Based on the crawled website and blog posts, Atlas Discovery is building foundation models of patient drug response. The architecture trains on pre-clinical and clinical data simultaneously -- linking animal model responses to subsequent human outcomes -- to learn the patterns of how biological features predict drug response. The YC launch title ("Foundation models that predict patient outcomes") and the blog post "Clinical Trial Response Prediction" describe the application layer: using trained models to predict which patients in a new trial are likely to respond, enabling either better patient stratification in trial design or identification of patient subpopulations for drug repurposing.

The website mentions two specific applications: "agents for drug repurposing" (finding new uses for existing compounds by predicting which patient populations would respond) and "clinical trial response prediction" (predicting who will respond to a drug in a planned trial). Both applications draw on the same underlying foundation model but serve different commercial use cases -- drug repurposing requires finding a response signal for an already-approved compound in a new population, while clinical trial response prediction requires predicting response to a new compound based on biological similarity to responders in historical data.

The blog post on "Introducing Atlas Discovery" articulates the theoretical framework clearly: by learning biological patterns of drug response at the individual patient level across all available data, the model can identify the specific subsets of patients for whom a drug works, rather than averaging across an entire trial population. This is a patient stratification problem at the model level rather than a biomarker problem at the assay level.

## Key Wedge and Differentiation

Atlas Discovery's potential wedge is the "foundation model" approach to drug response prediction -- training on all available data rather than building siloed, program-specific models. If this works, it creates a knowledge compounding dynamic: each additional clinical trial dataset that is added to the training corpus improves the model's ability to predict response for all future programs. This creates increasing returns to data scale that point-solution competitors cannot match.

The specific differentiation from existing AI drug discovery companies (Recursion, Insilico Medicine, Exscientia) is the focus on clinical trial response prediction rather than hit identification or molecule optimization. Recursion's strength is phenomic screening; Insilico Medicine's is molecular generation; Exscientia's is structure-activity relationship optimization. None of these directly address the clinical trial failure problem by predicting patient response at the individual level. If Atlas Discovery's framing is correct -- that the primary failure mode is heterogeneous patient populations rather than bad molecules -- then this is a genuinely distinct position in the AI drug discovery stack.

The data access challenge is the most significant technical and business risk. Clinical trial patient-level data is among the most restricted data in existence -- HIPAA, GDPR, institutional data governance, competitive sensitivity, and trial sponsor confidentiality all constrain access. Atlas Discovery's described approach of synthesizing data across "disconnected silos" must overcome these access barriers through partnerships with pharma companies, CROs, academic medical centers, or data intermediaries.

## Customer Profile

The eventual buyer is the Head of Computational Biology, VP of Clinical Development, or CDO at a biopharmaceutical company running Phase II or Phase III trials. The use case on the trial design side is "which patients should we enroll to maximize our probability of seeing a statistically significant response signal?" -- directly addressing the most expensive failure mode in drug development. The use case on the drug repurposing side is "which of our failed or shelved compounds might work for a different patient population?" -- recovering value from the historical development portfolio.

At this stage (S26 batch, 3-person team), Atlas Discovery likely has no paying customers and is in the early validation and data access negotiation phase. Academic research collaborations (with medical schools or research hospitals that have large patient cohorts) are the natural first-step partnerships before commercial pharma engagements.

## Business Model and Pricing

No pricing information is publicly available, consistent with an extremely early-stage company that has not yet defined its commercial model. The most likely eventual business models are: (1) a SaaS analytics platform where pharma companies access the foundation model's predictions through an API to inform trial design decisions, priced per program or per query; (2) a data partnership model where pharma companies contribute their clinical trial data in exchange for access to the foundation model trained on pooled data; or (3) a consulting/service model where Atlas Discovery runs clinical trial analysis as a service for specific programs (inference). Given the high value of reducing trial failures (a failed Phase III costs $200M+ on average), even a modest improvement in success rates would justify pricing in the millions of dollars per program (inference).

## Competitive Landscape

The AI clinical trial optimization space has several competitors with different approaches. Unlearn.ai has developed digital twins for clinical trial control arms -- a different approach (using AI-generated synthetic patients as control arm comparators) to the same underlying problem of trial inefficiency. TriNetX provides real-world data analytics for clinical trial design and site selection. Medidata Rave (Dassault Systemes) and Veeva Vault provide clinical data management infrastructure but not patient-level response prediction models. Tempus AI uses genomic and clinical data for oncology treatment optimization, which is adjacent to the clinical trial use case.

The most direct competitive threat is from well-funded foundation model companies that could train on clinical data at larger scale: a company like Recursion (which has genomic and phenomic data at large scale) or a pure AI foundation model company (xAI, Anthropic, Google DeepMind) that decides to apply their models to clinical response prediction. The risk is that the foundation model capability commoditizes while the data access and partnership network is what differentiates.

## Expansion Path

The logical first step is establishing academic research partnerships that provide access to clinical trial data for model training, using publications as a credibility-building mechanism. The first commercial engagements would likely be drug repurposing analyses for pharma companies with large portfolios of shelved compounds -- a lower-stakes application than prospective trial design that generates revenue while building track record.

The longer-term vision is to become the repository of patient drug response knowledge -- the foundation model that every clinical program queries to optimize trial design, patient selection, and endpoint selection. If this position can be established, it creates a data moat that compounds with each new program: more data improves the model, which attracts more pharma partnerships, which generates more data.

A particularly interesting expansion path is regulatory agency engagement: if FDA incorporates Atlas Discovery's foundation model predictions into its review of trial design decisions (as it increasingly does with real-world evidence and digital endpoints), the model becomes embedded in the regulatory process in a way that creates near-permanent institutional value.

## What Is Missing from Public Data

The technical architecture of the foundation model is not described -- what data sources are currently in the training corpus, what the architecture looks like (transformer-based? graph neural network? multimodal?), and what benchmark results have been achieved on held-out clinical trial predictions. The data access strategy is completely opaque -- which institutions or data intermediaries have agreed to provide clinical trial data for training. The team composition beyond the two named founders is unknown for a 3-person team. Funding amount beyond YC is not disclosed. There are no customer references, case studies, or published research results that would validate the technical approach in the public domain.

## Founder Interview Questions

1. Your blog describes the goal of predicting individual patient drug response from biological features -- what is the current state of the foundation model: what data is it trained on, what benchmarks have you tested it against, and what is the best published result you can compare to?

2. Clinical trial patient-level data is highly restricted -- which data sources are you currently training on, and have you established formal data access agreements with any pharma companies, academic medical centers, or data intermediaries?

3. The blog post describes drug repurposing as one application -- have you identified specific shelved compounds where your model predicts a responder population that was missed in the original trial, and have you shared this with any pharma company as a proof of concept?

4. How do you distinguish "Atlas Discovery found a predictive biomarker for trial success" from "Atlas Discovery fit a model to historical data that may not generalize to new trials" -- what is your validation methodology for out-of-distribution generalization?

5. Unlearn.ai is well-funded and targets clinical trial efficiency through a different mechanism (digital twins for control arms) -- have you had conversations with potential pharma customers who are evaluating both approaches, and how do they differentiate the use cases?

6. The regulatory implications are significant -- have you engaged with FDA or any regulatory consultants about what evidentiary standards would be required for pharma companies to use Atlas Discovery's predictions to justify patient selection decisions in a regulatory submission?

7. Both founders have academic/research backgrounds without industry pharma experience -- how are you building the pharma business development relationships required to get access to proprietary clinical trial data, and who in your network can open those conversations?

8. Foundation model training requires substantial compute -- what is your current compute budget, and how does compute cost scale with the amount of clinical trial data you add to the training corpus?

9. The drug repurposing application has a natural monetization model (pharma companies pay to find new uses for shelved assets) while the prospective trial design application is more consultative -- which application are you prioritizing first commercially, and why?

10. If your foundation model approach works as theorized, what is the primary barrier to a well-resourced competitor (Recursion, Tempus, or a frontier AI lab) replicating it in 18 months, and what is the sustainable moat beyond being first?
