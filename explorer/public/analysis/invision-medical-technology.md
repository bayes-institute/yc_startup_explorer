# Investment Memo: InVision Medical Technology

**Batch:** Summer 2022 (S22)
**Stage:** Series A / Growth
**Location:** San Francisco, CA
**Team Size:** 2
**Website:** http://invisionmedtech.com
**Analyst:** Internal | Date: August 2026

---

## 1. Executive Summary

InVision Medical Technology is building an AI-powered echocardiography analysis platform with a validated, multi-product portfolio of FDA-cleared cardiovascular diagnostics. The company's research lineage traces to EchoNet-Dynamic (Nature, 2020), the foundational deep learning echocardiography model from Stanford. Its lead product, Precision LVEF, is the only AI-echo product to have undergone a blinded, randomized prospective clinical trial -- published in Nature (2023) -- with results demonstrating superior performance to standard sonographer assessment. A second cleared product, Precision Cardiac Amyloid, carries an established reimbursement pathway (CPT code 0932T, effective January 2025), was developed with AstraZeneca support, and received FDA Breakthrough Device Designation. The pipeline includes three additional indications in active development (cirrhosis screening, valve disease, structured reporting). The founding team is a rare physician-scientist pairing: David Ouyang (cardiologist at Cedars-Sinai, Stanford-trained) and Bryan He (Stanford CS PhD, Caltech BS). The company is exceptionally small for its stage (2 people), suggesting a capital-efficient research-to-commercialization model that warrants scrutiny on scale-up capacity. Conviction: high on scientific and product quality; contingent on commercial execution capacity.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2022 |
| Batch | YC Summer 2022 (S22) |
| Sector | Health Tech, AI, Medical Diagnostics, Cardiology |
| Team | 2 (San Francisco, CA) |
| Key Products | Precision LVEF, Precision Cardiac Amyloid, Precision Cirrhosis, Precision Reporting, Pipeline: Valve Disease |
| Revenue Stage | Commercial (FDA-cleared products with reimbursement) |
| Regulatory Status | FDA 510(k) cleared (LVEF, Cardiac Amyloid); Breakthrough Device Designation |

InVision builds AI software that integrates into existing echocardiography laboratory workflows to automate interpretation, surface missed diagnoses, and improve clinical precision. Products integrate via DICOM post-processing -- no new hardware, no scanner replacement, no workflow disruption.

---

## 3. Problem

Cardiac disease is the leading cause of death globally. Echocardiography (cardiac ultrasound) is the primary non-invasive imaging tool for diagnosing and monitoring heart disease -- with approximately 30 million transthoracic echocardiograms performed annually in the US alone.

Despite this volume, echocardiography diagnosis has three structural problems that InVision targets:

**Variability in interpretation:** LVEF (left ventricular ejection fraction) is the most important metric derived from an echocardiogram -- it determines heart failure classification, medication thresholds, and device implantation decisions. Yet LVEF measurement varies significantly between readers. The InVision randomized trial (Nature 2023) showed that cardiologists made substantially fewer corrections to AI-generated LVEF assessments (16.8%) than to sonographer-generated assessments (27.2%).

**Missed rare but treatable diseases:** Cardiac amyloidosis is systematically underdiagnosed because its echocardiographic features overlap with other causes of heart failure. Yet disease-modifying therapies now exist (tafamidis), meaning missed diagnosis has direct treatment consequences. Similarly, valvular heart disease is commonly under-detected in routine echo reads.

**Throughput and time constraints:** Echo labs process high volumes of studies under time pressure. AI enables systematic screening of entire echo volumes for low-prevalence, high-consequence conditions like cardiac amyloid -- a capability that is structurally impossible to achieve through traditional reading.

---

## 4. Solution

InVision's platform consists of a growing portfolio of FDA-cleared and pipeline AI products, all deployed as DICOM-native post-processing software:

**Precision LVEF (FDA 510(k) Cleared)**
- Automated measurement of left ventricular ejection fraction from standard echocardiographic DICOM videos
- Trained on more echocardiographic videos than any other FDA-cleared echo AI model
- Validated in a blinded, randomized prospective clinical trial (3,495 echocardiograms) -- the only AI-echo product with this level of evidence
- Mean absolute error 4.1% in external validation
- PACS-compatible, Epic-compatible, no hardware change required

**Precision Cardiac Amyloid (FDA 510(k) Cleared + Breakthrough Device Designation)**
- AI screening for cardiac amyloidosis from standard TTE studies (A4C + PLAX views)
- Multi-view integration for holistic assessment -- not a single-view algorithm
- JAMA Cardiology publication (2022); FDA Breakthrough Device Designation; FDA TAP enrollment
- CPT Category III code 0932T effective January 1, 2025 -- active reimbursement pathway
- Developed with support from Alexion/AstraZeneca Rare Disease

**Precision Cirrhosis:** Opportunistic liver disease screening from the subcostal echocardiographic view -- a view already obtained in routine cardiac echo. Expands the value of a single exam to screen for a second organ system.

