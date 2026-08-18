# Andy AI -- VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** AI, SaaS, Health Tech, B2B
**Team:** 5 | **Founded:** 2023 | **Website:** https://with-andy.com
**Data Confidence:** High -- website fully crawled with detailed product pages for scribing, QA, and coding modules

---

## Industry Reality and Underlying Pain

Home health is the fastest-growing segment of healthcare, with the US market projected to double from approximately $125 billion today to $251 billion by 2031. The workforce serving this market -- registered nurses, physical therapists, occupational therapists, and home health aides making in-home visits -- faces an extreme documentation burden that is structurally different from inpatient nursing.

A home health nurse making 5-6 patient visits per day must complete an OASIS (Outcome and Assessment Information Set) for each visit -- a 100+ item standardized assessment that drives PDGM (Patient-Driven Groupings Model) reimbursement. Each OASIS takes 45-60 minutes to complete manually, meaning a nurse who finishes her last patient visit at 4pm may spend her evenings until 8-10pm completing documentation. Industry data suggests clinical documentation consumes 30-50% of total nursing time in home health. This documentation burden is the primary driver of burnout and turnover in a field already experiencing severe labor shortages.

The problem compounds at the agency level. Incomplete or delayed OASIS submissions cause billing delays -- agencies cannot bill Medicare until the OASIS is submitted and approved. Documentation quality issues trigger QA review cycles, adding cost and delay. And the complexity of PDGM coding (which determines the payment rate for each 30-day episode) means that errors in documentation translate directly to revenue loss -- a common estimate is that agencies leave 5-15% of potential revenue on the table due to undercoding.

## Why This Problem Deserves a Company Now

The enabling conditions are the combination of ambient AI transcription maturity and the specific regulatory structure of home health. Clinical ambient scribing (AI listening during a patient encounter and drafting the note automatically) became commercially viable in 2022-2023 with improvements in speech recognition and medical language models. The hospital-setting ambient scribing market (Nuance DAX, Suki, Nabla, Abridge) has been growing rapidly, but home health has specific requirements that generic scribing tools do not address: the OASIS structure, the PDGM coding logic, the offline/rural environment (no internet during visits), and the physical nature of the home visit (background noise, patient family present, multiple speakers).

Andy was founded in early 2023 (W24 batch) and has been building specifically for these home health requirements. The founders have relevant credentials: Tiantian Zha was a PM at Google and Verily (Google Life Sciences), where she worked on Project Debug (AI and robotics for disease elimination), giving her both product and healthcare AI experience. Max (CTO) was a staff engineer on the health team at Apple, giving him clinical data engineering depth.

## What Customers Did Before

Before Andy, home health nurses used several imperfect approaches. Paper-based documentation during the visit and later transcription into the EMR was common but created double-documentation burden. Direct EMR entry on tablets or laptops during the visit was faster but disrupted patient interaction -- nurses looking at screens rather than patients. Some agencies used transcription services (nurses dictated after the visit), which required additional review time and cost per note. QA was done by separate QA nurses reviewing completed charts, a costly step that added 1-2 business days before submission.

The pre-Andy workflow for PDGM coding required either a dedicated coder (expensive, creates a billing backlog) or self-coding by the nurse (error-prone, requires training). Most mid-size agencies had a hybrid: nurses self-coded, then a coder reviewed and corrected before submission. The total cost: 30-45 minutes per OASIS for documentation, additional QA cost per chart, and billing backlog averaging weeks.

## Product Mechanics

Andy is a mobile app working in three integrated modules. First, ambient scribing: the nurse opens Andy at the start of the visit, taps twice to begin recording, and then conducts the visit normally. Andy listens in the background, filters background noise, separates speaker voices, works in 40+ languages, and operates 100% offline (critical for rural visits). After the visit, Andy has drafted the full chart: assessment narrative, wound documentation, medication list, OASIS items, and vital signs. The nurse reviews on the phone and approves, then the note syncs to the EMR.

