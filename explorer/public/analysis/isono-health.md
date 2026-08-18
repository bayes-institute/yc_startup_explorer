# iSono Health — VC Investment Memo

**Batch:** W16 | **Stage:** Growth (Founded 2016, ~10 years in market) | **Team:** 9 | **Location:** San Francisco, CA
**Tagline:** AI-powered platform for Accessible and Personalized Breast Health

---

## 1. Industry Reality and Underlying Pain

Breast cancer is the most commonly diagnosed cancer in women globally and the second leading cause of cancer death in women in the United States. The clinical reality is that early detection is the single most powerful lever available — five-year survival rates drop from 99% for localized disease to 27% for distant-stage disease. The screening system that exists to enable early detection has significant structural gaps.

Mammography is the clinical gold standard but carries meaningful limitations. It delivers ionizing radiation, requires dedicated imaging facilities with expensive equipment, requires a trained radiology technician to operate and a radiologist to interpret, and has well-documented sensitivity limitations in women with dense breast tissue — which applies to approximately 40% of women in the United States. Dense breast tissue both increases cancer risk and directly degrades mammogram image quality, creating the worst-outcome combination. Annual mammograms are the guideline recommendation for women over 40, but compliance is imperfect and access is uneven across geographies, socioeconomic groups, and healthcare systems.

Ultrasound is frequently used as an adjunct to mammography, particularly for women with dense breasts or suspicious findings, but conventional ultrasound is heavily operator-dependent. A skilled sonographer using a handheld transducer can produce high-quality breast images; an unskilled operator in a resource-limited clinic produces images with significantly lower diagnostic value. This operator-dependence makes conventional ultrasound difficult to scale.

MRI offers the highest sensitivity but is expensive ($1,000-$3,000 per scan), time-consuming, and requires contrast agents with their own risk profile. It is reserved for high-risk patients.

The gap iSono Health is targeting is real: a large population of women who need supplemental screening (dense breast tissue, moderate risk), who lack convenient access to high-quality radiology facilities, or who would benefit from continuous monitoring rather than annual point-in-time checks. That gap has not been filled by conventional technology.

---

## 2. Why This Problem Deserves a Company Now

Several technology developments made iSono Health's approach plausible around 2016 and more viable each subsequent year:

**MEMS ultrasound transducer miniaturization.** Capacitive micromachined ultrasound transducers (CMUT) and piezoelectric MEMS technology have enabled ultrasound arrays that are dramatically smaller and cheaper than conventional piezoelectric transducers. This is the enabling technology for a compact, wearable or handheld 3D ultrasound scanner.

**Smartphone compute and connectivity.** In 2016, a smartphone had sufficient compute for real-time display of ultrasound images and sufficient connectivity to upload 3D volumetric data to the cloud for AI processing. This eliminated the need for a dedicated computing workstation attached to the scanner.

**Cloud-based AI for medical imaging.** Deep learning demonstrated state-of-the-art performance on radiological image interpretation beginning around 2016-2017. Training a convolutional neural network on large breast ultrasound datasets to identify suspicious masses became feasible at commercial scale. The cloud delivery model allows the AI to improve continuously without hardware updates.

**Regulatory environment evolution.** The FDA's Digital Health Center of Excellence and the development of the De Novo pathway and Software as a Medical Device frameworks created a more navigable path for AI-enabled medical devices than existed a decade earlier.

The combination — miniaturized 3D ultrasound capture, smartphone-connected, cloud AI interpretation — made it possible to put a diagnostically useful screening tool in a clinic nurse's hands or eventually a patient's hands without requiring a radiologist to be present.

---

## 3. What Customers Did Before

Women who needed supplemental breast screening had three options:

**Annual mammogram and accept the dense-tissue limitation.** Follow the standard guideline, accept that 40% of women with dense tissue are getting a screening that misses a meaningful fraction of cancers, and wait for an abnormal finding to trigger further investigation. This is the status quo for most women.

**Supplemental ultrasound at a dedicated imaging center.** Schedule a separate appointment at a radiology facility, pay out of pocket (insurance coverage for supplemental screening ultrasound is inconsistent), wait for results, and repeat annually. Accessible primarily to women with geographic proximity to imaging centers and financial resources to pay the uninsured cost.

**Supplemental MRI for high-risk patients.** Available and often covered for BRCA carriers and other high-risk categories, but excessive for the much larger moderate-risk and dense-tissue population.

**No additional screening.** Most women, particularly in underserved communities, rural areas, or lower-income brackets, received no supplemental screening at all. This is the largest segment and the one with the worst outcomes.

iSono Health is targeting the space between annual mammogram and the existing supplemental imaging infrastructure — a product that can be deployed in a primary care clinic, an OB/GYN office, a mobile health van, or eventually the home, without requiring a dedicated radiology facility.

---

## 4. Product Mechanics

The core product is ATUSA (Automated Total Ultrasound Arm), a compact wearable device that performs automated 3D ultrasound scanning of the entire breast volume.