**Precision Reporting:** Automated structured echo reports powered by two foundation models. Addresses the documentation burden in echo labs.

**Pipeline: Valve Disease:**
- Mitral regurgitation: Circulation (2024), validated on 58,614 studies (Cedars-Sinai + Stanford)
- Tricuspid regurgitation: JAMA Cardiology (2025), 47,312 studies, AUC 0.956 for severe TR detection
- Aortic valve: in active development

The DICOM-native, PACS-compatible deployment is critical: InVision products can be deployed by a health system IT team without new hardware procurement, scanner vendor negotiation, or workflow redesign.

---

## 5. Market Size

**TAM:** The global cardiac AI software market is estimated at $1-3B today, growing rapidly as FDA clearance activity accelerates. The broader medical imaging AI market is $15-25B.

**Addressable echo lab market:** Approximately 5,000 echo labs in the US perform the majority of the 30M annual echocardiograms. At $50-150 per LVEF analysis across the install base, the US market for LVEF automation alone is $500M-2B annually.

**Cardiac Amyloid screening opportunity:** Cardiac amyloidosis is estimated to affect 10-15% of patients with heart failure with preserved ejection fraction (HFpEF) -- a massive underdiagnosed population. As treatment options expand, the screening market expands proportionally. The Alexion/AstraZeneca partnership signals pharma interest in using Precision Cardiac Amyloid as a screening tool to identify patients for ATTR therapies.

**Pharma partnership revenue:** Pharma companies with ATTR therapies (AstraZeneca, Pfizer, Alnylam) have strong commercial incentives to fund AI cardiac amyloid screening, creating a potential pharma services revenue stream.

---

## 6. Business Model

- **Per-analysis / per-study pricing:** Each echo study processed generates a transaction
- **Subscription / enterprise licensing:** Per-echo-lab or per-health-system annual contracts with volume commitments
- **Reimbursement integration:** CPT 0932T for cardiac amyloid allows billing to payers -- transformative for provider adoption
- **Pharma partnerships:** AstraZeneca development partnership sets precedent for pharma-funded product development and potential commercial co-promotion

The CPT 0932T reimbursement for cardiac amyloid is a material commercial event. When providers can bill insurance for AI-assisted cardiac amyloid screening, the procurement conversation shifts from discretionary budget to reimbursement workflow -- a fundamentally easier sell.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. InVision |
|---|---|---|
| Caption Health (GE) | AI-guided echo acquisition | Different workflow stage; acquisition not analysis |
| Ultromics (EchoGo) | Echo AI analysis platform (UK-based) | Less rigorous clinical trial evidence; narrower portfolio |
| DiA Imaging Analysis | Echo measurement automation | Weaker research foundation and regulatory history |
| Heartflow | CT-based coronary AI | Different modality; not echo |

InVision's competitive differentiation rests on evidence quality and research depth:
- **Strongest clinical trial evidence** in echo AI: prospective, blinded, randomized RCT published in Nature
- **Most training data** for a cleared echo AI model
- **Multiple cleared products** from a single platform: no competitor has cleared both LVEF and cardiac amyloid products
- **Research pedigree**: Nature, Nature Medicine, Lancet Digital Health, JAMA Cardiology, Circulation publications

The primary competitive threat is GE Healthcare (post-Caption Health acquisition) and Philips, which have deep echo hardware relationships and could bundle AI software with scanner sales. However, InVision's DICOM-native, scanner-agnostic approach means it works across all scanner brands.

---

## 8. Team Assessment

**David Ouyang, MD -- Founder**

Ouyang is a practicing cardiologist at Cedars-Sinai Medical Center with clinical training from Stanford (internal medicine residency + cardiology fellowship) and UCSF (MD):
- Active clinician who understands the echo lab workflow from daily practice
- Senior author on the foundational echocardiography AI papers (EchoNet-Dynamic, Nature 2020)
- Principal investigator on the blinded randomized clinical trial (Nature 2023)
- Presented as a Late Breaking Clinical Trial at the European Society of Cardiology
- Deep relationships within cardiology and echo lab communities

Ouyang represents the gold standard of physician-founder: someone who built the research that became the product, maintains clinical credibility, and can open doors at major health systems from a peer relationship.

**Bryan He -- Founder**

He is a Stanford PhD in Computer Science (2022) with a BS from Caltech (2015). His doctoral work at Stanford was directly in the AI-for-echocardiography domain that became InVision's foundation. He brings the deep ML engineering capability required to build and scale production medical imaging models.

**Assessment:** The two-person team is the most technically capable founding pair for this specific problem. The risk is not technical capability; it is commercial execution capacity for a two-person team at a stage where enterprise health system sales, regulatory affairs, and clinical implementation require significant bandwidth.

---

## 9. Traction & Go-to-Market

