# Attunement — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** AI, Healthcare, Workflow Automation
**Team:** 3 (Angie Muller - Founder) | **Founded:** 2024 | **Website:** attunement.ai
**Data Confidence:** Medium — YC profile describes the mission clearly; crawled website provides additional product framing around clinical records extraction and structuring, but depth on specific customers and pricing is limited.

---

## Industry Reality and Underlying Pain

Behavioral health is one of the most documentation-intensive sectors in American healthcare, and its records are among the most fragmented. A patient receiving behavioral health services — which includes outpatient mental health therapy, substance use disorder treatment, psychiatric medication management, and intensive outpatient programs — typically has records scattered across multiple providers, multiple EHR systems (Epic, Athena, eClinicalWorks, and dozens of specialty behavioral health EHRs like Kipu, Credible, Netsmart, and Welligent), paper-based progress notes, faxed referrals, and handwritten intake forms. Unlike other medical specialties where imaging and lab results provide objective, structured data points, behavioral health records are heavily narrative and qualitative — session notes, risk assessments, treatment plans, and behavioral observations written in free text by clinicians.

The fragmentation creates severe operational problems at multiple levels. For operators (behavioral health networks, health systems, payers, managed care organizations), the inability to get a unified view of a patient's clinical history means every new episode of care starts with incomplete information. Clinicians make decisions without knowing the patient's full diagnostic history, prior treatment responses, or current medication regimen — a problem that in behavioral health can have life-threatening consequences, particularly for patients with suicidality, self-harm history, or complex psychiatric presentations. For AI systems being built to assist with clinical decision support, scheduling, and care coordination, the underlying data quality is so poor that models built on it inherit the fragmentation and miss critical clinical context.

The regulatory environment compounds the problem. Behavioral health records have additional privacy protections under 42 CFR Part 2 (substance use disorder records) and HIPAA's general mental health protections. This means aggregating records from multiple sources requires specific patient consent workflows and careful data handling, adding friction to any technical solution.

## Why This Problem Deserves a Company Now

Several forces converged in 2023-2024 to create the right conditions for a company like Attunement. The behavioral health sector experienced massive capacity expansion following COVID-19, as telehealth platforms (Cerebral, Done, BetterHelp, Talkspace, and dozens of others) scaled rapidly, creating new data sources and new patient populations moving between multiple providers. This expansion also attracted significant venture capital and PE investment into behavioral health networks and practice management companies, creating a new buyer cohort (funded operators) who are investing in infrastructure and willing to pay for products that improve operational efficiency.

Simultaneously, the deployment of AI in clinical settings has moved from research to production. Health systems and behavioral health networks are now actively building AI tools for care management, risk stratification, and clinical decision support — but these tools require structured, high-quality patient data as inputs. The realization that raw behavioral health records are too fragmented and unstructured to feed directly into AI models has created demand for an intermediate layer: a system that transforms raw records into clean, structured, AI-ready data. Attunement is building exactly that layer.

The third enabling condition is LLM capabilities. Extracting and reconciling clinical information from heterogeneous free-text sources (faxed PDFs, scanned paper forms, EHR exports in different formats) is a hard NLP problem that became tractable with GPT-4 class models in 2023. The combination of reliable information extraction and structured output generation is precisely what modern LLMs do well when properly prompted and constrained.

## What Customers Did Before

Before Attunement, behavioral health organizations handled records fragmentation through a combination of manual chart reviews, abstraction teams, and incomplete data acceptance. Clinical abstraction — where trained medical records staff manually review incoming records and summarize relevant information into a structured format — is a multi-billion-dollar industry. It is expensive (typically $10-30 per chart depending on complexity), slow (24-48 hours turnaround is standard), and imperfect (human abstractors miss details, particularly when reviewing records from unfamiliar EHR formats).

For care coordination specifically, the workaround was phone-based or fax-based record requests between providers, with coordination staff spending significant time tracking down records, chasing authorizations, and manually entering data into destination systems. This is the operational reality in behavioral health today, and it is a meaningful cost center for any organization that handles complex patients moving between multiple care settings.

## Product Mechanics

Attunement extracts, reconciles, and structures behavioral health records from any source. The crawled website describes the product as a "clinical memory layer for complex healthcare operations" that "helps specialty medicine and healthcare organizations turn outside records, EHR data, faxes, and clinical imaging into structured, clinician-ready intelligence."

The specific mechanics, based on public descriptions: Attunement ingests records from multiple source types (faxes, EHR data exports, paper-based forms), applies AI-based extraction to identify and structure clinical entities (diagnoses, medications, treatment episodes, risk assessments, behavioral observations), reconciles conflicting or duplicative information across sources, and outputs a unified structured patient profile that is linked back to source documents. The website specifically notes "citations mapped to every input document" — meaning every fact in the output can be traced back to the specific page of the specific document it came from. This citation capability is critical for clinical use cases where clinicians need to verify AI-generated summaries before acting on them.

