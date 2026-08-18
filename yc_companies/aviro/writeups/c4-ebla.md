# Introducing C⁴ and Ebla-1

**URL:** https://www.aviro.ai/writeups/c4-ebla
**Description:** A benchmark on grounded reasoning and a state-of-the-art model.

---

## Introducing and Ebla-1

A benchmark on grounded reasoning and a state-of-the-art model.

Research
·
March 10, 2026
Read Paper
See Samples

### Methodology

#### Environments

Domain specialists authored all corpora, tasks, and gold outputs. Most tasks require cross-source reasoning: for example, calculating a team's budget utilization from an org chart, a compliance report, and a Workday export. Every expert performed their own tasks end-to-end, ensuring each task is solvable and each rubric criterion is grounded in a verified answer.

Environment Creation

Step-by-step flow from simulated company setup to validated tasks, rubrics, and environment delivery

Define Simulated Company
A lead domain expert designs a simulated company's structure, relationships, and document plan.
Select industry vertical
Make knowledge graph
Make document templates
Plan document mix
Setup review
2 reviewers
→
Create Platform Clones
Platform engineers build replicas of platforms, populated by data from the knowledge graph.
Salesforce
⁠
Google Analytics
⁠
Zuora
⁠
AWS
⁠
HubSpot
⁠
Workday
⁠
ServiceNow
⁠
Tableau
⁠
SAP
⁠
Power BI
⁠
Internal Tools
⁠
→
Create Corpus
Domain experts author a diverse set of documents representing the company knowledge graph.
PDF
⁠
Sheets
⁠
Slides
⁠
Docs
⁠
PPTX
⁠
DOCX
⁠
XLSX
⁠
Consistency review
2 reviewers
Task Specification
Domain experts define the prompt, tone, ontology, failure profile, verifier bundle, and metadata before calibrating against frontier models.
Write prompt with realistic tone, voice, and ambiguity
Specify expected deliverable and answer format
Assign ontology category and task type
Set failure timing tier and target surfaces
Build verifier bundle and scoring logic
Attach metadata, artifact pointers, and tags
Test with frontier models and iterate
→
Gold Outputs & Rubrics
A separate expert solves each task, writes the gold reference, and verifies the binary rubric plus end-to-end checks. Gold must score perfectly or prompt and rubric are fixed.
Separate expert solves task end-to-end
Produce gold output in the required format
Record root cause, correct fix, and expected checks
Write weighted binary rubric criteria
Validate gold path and end-to-end checks
Alignment QA
3 reviewers
Human Baselining
New experts execute some tasks to verify feasibility and fix any issues found.
Fresh experts execute sample
Verify solvability & calibrate time
Iterate prompts & rubrics
→
Judge Calibration
Build expert-labeled validation set to verify automated judge reliability.
Sample diverse model outputs
Build expert-labeled set
Validate judge accuracy
→
Final Deliverables
Environment delivery includes artifacts, validated tasks, verifier bundles, and the ontology and metadata needed to run them correctly.
Artifacts
Tasks & Tone Specs
Verifiers & Gold Paths
Ontology & Metadata

spans three simulated enterprise environments: a SaaS analytics platform, a financial services firm, and a chemical manufacturing company. Each is generated from a knowledge graph that serves as the single source of truth. The graph encodes entities (people, teams, products, customers, policies, financial records) and their relationships; both the document corpus and platform clones (e.g., Salesforce, ServiceNow, Workday) are populated directly from it.

#### Environment Creation

Step-by-step flow from simulated company setup to validated tasks, rubrics, and environment delivery

#### Agent

The agent follows a search-fetch-answer loop with a fixed budget of 36 tool-use steps. returns up to 5 results ranked by semantic similarity. retrieves and analyzes a document. For PDFs, an isolated LLM call to the native PDF API analyzes the document against the query without the raw content entering the main context. The agent submits its final response with page-level citations once it has acquired sufficient information.

#### Evaluation