**Clinical evidence (exceptional):**
- Nature (2020): EchoNet-Dynamic foundational paper
- Nature Medicine (2021), Lancet Digital Health (2021): additional clinical AI work
- JAMA Cardiology (2022): cardiac amyloid paper
- Nature (2023): blinded randomized controlled trial for LVEF
- Circulation (2024): mitral regurgitation detection
- JAMA Cardiology (2025): tricuspid regurgitation detection

**Regulatory traction:**
- FDA 510(k) cleared: Precision LVEF
- FDA 510(k) cleared: Precision Cardiac Amyloid
- FDA Breakthrough Device Designation: Precision Cardiac Amyloid (granted)
- FDA TAP program enrollment: Precision Cardiac Amyloid

**Commercial traction:** Limited disclosed information. Team size of 2 raises questions about commercial scale.

**GTM approach:** Academic medical center partnerships (Cedars-Sinai is the development site); clinical evidence-led sales (published RCT in Nature is a credible opening for C-suite health system conversations); DICOM post-processing deployment (IT-friendly); pharma partnership (AstraZeneca) as potential distribution channel for cardiac amyloid.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Two-person team cannot execute enterprise health system sales | High | Must raise and hire: clinical sales reps, regulatory affairs, customer success |
| Long enterprise sales cycles in health systems | High | DICOM-native reduces IT friction; reimbursement reduces budget friction |
| GE/Philips/Siemens bundle AI with hardware | Medium | DICOM-agnostic approach works across scanner brands; evidence depth is the moat |
| Reimbursement expansion uncertainty | Medium | CPT 0932T exists for cardiac amyloid; LVEF reimbursement pathway needed |
| Commercial scale from academic roots | High | Transition from research to commercial sales is a known challenge for physician-founder companies |

---

## 11. Investment Thesis & Recommendation

**Thesis:** InVision Medical Technology has built the most evidence-backed AI echocardiography platform in existence. The combination of a blinded RCT (Nature 2023), multiple FDA clearances, an active reimbursement pathway (CPT 0932T), and a pharma partnership (AstraZeneca) is extraordinary for a two-person company. The founding team built the research that became the product -- a lineage of scientific credibility that matters enormously in cardiac imaging AI, where hospital system procurement decisions are made by cardiologists who read Nature, JAMA Cardiology, and Circulation.

The platform approach -- multiple cleared products from a single DICOM-native deployment -- creates compounding commercial value per health system customer as additional indications clear.

**Recommendation:** Strong positive, conditional on understanding the commercial plan. Diligence priorities: (1) current revenue and health system customer count; (2) hiring plan for commercial team; (3) reimbursement status for LVEF; (4) timeline and cost structure for valve disease pipeline clearances; (5) AstraZeneca partnership scope.

**Key upside scenario:** CPT code established for LVEF (following the amyloid precedent), mass deployment at health systems via DICOM post-processing, and pharma co-promotion deals for cardiac amyloid screening -- a path to $100M+ ARR within 5-7 years.

---

## Founder Questions

1. You have two FDA-cleared products and a validated reimbursement pathway for cardiac amyloid. What does your current commercial footprint look like -- how many health systems are using Precision LVEF or Precision Cardiac Amyloid, and what is your current ARR?

2. You are a two-person founding team at the commercialization stage of a medical software business. What is your hiring plan, and which roles are you filling first -- enterprise sales, clinical implementation, regulatory affairs, or something else?

3. CPT 0932T for cardiac amyloid is a major milestone. What is the near-term payer coverage situation -- which insurance plans are reimbursing under this code, and what is the typical reimbursement rate? Is there a parallel CPT pathway being developed for LVEF?

4. The AstraZeneca partnership supported Precision Cardiac Amyloid development. What is the scope of that relationship today -- development partnership, co-promotion agreement, or broader? Are there other pharma companies with ATTR therapies (Pfizer with tafamidis, Alnylam) that you are in discussions with?

5. GE Healthcare acquired Caption Health and Philips has its own echo AI efforts. How do you position against hardware-bundled competitors when selling to health systems that may already have GE or Philips scanners?

6. Your valve disease pipeline (mitral, tricuspid, aortic) has published research at Circulation (2024) and JAMA Cardiology (2025). What is the regulatory strategy and timeline for clearing these products?

7. The blinded randomized clinical trial (Nature 2023) showed AI outperforming sonographer assessments. How are you using this evidence in enterprise sales conversations -- is it the key decision driver for cardiology procurement champions?

8. Cedars-Sinai is presumably a key clinical partner. What is your strategy for expanding beyond academic medical centers to community hospitals and outpatient echo labs, which represent the majority of echo volume?

9. Precision Cirrhosis screens for liver disease from the subcostal echo view -- a very different clinical domain from cardiology. Is this a validated product, and what is the go-to-market strategy? Does it sell to the same echo lab buyer?

10. Given the strength of your scientific foundation, have you received acquisition interest from imaging AI companies, cardiology platforms, or pharma? How do you think about the independent path versus an earlier strategic exit, particularly as the valve disease pipeline approaches clearance?
