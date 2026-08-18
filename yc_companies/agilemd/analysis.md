# AgileMD — VC Analyst Investment Memo

**YC Batch:** S11 | **Location:** San Francisco, CA | **Category:** Healthcare / Clinical Decision Support
**Team:** 2 founders (19 employees) | **Founded:** 2011 | **Website:** https://agilemd.com/
**Data Confidence:** Low — Limited website content crawled; AgileMD is a 15-year-old company with substantial public presence but limited crawled data in this dataset

---

## Industry Reality and Underlying Pain

Clinical decision support is one of the most impactful and most difficult technology problems in healthcare. Physicians and nurses at the bedside make thousands of clinical decisions per shift — medication dosages, diagnostic interpretations, treatment protocols, deterioration assessments — under time pressure, with cognitive load, and with access to patient data scattered across disparate systems. The cost of a wrong decision ranges from unnecessary treatment to patient death. The volume of medical knowledge that clinicians are expected to apply in real time has grown beyond what any individual can retain, while the training period for physicians and nurses has not grown proportionally.

The specific problem AgileMD addresses has two components. First, clinical pathways and protocols: standardized, evidence-based decision trees for common clinical scenarios (sepsis management, chest pain evaluation, stroke protocol) that represent the current standard of care. These exist as documents in hospital policy systems but are difficult to access quickly at the point of care and quickly become outdated. Second, deterioration prediction: using patient vital signs and lab values to identify patients who are at elevated risk of deterioration before it happens, allowing earlier intervention. This is where the "eCART" (electronic Cardiac Arrest Risk Triage) product fits — a validated scoring system based on 13+ years of research that predicts clinical deterioration with documented accuracy.

The YC description notes that AgileMD's clinical tools are used at over 81 hospitals by over 65,000 healthcare providers. The website description claims deployment at more than 200 US hospitals, suggesting substantial growth since the YC profile was last updated.

## Why This Problem Deserves a Company Now

AgileMD was founded in 2011 — it predates the current AI wave by over a decade. The founding thesis was that hospitals needed digital clinical pathways and real-time deterioration prediction, and the enabling technology was cloud-based software and EHR integration rather than AI per se. The timing was driven by the HITECH Act (2009), which created financial incentives for EHR adoption and established the electronic health record as the foundational data layer that clinical decision support tools could build on.

Over the subsequent 15 years, AgileMD has evolved with the technology. The eCART deterioration scoring system represents a machine learning approach applied to clinical deterioration prediction — using validated research to build a model that generates real-time risk scores from structured patient data. The longevity of the company (15 years, 200+ hospital deployments) suggests the core product has achieved genuine clinical utility and the sales and implementation model has matured.

## What Customers Did Before

Before AgileMD and similar clinical decision support tools, hospitals managed clinical protocols through paper-based pathways printed and laminated in nursing units, through MDcalc and similar web tools that required navigating to a website mid-patient-encounter, and through periodic in-service training that was poorly retained under clinical pressure. Deterioration prediction was done through periodic nursing assessments using validated tools like the Modified Early Warning Score (MEWS), which required manual calculation and relied on nurse judgment for when to calculate.

The inadequacy of these approaches is well-documented: sentinel events (unexpected deaths, codes requiring emergency resuscitation) frequently involve a period of clinical deterioration that was either not recognized or recognized too late. The research basis for AgileMD's eCART system — "backed by more than 13 years of research" per the website — includes published validation studies demonstrating that automated deterioration scoring outperforms nurse-initiated MEWS assessments in identifying high-risk patients before deterioration.

## Product Mechanics

Based on the crawled website description, AgileMD has two primary product lines that work together within the EHR workflow.

The clinical pathways product provides digital, evidence-based decision support tools — protocols, order sets, and decision trees — embedded directly in the EHR workflow. Rather than requiring clinicians to navigate to a separate system, AgileMD's pathways appear within the clinical documentation and ordering screens of the EHR. The integration with EHR workflows is the critical technical component: a clinical tool that requires switching to a separate application has limited adoption because it adds cognitive load at exactly the moment clinicians are most pressed.

The eCART deterioration prediction system uses real-time patient data from the EHR — vital signs, lab values, nursing assessments — to generate continuous risk scores indicating which patients are at elevated risk of deterioration in the next several hours. This score is surfaced to the care team through alerts within the EHR workflow. The clinical utility depends on the accuracy of the algorithm (validated sensitivity and specificity), the signal-to-noise ratio of the alerting (avoiding alert fatigue), and the actionability of the alert (clear escalation pathways when the score triggers).