The product appears to be positioned as both a direct clinical tool (clinicians can review structured summaries) and a data infrastructure layer (AI systems and operators can consume structured outputs through an API). The YC launch description also references "patient monitoring and treatment recommendation" suggesting a more active clinical decision support layer on top of the base extraction capability.

## Key Wedge and Differentiation

Attunement's key wedge is the combination of behavioral health domain specificity and citation-linked outputs. Generic document extraction tools (like those built on standard LLM APIs) can extract text from clinical documents, but they do not understand the specific clinical ontology of behavioral health (DSM diagnoses, SUD treatment terminology, psychiatric medication classes) and do not provide the citation-level auditability that clinicians require before trusting AI-generated summaries.

The "built for work that gets scrutinized" positioning on the website directly addresses the clinical trust problem. In healthcare, an AI summary that cannot be verified is not useful — it creates liability rather than reducing it. By mapping every output to its source document and page, Attunement makes the output verifiable in seconds, which is the key enabler for clinician adoption.

## Customer Profile

Attunement serves two distinct buyer profiles. The first is the behavioral health operator: a multi-site outpatient behavioral health network, an addiction treatment network, or a health system behavioral health service line. These buyers have operations teams who are actively spending money on manual abstraction or chart review, and they have budgets for workflow automation tools. The economic case is straightforward: replace $15-30 per manual chart abstraction with an automated solution at a fraction of the cost.

The second buyer is the healthcare technology platform: EHR vendors, care management software companies, and AI clinical decision support companies that need structured behavioral health data as an input to their own products. These buyers are paying for data infrastructure rather than workflow automation, and the pricing model would be different (API consumption-based rather than per-seat).

## Business Model and Pricing

No pricing information is publicly available. The most likely model (inference) is a combination of per-chart or per-patient processing fees for the document extraction workload, plus potentially a platform subscription for the ongoing monitoring and care management features. Healthcare AI companies in the clinical data extraction space typically price on a per-document or per-patient basis, often with annual contract minimums that provide revenue predictability. Given the citation and auditability features, a premium price relative to generic document extraction tools is defensible.

## Competitive Landscape

Attunement competes against several categories of solutions. Direct competitors in clinical document extraction include companies like Veeva (pharmaceutical and life sciences), Suki (clinical note assistance), Nuance (Microsoft, clinical documentation AI), and specialty health information management companies. In the behavioral health-specific space, the company faces less direct competition — most clinical AI companies focus on primary care, radiology, or oncology rather than behavioral health specifically. More relevant competitors are companies like Nabla (AI for clinical documentation), Abridge (AI-generated clinical notes), and Helixa (health data extraction), though none appear to be specifically focused on behavioral health records reconciliation.

The most significant competitive moat risk is from EHR vendors themselves: Epic and other major vendors are building their own AI extraction and summarization capabilities. If Epic or Athena builds a native behavioral health records reconciliation tool, it would have a significant distribution advantage. However, Epic's notoriously slow product development cycle and the complexity of multi-EHR environments (most behavioral health networks use multiple EHR systems) means there will likely be a meaningful window for Attunement to establish customer relationships and data assets.

## Expansion Path

The natural expansion from behavioral health records extraction runs in three directions. First, depth within behavioral health: moving from extraction and structuring to active clinical decision support (risk stratification, treatment recommendation, outcome prediction) creates higher value and deeper integration with clinical workflows. Second, adjacent clinical specialties: the same records fragmentation problem exists in physical medicine, primary care, and specialty medicine for complex patients with multiple comorbidities. Third, the payer market: managed care organizations and insurers that need structured clinical data for utilization management, prior authorization, and care management programs represent a large and willing-to-pay customer base.

## What Is Missing from Public Data

Customer names and specific case studies are not available. The specific EHR integrations supported are not disclosed. The team composition beyond founder Angie Muller is not clear — with a team of 3 and no other founder bios, the technical capability and clinical domain expertise of the rest of the team is unknown. The regulatory approach to HIPAA and 42 CFR Part 2 compliance is not described. The status of any BAA (Business Associate Agreement) requirements and SOC 2 compliance is not confirmed.

## Founder Interview Questions

1. Which specific EHR systems and document formats does Attunement currently support for ingestion, and what is the process for adding a new source?
2. What is the measured accuracy of your extraction relative to manual abstraction — how do you evaluate and benchmark this?
3. Who are your current customers, and are they behavioral health operators, technology platforms, or both?
4. How do you handle the 42 CFR Part 2 requirements for substance use disorder records, which require specific patient consent before sharing between providers?
5. What is the pricing model — per-chart, per-patient-month, or platform subscription?
6. The launch description mentions "patient monitoring and treatment recommendation" — how developed is this layer relative to the base extraction product?
7. What is the typical integration pathway for a new customer — how long does it take from signed contract to live data flowing through the system?
8. How do you handle situations where records from two different sources contradict each other on a critical clinical fact (e.g., different diagnoses or conflicting medication histories)?
9. Are you seeing demand from AI companies that want to use your structured data as training data or as real-time inference inputs?
10. What is the roadmap for expanding beyond behavioral health into adjacent clinical specialties, and which specialty would be the next logical target?
