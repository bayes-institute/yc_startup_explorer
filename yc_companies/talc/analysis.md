# Investment Memo: Talc

**Company:** Talc  
**Slug:** talc  
**Batch:** S23 (Summer 2023)  
**Stage:** Early  
**Location:** Seattle, WA  
**Team Size:** 3  
**Website:** https://talc.ai  
**Industries:** Artificial Intelligence, Healthcare IT

---

## 1. Industry Reality and Underlying Pain

Clinical data locked inside Electronic Health Records (EHRs) is among the most valuable and most inaccessible structured information in modern medicine. Hospitals run on EHR platforms like Epic, Cerner, and Meditech, generating millions of clinical notes daily. These notes contain patient history, medication changes, diagnoses, lab events, adverse outcomes, and physician observations, all recorded in free-form natural language peppered with abbreviations, inconsistent terminology, and institution-specific shorthand.

Medical researchers desperately need this data extracted in structured form to run studies, build disease registries, generate real-world evidence, satisfy regulatory reporting, and power clinical decision support tools. The traditional answer has been manual chart abstraction: trained medical coders and nurses reviewing notes line by line. This is extraordinarily expensive, slow, and error-prone. A single chart review can cost $50-150 in labor; clinical trials routinely require abstracting thousands of charts.

The pain is structural: EHRs were built for billing, not research. Their structured fields capture a fraction of clinical reality. The narrative note is where the clinical truth lives, and until recently, extracting it at scale required human reviewers who were hard to hire, hard to train consistently, and impossible to scale rapidly.

---

## 2. Why This Problem Deserves a Company Now

The convergence of large language models capable of reading clinical text with high comprehension and the growing regulatory appetite for real-world evidence creates a narrow window for a purpose-built extraction layer. Prior NLP solutions could handle constrained vocabularies but broke down on the diversity and noise of real clinical notes. LLMs trained on biomedical corpora can handle this variability in ways that were not possible two years ago.

The FDA increasing acceptance of real-world evidence for drug approval has created substantial demand from pharmaceutical companies, CROs, and health systems for structured clinical event data. Decentralized clinical trials require automated data capture. Value-based care contracts require outcome measurement at scale. The 21st Century Cures Act and its interoperability mandates have pushed more clinical data into accessible APIs (FHIR), lowering the data access barrier.

---

## 3. What Customers Did Before

Before solutions like Talc, medical researchers relied on:

- **Manual chart abstraction:** Trained nurses, medical coders, or research coordinators reading notes and transcribing events into structured databases. Expensive, slow, inconsistent across abstractors.
- **In-house NLP tools:** Large health systems built bespoke NLP pipelines using libraries like cTAKES or MedSpaCy. These required continuous engineering maintenance and struggled with novel event types.
- **Commercial health informatics vendors:** Vendors like Komodo Health, Veeva Nitro, or Aetion offered structured claims and EHR data products, but these were expensive data subscriptions rather than extraction tools, relying on coded fields rather than narrative text.
- **Offshore abstraction services:** Some organizations sent chart review work to offshore medical coding firms, introducing latency, confidentiality risk, and consistency problems.
- **Structured EHR fields only:** Many researchers limited their studies to what was already coded, systematically ignoring the richer narrative record and introducing significant selection bias.

The result was that most research organizations either accepted slow, expensive, lower-quality data or narrowed their questions to fit the available structured data, a deeply unsatisfying trade-off that has constrained medical research for decades.

---

## 4. Product Mechanics

Talc positions itself as an LLM-powered medical abstraction engine. The core workflow:

1. **Ingestion:** Clinical notes, typically unstructured narrative text from EHR exports or FHIR APIs, are fed into the platform.
2. **Extraction specification:** Researchers define the events, metrics, or data points they want pulled.
3. **LLM processing:** Talc applies large language models, likely fine-tuned or prompted with clinical domain knowledge, to identify and extract specified events from each note.
4. **Output:** Results are returned as structured data, likely tabular outputs, timestamped event logs, or structured JSON, ready for research databases, EDCs, or analysis pipelines.

The YC launch page titled "Debugger for your LLMs" suggests the company may also offer tooling to help teams understand and validate LLM outputs. This meta-layer helps researchers see why an extraction decision was made, a meaningful differentiator in clinical contexts where a hallucinated event date has real consequences.

---

## 5. Key Wedge and Differentiation

Talc wedge is purpose-built clinical specificity layered on top of general LLM capability. Key differentiators:

- **Domain depth:** General-purpose LLMs can read clinical text, but a product built around clinical extraction workflows, understanding note structure, medical event hierarchies, and temporal logic in clinical records, should substantially outperform off-the-shelf prompt engineering.
- **Validation layer:** The debugger framing suggests explainability tooling critical for clinical research where every extracted event needs to be auditable.
- **Workflow integration:** Success requires fitting into existing research operations infrastructure (REDCap, CTMS systems, EDCs), not just performing accurate extraction in a demo.
- **Accuracy on rare events:** Clinical trial endpoints often involve low-frequency adverse events where recall is paramount. A model that extracts 95% of common diagnoses correctly may still fail on the 3% of notes describing an ambiguous AE that determines a trial outcome.

The competitive moat will ultimately derive from proprietary training data, accumulated clinical ontology knowledge, and sticky workflow integrations rather than the underlying model architecture alone.

---

## 6. Customer Profile

**Primary buyers:**
- Academic medical centers and hospital research departments running retrospective chart review studies
- Pharmaceutical companies and contract research organizations (CROs) conducting real-world evidence (RWE) studies for FDA submissions, label expansion, or comparative effectiveness research
- Health systems building quality registries, outcome tracking systems, or population health databases