**Hardware:** A compact transducer array configured as a wearable that is fitted around the breast. The device performs automated scanning — moving the transducer through a predetermined path to capture the entire breast volume — in approximately one to two minutes, without requiring a skilled sonographer to manually navigate a handheld probe. The operator requirements are minimal: fit the device, initiate the scan.

**3D volumetric capture:** Conventional ultrasound produces 2D slices; ATUSA captures a complete 3D volume. This is diagnostically superior because it allows the AI and reviewing clinician to examine masses from multiple perspectives and measure them accurately in three dimensions. It also creates a quantitative baseline — the 3D volume from one scan can be compared numerically against a subsequent scan to detect changes.

**Smartphone/tablet connectivity:** The device connects to a smartphone or tablet via the accompanying mobile app, which controls the scan and serves as the user interface.

**Cloud AI processing:** Raw 3D ultrasound data is transferred to a secure cloud where machine learning algorithms process the acoustic data. The AI uses acoustic biomarkers — characteristics of how ultrasound signals reflect through tissue — to identify anomalies that may represent abnormal masses. The cloud platform handles both the computational intensity of processing 3D volumetric data and the regulatory requirement to maintain software version control over the diagnostic AI.

**Output:** Actionable feedback for the clinician and potentially the patient — findings, characterization of identified masses, and a recommendation for follow-up. The AI with actionable feedback positioning suggests the output is not just an image but a structured clinical recommendation.

**Monitoring use case:** The 3D volumetric capture enables monitoring over time — comparing sequential scans to detect changes in identified masses. This is particularly valuable for women with known benign masses (fibroadenomas are common) who need to know whether a mass is stable or growing.

---

## 5. Key Wedge and Differentiation

**Automated scanning eliminates operator dependency.** The central problem with conventional ultrasound for mass deployment is that image quality depends entirely on how well the sonographer moves the probe. ATUSA's automated scanning mechanism captures a standardized 3D volume regardless of operator skill. This is the enabling technical insight: it makes ultrasound reproducible, deployable, and comparable across visits.

**3D volumetric imaging versus 2D slices.** Conventional ultrasound misses masses that lie between 2D scan planes. A full 3D volume eliminates this gap and enables quantitative monitoring that 2D imaging cannot support.

**Point-of-care deployment.** ATUSA can operate in a primary care clinic, an OB/GYN office, a mobile health van, a telehealth context where results are interpreted remotely — anywhere with a smartphone and cloud connectivity. This dramatically expands the addressable clinical footprint compared to fixed-facility ultrasound equipment.

**AI interpretation as the compounding moat.** As iSono Health accumulates more scans, the AI improves. A company with 5-10 years of 3D breast ultrasound data from real clinical deployments is building an asset that competitors cannot replicate quickly. The acoustic biomarker library is potentially the durable competitive moat.

**No radiation.** Meaningful for monitoring use cases where a patient is scanned more frequently than annually. Also removes the radiation exposure concern that creates hesitancy around mammography for some patients.

---

## 6. Customer Profile

**Primary clinical customers:** Women's health clinics, primary care practices, OB/GYN offices, and breast health centers that see women who need supplemental screening but lack an in-house radiology department. Rural and underserved clinic operators for whom referral to an imaging center creates patient loss to follow-up. Mobile health clinics and community health centers.

**Health system customers:** Integrated delivery networks looking to expand breast health screening access across their ambulatory footprint without building dedicated imaging facilities at every site. Telehealth platforms with a women's health focus.

**International markets:** Emerging markets where the existing screening infrastructure is limited. A compact, easy-to-operate device with AI interpretation could expand breast cancer screening in regions of Africa, Southeast Asia, and Latin America where radiology capacity is severely constrained.

**Patient-direct (aspirational):** The description mentions monitoring of breast health at home as a use case. At-home use would require a simpler form factor, a different regulatory pathway (patient-directed versus clinician-directed), and a reimbursement or direct-pay model. This is likely a longer-term expansion opportunity after clinical deployment is established.

---

## 7. Business Model and Pricing

iSono Health has not disclosed specific pricing publicly. Based on the product description and medical device market dynamics, likely models include:

**Capital equipment plus service:** Sell the ATUSA device to clinics (capital equipment purchase or lease) plus a per-scan or subscription fee for the cloud AI platform. This is a common medical device SaaS model and creates recurring revenue once the device is placed.

**Per-scan fees:** Bill per scan processed through the cloud platform, which aligns cost with utilization and reduces the barrier to adoption for clinics.

**Enterprise licensing:** Annual subscription to the cloud platform for healthcare systems that purchase devices for multiple sites.

**Insurance reimbursement dependency:** The commercial viability depends significantly on whether CMS and private insurers reimburse automated 3D breast ultrasound. CPT code coverage for supplemental breast ultrasound exists but coverage for AI-automated interpretation is still evolving. This is the most significant business model risk.

After ten years with nine employees, revenue is likely at a level that supports the team but has not produced hypergrowth. The company appears to be capital-efficient but growth-constrained — the likely bottleneck is FDA clearance timelines, reimbursement coverage, and long healthcare sales cycles, not product-market fit per se.

---

## 8. Competitive Landscape

