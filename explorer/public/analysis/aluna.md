# Aluna — VC Analyst Investment Memo

**YC Batch:** S24 | **Location:** San Francisco, CA | **Category:** AI / Life Science / Biomedical Data
**Team:** 3 | **Founded:** 2024 | **Website:** https://alunadata.com/
**Data Confidence:** Low — Website is sparse; company description is brief; very early-stage company with limited public information. YC profile references a prior launch ("Fortress — Manage isolated customer databases in your own cloud") suggesting a significant pivot.

---

## Industry Reality and Underlying Pain

The development of AI models for biomedical and clinical applications — from drug discovery to clinical decision support to diagnostics — is systematically bottlenecked by data quality rather than algorithm quality. The academic and commercial AI research community has spent enormous energy on model architectures, training techniques, and compute optimization. But model performance is ultimately constrained by training data quality, and in the biomedical domain, high-quality training data is extraordinarily scarce, fragmented, and difficult to evaluate.

The core problem has two dimensions. First, existing biomedical datasets are often uncurated: raw data from electronic health records (EHRs), genomic databases, clinical trials, or imaging studies may be technically available but lack the structure, labeling, normalization, and provenance documentation needed to train reliable AI models. A model trained on poorly labeled oncology data that conflates stage III with stage IV cancer, or mislabels benign versus malignant pathology, is worse than useless — it generates confident wrong answers with potentially catastrophic clinical consequences. Second, the evaluation problem is equally severe: building reliable evals (benchmark datasets and test sets) for biomedical AI models is difficult because it requires expert medical labeling, gold-standard case selection, and careful consideration of distribution shift between training and deployment environments.

The company's current description emphasizes work with health organizations to build curated datasets and evals for health AI, with a current focus on oncology. This is a B2B data services and infrastructure business serving AI companies developing health AI models.

## Why This Problem Deserves a Company Now

Several converging factors make 2024-2026 the right moment. First, the explosion of health AI development: dozens of startups and large pharma/tech companies are building AI models for cancer diagnosis, pathology image analysis, drug response prediction, and clinical trial matching — all of which need high-quality training data and rigorous evals. Second, the FDA's increasing focus on AI/ML-based Software as a Medical Device (SaMD) regulation, including the framework for AI/ML-based SaMD and the AI Action Plan, creates regulatory pressure for rigorous validation data that a curated eval provider is positioned to address. Third, the failure of early medical AI deployments (the well-documented problems with pulse oximeters on darker skin tones, dermatology AI bias, and radiology AI overfitting to specific hospital equipment) has created industry awareness that AI model quality depends critically on dataset quality and representativeness.

The oncology focus is specifically well-chosen: cancer AI is one of the highest-value and most actively funded areas of health AI, regulatory pathways are clearest for well-defined diagnostic applications, and oncology data (pathology slides, genomic profiles, clinical notes) is relatively accessible compared to some other medical specialties.

## What Customers Did Before

Health AI companies building models before Aluna faced three inadequate options. First, using public datasets (TCGA, MIMIC, NIH chest X-ray, etc.) which are large but often inadequately labeled, not representative of diverse patient populations, and lack the eval structure needed for rigorous model validation. Second, contracting with hospitals and health systems directly to access de-identified patient data — a process that requires IRB approval, data use agreements, significant legal overhead, and often produces data of inconsistent quality because the hospital's data team is not optimized for AI training. Third, building internal data curation teams — expensive in both time and money, and difficult to staff with the combination of clinical expertise and data engineering skills required. None of these approaches scales well or provides the consistent quality and provenance documentation that a rigorous health AI development pipeline requires.

## Product Mechanics

Based on the minimal website content, Aluna positions itself as a "data foundry for life science AI" offering curated datasets and evals for health AI applications. The website describes "curated human data for life science AI" and references oncology as the initial focus. The language "work with health organizations" suggests a services model where Aluna partners with hospitals, cancer centers, or health systems to curate and structure their existing data into AI-ready datasets. The prior YC launch of "Fortress — Manage isolated customer databases in your own cloud" (referenced in the company profile) is significantly different from biomedical data curation, suggesting a pivot or a reframing of the same core capability (isolated, privacy-preserving data management) for a healthcare-specific use case.

The product appears to combine: data acquisition (working with health organizations to identify relevant data assets), curation (structuring, labeling, normalizing, and documenting the data), and eval creation (building test sets and benchmarks for model evaluation). The GitHub repository linked from the company profile (github.com/alunalabs) would provide technical implementation details but was not crawled.

## Key Wedge and Differentiation

The key wedge is domain-specific curation expertise in oncology. Generic data curation platforms (Scale AI, Labelbox, Surge AI) can handle medical data labeling but lack the clinical expertise to ensure labeling accuracy for complex oncology tasks — correctly staging a tumor, identifying specific mutation patterns in pathology slides, or classifying chemotherapy response requires oncology expertise that is not commodity labor. Aluna's positioning as specialists in oncology health AI data, working directly with health organizations, implies a curation process that incorporates clinical expertise rather than crowdsourced annotation.