**Secondary buyers:**
- Digital health companies needing structured clinical data inputs for their AI models
- Medical device companies conducting post-market surveillance using EHR data

**Buyer personas:** Clinical informaticists, biostatisticians, medical directors of research, VP of RWE at pharma companies, principal investigators at academic centers.

**Key purchase signals:** Active chart abstraction workload, ongoing RWE program, clinical trial data operations, IRB-approved retrospective studies.

---

## 7. Business Model and Pricing

Talc pricing is not publicly disclosed. Based on comparable healthcare data and NLP extraction companies, the likely monetization approaches include:

- **Per-chart or per-note pricing:** Consumption-based model aligned with actual usage. Attractive to research teams with variable workloads.
- **Project-based fees:** Fixed-price engagements for defined abstraction projects, common in CRO and pharma contexts where budget is allocated at the study level.
- **SaaS subscription:** Platform access fee for teams with ongoing, recurring abstraction needs such as health system registry maintenance.
- **Enterprise contracts:** Large pharma companies and health systems likely require annual enterprise agreements with data security addenda, BAA execution, and dedicated support.

Given the team size of 3 and S23 vintage, the company is almost certainly in early customer development mode with a handful of pilot or paying customers. The path to scale is replacing the services component with a more automated, self-serve platform.

---

## 8. Competitive Landscape

- **Komodo Health / Veeva / Aetion:** Large RWE data platforms, but primarily sell pre-structured data products rather than extraction tooling. Not head-to-head competitors for the extraction workflow.
- **Syntegra, Datavant:** Focus on data privacy, de-identification, and linkage rather than extraction from unstructured text.
- **John Snow Labs / AWS HealthLake / Google Healthcare NLP:** Enterprise NLP infrastructure for health, but require significant technical integration effort and are not purpose-built research workflows.
- **Manual abstraction vendors:** Offshore coding and abstraction services are slow, expensive, not scalable, but deeply entrenched in regulatory-grade research.
- **In-house informatics teams at AMCs:** The largest health systems will build some of this internally, but the majority of mid-tier hospitals and pharma sponsors lack the talent.

The primary competition is the incumbent manual process. The risk is that large EHR vendors (Epic, Oracle Health) build extraction tooling natively, or that general-purpose AI vendors (Microsoft, Google) bundle clinical extraction into enterprise health clouds.

---

## 9. Expansion Path

Near-term:
- **Horizontal event coverage:** Adding support for additional event types, therapeutic areas, and clinical contexts to serve more study designs.
- **Institution count:** Going from a handful of pilot sites to dozens of health systems and pharma sponsors.
- **EHR integration depth:** Direct integrations with Epic FHIR API, Oracle Health, and other EHR systems to reduce data ingestion friction.

Medium-term:
- **Regulatory-grade abstraction:** Building toward FDA-accepted extraction workflows for NDA and BLA submissions, unlocking the highest-value pharma spend.
- **Prospective data capture:** Extending from retrospective chart review to real-time event flagging for ongoing studies.
- **Registry and cohort building as a service:** Helping hospitals maintain disease-specific registries as a managed service.

Long-term:
- A sufficiently large extraction workflow with validated outputs across many institutions creates a proprietary dataset that could power benchmarking products, federated research networks, or licensing of de-identified structured clinical event datasets.

---

## 10. What Is Missing from Public Data

- **Revenue or paying customer count:** No public signal on ARR, customer count, or contract values. Unknown whether the company has transitioned from pilots to recurring revenue.
- **Validation methodology:** No published accuracy benchmarks (precision, recall, F1) on clinical extraction tasks. Critical for clinical research adoption.
- **HIPAA and data governance posture:** No public information on data security architecture, BAA policies, or whether data is processed on-premises versus cloud.
- **EHR integrations:** Which EHR systems they have live integrations with versus requiring manual data export.
- **Founder clinical background:** Matt Lee background is engineering (Facebook, Airbnb) with no visible clinical informatics expertise.
- **Pivot context:** The launch title "Debugger for your LLMs" suggests the product framing has evolved from a general LLM debugging tool toward clinical extraction. Understanding the pivot history would be important.

---

## 11. Founder Interview Questions

1. The YC launch was titled "Debugger for your LLMs" but the current product is clinical event extraction. Walk me through what changed, what you learned from early users, and how you arrived at the current focus on medical abstraction specifically.

2. How do your extraction accuracy rates compare to trained human abstractors on the same notes, and what is your methodology for measuring and reporting that comparison to prospective customers?

3. What does your data governance and HIPAA compliance architecture look like: are you processing PHI in the cloud, on-premises, or in a hybrid model, and have you executed BAAs with customers yet?

4. Which EHR systems are you currently integrated with via FHIR or direct export, and what does the typical data ingestion workflow look like for a new customer?

5. Who is the actual economic buyer at your current customers: is it the research office, clinical informatics, the IRB, a PI, or a pharma sponsor, and what does the procurement and contract cycle look like?

6. What is your current ARR or revenue run rate, how many paying customers do you have, and what is the mix between project-based fees and recurring SaaS contracts?

7. Manual chart abstraction has deep regulatory precedent in FDA submissions. What would it take for your extracted data to be acceptable in a regulatory filing, and are any of your current customers using your output in that context?

8. Matt Lee background is engineering at Facebook and Airbnb. Who on the team or advising has the clinical informatics, medical coding, or biomedical NLP domain expertise needed to build credibility with academic medical center buyers?

9. What is the largest abstraction job you have run to date in terms of note volume, and what does your infrastructure cost structure look like at scale given LLM inference costs?

10. What is your primary growth motion right now: outbound to pharma sponsors, inbound from health system research offices, or through CRO partnerships, and where are you seeing the strongest pull?