Each task has a rubric of binary criteria partitioned across the four axes . Let be the LLM judge's verdict for criterion and its signed weight (positive for rewards, negative for penalties such as fabrication). The final score is:

We weight the rubric most heavily toward Correctness, then Completeness, then Citations, and finally Composition.

### Results

C4
Axes

Performance by evaluation axis

Score
30%
15%
0%
Ebla-1 High
Opus 4.6 High
Sonnet 4.6 High
GPT-5.4 High
Gemini 3.1 Pro High
GPT-5.2 High
Grok 4.1 Fast High
GPT-OSS-120b High
Gemini 3 Flash High
Correctness
Completeness
Composition
Citations

Correctness is the primary discriminator across models, driven by differences in retrieval accuracy and visual document extraction. Composition is the most uniform axis — even poor responses tend to be well-formatted. Citations varies substantially: weaker models provide vague document references while the strongest cite exact document IDs and page numbers.

Categories & Modalities

Performance across document categories and input modalities

Model
GRC
People
Finance
Sales
Engineering
Operations
Text
Tabular
Visual
Ebla-1 High
8%
28%
33%
23%
39%
20%
29%
12%
24%
Opus 4.6 High
0%
15%
37%
0%
54%
0%
21%
14%
26%
Sonnet 4.6 High
7%
34%
23%
10%
28%
17%
25%
0%
17%
GPT-5.4 High
1%
3%
30%
18%
27%
14%
23%
2%
14%
Gemini 3.1 Pro High
0%
20%
24%
0%
10%
20%
16%
0%
12%
GPT-5.2 High
0%
2%
18%
3%
35%
0%
13%
16%
0%
Grok 4.1 Fast High
0%
0%
14%
14%
12%
0%
12%
0%
0%
GPT-OSS-120b High
0%
0%
14%
7%
13%
0%
10%
0%
2%
Gemini 3 Flash High
2%
0%
16%
9%
0%
2%
7%
9%
0%

AI agents fail along several factors: retrieval, reasoning, perception, and calibration. The hardest tasks often fail on retrieval, multi-hop logic, or visual parsing.

During evaluation, we identified several failure modes across frontier models. The two most consequential are failures of abstention and visual misinterpretation.

When the corpus lacks the requested information, every model generates a plausible-sounding answer, citing real documents that don't contain the claimed information. The output is indistinguishable from a well-sourced response without manually checking every citation. In compliance or legal contexts, a confident wrong answer is worse than no answer.

#### C4
Axes

Performance by evaluation axis

Score
30%
15%
0%
Ebla-1 High
Opus 4.6 High
Sonnet 4.6 High
GPT-5.4 High
Gemini 3.1 Pro High
GPT-5.2 High
Grok 4.1 Fast High
GPT-OSS-120b High
Gemini 3 Flash High

Correctness
Completeness
Composition
Citations

#### Categories & Modalities

Performance across document categories and input modalities

### Training

The rubric provides dense partial credit, making it well-suited as an RL training signal, not just an evaluation. Each task's rubric contains binary criteria with signed weights, producing a near-continuous reward distribution rather than the sparse binary signal typical of agentic benchmarks. The four axes provide independent reward dimensions, and the simulated corpora are contamination-free by construction.

We trained GPT-OSS-120b High, a 120B open-weight model that scores 7.1% on , below nearly every frontier model we tested. Most runs produce near-zero scores: the model either fabricates answers that trigger penalty criteria or hedges so aggressively that it fails to answer the question.

We deployed OpenAI's RFT API on 30 training tasks (10 per environment) with the score as the RL reward signal. The training tasks are stratified by difficulty across anchor tasks (baseline score 60–75%), main tasks (25–60%), and stretch tasks (<25%). Training ran for 30 epochs with 8 rollouts per task per epoch (7,200 rollouts total): no SFT warmup, no curated demonstrations, no human preference labels. Fabrication penalties were retained in the reward signal.