The eval creation component is potentially more defensible than dataset creation: while datasets can be replicated (any company can hire annotators and label TCGA data), high-quality eval sets that are representative of real clinical distribution, properly blinded, and validated against clinical outcomes are harder to replicate and become foundational infrastructure for the field.

## Customer Profile

The primary customer is AI companies developing health AI models — specifically companies building oncology-focused diagnostic, prognostic, or therapeutic AI products. These include both AI startups (Tempus AI, PathAI, Paige.ai, Recursion Pharmaceuticals, Exscientia) and large pharma/tech companies building internal AI teams (Genentech/Roche AI, AstraZeneca AI, Google Health, Microsoft Research). The buyer is typically the VP of AI/Data Science or the Head of Data Engineering. The evaluation of a data vendor in this context involves technical assessment of data quality, regulatory review of data provenance and de-identification protocols, and pricing negotiation. The company is a 3-person team founded in 2024 — at this stage, customers are likely design partners rather than formal commercial contracts.

## Business Model and Pricing

Business model and pricing are not publicly detailed. Plausible models include: project-based fees for custom dataset curation engagements, subscription or license fees for access to canonical curated datasets, and data licensing fees for ongoing eval access (inference). Given the described activity of working with health organizations to build curated datasets, a professional services or project-based model is the most likely near-term revenue structure. Over time, the goal is likely to transition from custom curation projects to recurring license revenue from canonical datasets that can be sold to multiple AI companies, improving margin and scalability.

## Competitive Landscape

The biomedical AI data space has a range of players. Large general-purpose data labeling platforms (Scale AI, Labelbox) have entered healthcare but are not specialized in clinical expertise. Veracyte, Flatiron Health, and other health data companies provide clinical data but for different use cases (clinical analytics, not AI training). Specialized medical AI data companies include Definitive Healthcare (administrative data), Datavant (patient data linking), and Truveta (EHR data aggregation) — but these are typically data aggregators, not curation specialists. In the oncology-specific space, Foundation Medicine and Tempus have built proprietary genomic and clinical databases but primarily for their own diagnostic products. A specialized curation and eval company serving third-party AI developers is a relatively uncrowded position.

## Expansion Path

The natural expansion from oncology data is to adjacent medical specialties with high AI development activity: radiology, pathology, cardiology, and genomics. The eval creation business has natural expansion into the emerging regulatory framework for AI/ML-based medical devices — as the FDA requires more rigorous pre-market validation data, Aluna's curated eval sets could become regulatory-grade validation datasets, a highly valuable and defensible product. A second expansion is geographic: clinical data from non-US patient populations is valuable for training AI models that need to generalize globally, and Aluna's work with health organizations could expand to European cancer centers and Asian health systems.

## What Is Missing from Public Data

This is a very early-stage company with minimal public information. Critical missing data: what does "curated" actually mean in Aluna's process — what is the annotation methodology, who are the clinical experts involved, and what quality control processes exist? How many health organization partners are currently active? What is the data provenance and de-identification methodology, and has it been reviewed by privacy counsel? The pivot from "Fortress" (isolated customer database management) to biomedical data curation is unexplained — what was the Fortress product, why was it abandoned, and what skills or relationships transferred to the current direction? Revenue and customer count are unknown.

## Founder Interview Questions

1. Your prior YC launch was "Fortress — Manage isolated customer databases in your own cloud." What was that product, why did you pivot, and what from that experience informed Aluna?
2. You describe working with health organizations to build curated datasets. What does a specific engagement look like — which organizations have you worked with, what data did you curate, and what was the output?
3. Oncology AI data is your initial focus. What makes oncology specifically the right entry point — is it the highest willingness-to-pay among AI developers, the most accessible data, or regulatory clarity?
4. Data curation for medical AI requires clinical expertise. How do you ensure labeling accuracy for complex oncology tasks? Who are the clinical experts in your curation process?
5. The FDA is developing frameworks for AI/ML-based SaMD validation data. Are you building toward regulatory-grade eval sets, and have you had any conversations with FDA or with companies preparing regulatory submissions?
6. Scale AI has a healthcare data practice. Labelbox has medical image annotation. How do you differentiate from general-purpose annotation platforms that are entering healthcare?
7. Your GitHub profile is linked. Can you walk through what is open-sourced, and how does open-sourcing affect your data IP strategy?
8. What is your current revenue or ARR — are you doing paid engagements with health AI companies, or still in the design partner/pre-commercial phase?
9. De-identification of patient data is a significant regulatory and legal challenge. What de-identification methodology do you use, and have you had your process reviewed by privacy counsel?
10. With a team of 3, what are the most critical bottlenecks you are facing — technical, commercial, or regulatory?