Second, built-in QA: Andy reads the entire H&P, keeps medication lists clean, resolves inconsistencies across documentation, and helps every clinician document at survey-ready quality on the first submission. This replaces or augments the separate QA nurse step. Third, PDGM coding: accurate coding with clinician confirmation in the app, with episodes that bill in a day instead of sitting in a backlog for weeks. The product claims: 7% case-mix increase for agencies using Andy, export in under 5 days, and up to 20 hours returned per week to clinicians.

## Key Wedge and Differentiation

The key wedge is the vertical integration of scribing plus QA plus coding in a single mobile app designed specifically for home health. Competitors in clinical ambient scribing (Nuance DAX, Suki, Nabla) serve the inpatient and clinic setting -- they do not understand OASIS structure, PDGM coding logic, or the home visit environment (offline-first, background noise, multi-speaker). The QA integration is particularly important: most scribing tools produce a draft requiring separate QA review. Andy internalizes the QA step, meaning the first submission is already review-quality.

The combination of clinician benefit (20 hours per week back) and agency financial benefit (7% case-mix increase, billing in under 5 days) creates a dual ROI story that works for both the nurse and the administrator. This is rare in clinical tools where user and economic buyer are typically misaligned.

## Customer Profile

The buyer is the agency owner, administrator, or VP of clinical operations at a home health agency. The user is the field nurse, physical therapist, or occupational therapist making in-home visits. Target customers range from small independent agencies (10-50 clinicians) to regional chains (100-500 clinicians). Very large chains (LHC Group, Amedisys, Encompass) have existing technology infrastructure and longer procurement cycles. The evaluation involves a pilot measuring documentation time, OASIS quality scores, and billing cycle time.

## Business Model and Pricing

The YC description states Andy costs "less than agencies typically pay for QA and coding alone." This suggests pricing tied to the cost of services being replaced. A mid-size agency spending $150,000-$250,000 annually on QA nurses and PDGM coding could justify a significant SaaS fee. Specific pricing is not disclosed on the website. The model is likely per-seat or per-episode subscription charged to the agency (inferred).

## Competitive Landscape

Clinical ambient scribing competitors include Nuance DAX (Microsoft), Suki AI, Nabla, and Abridge -- all targeting the clinic and hospital setting, not home health OASIS and PDGM requirements. In the home health technology space, WellSky (formerly Kinnser), MatrixCare, and Homecare Homebase are EMR platforms with some documentation tools but not AI scribing. No well-funded AI scribing company has specifically targeted home health as its primary market, which is Andy opportunity.

## Expansion Path

From home health, the natural extension is to other community-based care settings: hospice, private duty nursing, pediatric home care, and home infusion therapy. Each has documentation burden similar to home health with different regulatory frameworks but the same general visit-documentation-billing workflow. A longer-term expansion is to the broader post-acute care continuum: skilled nursing facilities, long-term care, and outpatient rehabilitation.

## What Is Missing from Public Data

Specific pricing tiers are not disclosed. Customer count and revenue are not publicly available. The specific EMR integrations are mentioned generally but not enumerated. OASIS scribing accuracy versus human-generated notes is not benchmarked publicly. The CTO (Max) last name is not given in the YC profile.

## Founder Interview Questions

1. What is the current pricing model -- per seat, per OASIS episode, or flat monthly fee per agency? What is the typical ACV for a mid-size home health agency?

2. The YC description says Andy saves $8 billion per year across the home health industry. How is this figure calculated?

3. You claim a 7% case-mix increase for agencies using Andy. Is this validated across multiple customers, and what specifically causes the increase?

4. Which EMR systems does Andy currently integrate with? What does the sync process look like technically?

5. The offline-first requirement for rural visits is prominent. How does Andy handle the transition from offline to online for syncing?

6. What is the typical sales cycle length from first demo to signed contract, and who is the decision-maker at a typical agency?

7. Do you have named reference customers willing to speak to their results?

8. Have any hospital-focused ambient scribing companies (Nuance, Suki) attempted to extend into home health? How would Andy defend against them if they did?

9. HIPAA compliance for in-home recording is sensitive -- patients may not expect to be recorded. What is the patient consent workflow?

10. What percentage of OASIS items does a nurse typically need to correct before approving the Andy-drafted submission?