Each trace receives as reward, mapped to [0, 1]. Because the numerator includes negative-weight criteria, triggering fabrication penalties can yield a lower reward than a blank response. That made fabrication expensive enough that early training favored safe refusal. But because the rubric also rewarded verified partial progress, continued RL pushed the model toward calibrated commitment: answer what is supported, reject nearby unsupported substitutes, and abstain only on the unresolved parts.

The post-trained model, Ebla-1, scores 25.4% mean on the full 40-task benchmark, 5 PP above the best frontier model (Opus 4.6 High at 20.1%) and a +18.3 PP gain over the baseline.

### Access

For more details, contact founders@aviro.ai.

References
1.
Benchmarking Deep Search over Heterogeneous Enterprise Data
arxiv.org
2.
Salesforce/HERB · Datasets at Hugging Face
huggingface.co
3.
WixQA: A Multi-Dataset Benchmark for Enterprise Retrieval-Augmented Generation
arxiv.org
4.
Wix/WixQA · Datasets at Hugging Face
huggingface.co
5.
Introducing OfficeQA: A benchmark for end-to-end grounded reasoning | Databricks Blog
databricks.com
6.
GitHub - databricks/officeqa: Repository for getting started with the OfficeQA Benchmark.
github.com
7.
MTRAG: A Multi-Turn Conversational Benchmark for Evaluating Retrieval-Augmented Generation Systems for ACL 2025
research.ibm.com
8.
MTRAG: A Multi-Turn Conversational Benchmark for Evaluating Retrieval-Augmented Generation Systems
arxiv.org
9.
Unanswerability Evaluation for Retrieval Augmented Generation
arxiv.org
10.
Deep research | OpenAI API
platform.openai.com

Footnotes

Grounded reasoning — Multi-step inference where every claim must be traceable to a specific source document, page, and passage, as opposed to free-form generation or closed-book QA. ↩

Enterprise — A large, structured organization with governance, repeatable processes, compliance, complex IT, and cross-functional coordination. Enterprise data refers to the organization's authoritative, shared information used across teams and systems. Enterprise documentation refers to internal authored files — policies, specs, roadmaps, notes, training materials, and presentations — that teams rely on for operations and decisions. ↩

Simulated — Created manually by domain experts; no proprietary corporate data is used. ↩

### References

1.
Benchmarking Deep Search over Heterogeneous Enterprise Data
arxiv.org
2.
Salesforce/HERB · Datasets at Hugging Face
huggingface.co
3.
WixQA: A Multi-Dataset Benchmark for Enterprise Retrieval-Augmented Generation
arxiv.org
4.
Wix/WixQA · Datasets at Hugging Face
huggingface.co
5.
Introducing OfficeQA: A benchmark for end-to-end grounded reasoning | Databricks Blog
databricks.com
6.
GitHub - databricks/officeqa: Repository for getting started with the OfficeQA Benchmark.
github.com
7.
MTRAG: A Multi-Turn Conversational Benchmark for Evaluating Retrieval-Augmented Generation Systems for ACL 2025
research.ibm.com
8.
MTRAG: A Multi-Turn Conversational Benchmark for Evaluating Retrieval-Augmented Generation Systems
arxiv.org
9.
Unanswerability Evaluation for Retrieval Augmented Generation
arxiv.org
10.
Deep research | OpenAI API
platform.openai.com

### Footnotes

Grounded reasoning — Multi-step inference where every claim must be traceable to a specific source document, page, and passage, as opposed to free-form generation or closed-book QA. ↩

Enterprise — A large, structured organization with governance, repeatable processes, compliance, complex IT, and cross-functional coordination. Enterprise data refers to the organization's authoritative, shared information used across teams and systems. Enterprise documentation refers to internal authored files — policies, specs, roadmaps, notes, training materials, and presentations — that teams rely on for operations and decisions. ↩

Simulated — Created manually by domain experts; no proprietary corporate data is used. ↩