**Conventional ultrasound OEMs (GE, Philips, Siemens, Samsung):** Offer premium 3D ultrasound systems but at $30,000-$200,000 per unit, requiring trained sonographers, and designed for dedicated imaging suites rather than primary care deployment. The incumbents are not attempting to solve the point-of-care, operator-independent problem.

**iBreastExam (UE LifeSciences):** Handheld device for breast abnormality screening, initially developed for Indian and developing-world markets. Tactile-sensor based rather than ultrasound; serves a similar access mission but different technology and diagnostic capability.

**Volpara Health, Hologic, iCAD:** AI software for mammography image analysis — different modality (X-ray rather than ultrasound), relevant primarily for traditional mammography workflows.

**Butterfly Network:** Handheld point-of-care ultrasound device using CMUT technology. Not breast-specific and requires operator expertise, but overlaps in the "ultrasound democratization" framing. Butterfly has raised over $500M and gone public; its existence validates the handheld ultrasound market without directly competing on the automated breast scanning use case.

**Somo-v (ACUSON/Siemens):** Automated breast ultrasound system for large imaging center use. Competes on 3D automated scanning but is full-facility equipment, not point-of-care.

iSono Health's durable advantage is its longitudinal dataset from years of deployment and any FDA clearances obtained — regulatory clearance cannot be replicated quickly.

---

## 9. Expansion Path

**Near-term:** Establish a strong clinical evidence base through published peer-reviewed studies demonstrating sensitivity and specificity comparable or superior to conventional supplemental ultrasound. Secure Medicare/Medicaid reimbursement for the automated interpretation pathway — this is the gating milestone for scaled commercial deployment in the U.S.

**Medium-term:** Scale clinical placements across U.S. primary care, OB/GYN, and women's health clinic networks. Develop partnerships with health systems prioritizing breast cancer screening equity. Expand internationally to markets with favorable regulatory environments and acute access gaps (UK, Australia, Middle East, Southeast Asia).

**Long-term patient-direct:** If the device form factor permits and regulatory and clinical evidence supports, move toward a prescription-supervised home monitoring model for women with known findings or elevated risk. This dramatically expands the addressable market beyond clinic-deployed devices.

**Platform expansion:** The acoustic biomarker AI platform is potentially applicable beyond breast cancer — other soft-tissue screening and monitoring applications. Building this AI capability as a platform rather than a single-indication product could yield significant valuation multiple expansion.

---

## 10. What Is Missing from Public Data

After 10 years in operation with only 9 employees, there are significant open questions that public data does not answer:

- FDA clearance status: what 510(k) or De Novo clearances have been obtained, and for what indications (screening vs. diagnostic, clinical vs. patient-directed)?
- Revenue run rate and growth trajectory
- Number of devices placed, number of scans processed, and clinical outcomes data
- Insurance reimbursement coverage — which payers, which CPT codes, at what rates
- Why growth has been slow: is it capital constraints, sales cycle length, regulatory timelines, reimbursement gaps, or clinical adoption friction?
- Competitive status relative to Butterfly Network and other well-funded point-of-care ultrasound companies
- Founder background: Shadi Saberi has no published bio, so the technical foundation of the AI and device is unknown

The 3 open job postings suggest some commercial traction and intent to grow, but the team size implies the company is either still largely pre-revenue or has found a niche that supports a small team without the breakout growth a Series A/B investor would seek.

---

## 11. Founder Interview Questions

1. After ten years with a team of nine, what is the honest state of the business — what are you earning in annual recurring revenue, how many devices are placed, and what has been the primary constraint on growth?

2. Walk me through the FDA regulatory timeline: what clearances do you currently hold, what additional clearances are you pursuing, and where are you in the process?

3. What is the current state of insurance reimbursement for automated breast ultrasound AI interpretation — which payers cover it, which CPT codes apply, and what is your average revenue per scan cycle in a reimbursed setting?

4. Butterfly Network raised over $500M and went public on the point-of-care ultrasound thesis but is not breast-cancer-specific — have you been in acquisition or partnership discussions with them or other ultrasound OEMs, and what has come of those conversations?

5. Your AI uses acoustic biomarkers — what does that mean technically, how large is your labeled training dataset, and what is your published or internally measured sensitivity and specificity against radiologist reads?

6. Dense breast tissue affects 40% of women and creates both elevated cancer risk and degraded mammogram quality — have you run clinical studies specifically in the dense-breast population, and what do the results show compared to standard-of-care supplemental hand-held ultrasound?

7. You mention at-home use as part of the platform vision — what form factor and regulatory pathway would enable patient-directed use, and how far are you from that?

8. International expansion — specifically India, Sub-Saharan Africa, and Southeast Asia — has been cited as a key market for accessible breast cancer screening for over a decade. Have you pursued these markets, and if so what happened?

9. With nine people over ten years, you have presumably been capital-efficient — what is your current burn rate and runway, how much have you raised in total, and what is the capital structure today?

10. What specifically would cause you to significantly accelerate growth in the next 24 months — is there a regulatory milestone, a reimbursement approval, a partnership structure, or a product iteration that would unlock the next phase, and what is the probability you achieve it?