Pricing is not publicly disclosed, but hospital software of this type is typically annual enterprise contracts priced per bed or per licensed clinician, in the range of $50-500K/year depending on hospital size and product scope.

## Key Wedge and Differentiation

AgileMD's primary differentiation is the depth of clinical validation behind the eCART system. Thirteen-plus years of research and published peer-reviewed studies provide a clinical evidence base that newer competitors cannot easily replicate. Hospital purchasing committees evaluating clinical decision support tools require evidence of clinical validity, and AgileMD's published research provides it.

The EHR integration depth is a secondary differentiation. Clinical tools that work within the EHR workflow rather than requiring a separate application have meaningfully higher adoption rates among clinicians. Building and maintaining these integrations across the major EHR platforms (Epic, Cerner/Oracle Health, Meditech) is technically complex and expensive — it represents a real barrier to entry for new competitors.

## Customer Profile

The buyer at hospitals is the Chief Medical Officer, Chief Nursing Officer, or VP of Quality and Patient Safety. These individuals are responsible for clinical quality metrics including hospital-acquired conditions, unexpected deaths, and readmission rates — all of which are affected by clinical decision support. The economic buyer for larger deals is also the CFO, as deterioration prediction has a direct ROI argument: earlier intervention prevents expensive ICU transfers and reduces length of stay.

The user is the bedside clinician — physician, nurse, or advanced practice provider — who receives alerts and accesses clinical pathways during patient care. User adoption requires that the tool integrates into existing EHR workflows with minimal additional clicks, provides high-quality recommendations with low false positive rates, and is trusted by clinical leadership.

## Business Model and Pricing

The model is annual enterprise SaaS contracts with hospital systems. Pricing is inferred to be per-bed or per-clinician annually. Given 200+ hospital deployments and a team of 19, AgileMD is likely in the $5-20M ARR range, though this is a rough inference. The business has been operating for 15 years without an obvious large funding event visible in public sources, suggesting either bootstrapped or modest venture funding with strong revenue retention.

## Competitive Landscape

The clinical deterioration monitoring space has become competitive. Epic's own early warning system (integrated into Epic EHR), Sepsis and deterioration tools from Oracle Health (formerly Cerner), Siren Healthcare (AI-powered early warning), Mednax, and various academic medical center-developed tools all compete with eCART. The major EHR vendors building their own deterioration prediction capabilities are the most significant competitive threat, as they can offer tighter integration and a lower additional procurement hurdle.

On the clinical pathways side, Wolters Kluwer's UpToDate and similar knowledge base tools are the incumbent clinical reference standard, though they do not integrate as directly into EHR workflows in the same way.

## Expansion Path

The logical expansion from the current position is to deepen the AI capabilities in the existing products — moving from rule-based and regression-model-based scoring to deep learning approaches that can identify patterns not captured in traditional early warning scores. Additionally, expanding the clinical pathway library from acute deterioration to chronic disease management, post-discharge care coordination, and ambulatory clinical decision support would broaden the addressable market beyond inpatient hospital settings.

## What Is Missing from Public Data

The crawled website content is minimal, providing limited product detail. Revenue metrics, customer count validation, and competitive win/loss data are not available. The specific EHR platforms AgileMD integrates with and the depth of those integrations are not described. The founding team background beyond the CEO (Borna Safabakhsh, MBA from Chicago Booth) is not detailed in the available data. Recent funding history is not visible.

## Founder Interview Questions

1. What is your current ARR and net revenue retention rate across your 200+ hospital deployments?
2. The major EHR vendors (Epic, Oracle Health) are adding native deterioration prediction features — how do you compete when a hospital already uses Epic's built-in early warning system?
3. How do you maintain clinical evidence advantage? Is the eCART research program ongoing, and are you publishing new validation studies on current data?
4. What is the average sales cycle length for a new hospital system, and who is the primary champion in the procurement process?
5. With 15 years of operation, what has the customer retention rate looked like historically — do hospitals tend to keep AgileMD for many years or churn after 2-3 years?
6. How are you incorporating more advanced AI/ML methods into the eCART system, and are you exploring foundation models or LLMs for any clinical decision support use cases?
7. What is the gross margin profile of the business — how much of revenue is recurring SaaS versus implementation and services?
8. The team size is 19 for a company with 200+ hospital deployments — how do you manage that customer base, and what does the implementation and support model look like?
9. What are the regulatory considerations for your products — are they FDA-regulated as software as a medical device (SaMD), and how does that affect your product development and market access?
10. What would it take to expand internationally, and is that part of the growth plan?
