# Investment Memo: NearWave

**Batch:** W22 | **Stage:** Pre-commercial / Investigational | **Team:** 3 | **Location:** Austin, TX | **Founded:** 2022

---

## 1. Industry Reality and Underlying Pain

Breast cancer treatment selection is one of the most consequential medical decisions made under conditions of significant uncertainty. Neoadjuvant chemotherapy (NAC) -- chemotherapy administered before surgery -- is increasingly used as a first-line treatment for locally advanced and HER2-positive breast cancers, with the goal of shrinking tumors before surgical resection. However, response rates vary enormously: roughly 30-70% of patients achieve complete pathological response (pCR) depending on cancer subtype, while the remainder endure weeks to months of systemic chemotherapy side effects -- nausea, fatigue, immunosuppression, cardiotoxicity -- with no tumor benefit.

The core clinical problem: physicians cannot currently tell, early in treatment, which patients are responding. Standard-of-care assessment relies on anatomical imaging (MRI, ultrasound) that measures tumor size. Size changes are a lagging indicator -- tumors may appear unchanged for weeks even as chemotherapy kills cancer cells, or may appear reduced while remaining biologically active. Functional metabolic information (is the tumor tissue still oxygenated and metabolically active?) would be a much earlier indicator of response but requires expensive, access-limited modalities like PET or dynamic contrast MRI.

The consequence: patients who are not responding continue on ineffective regimens for 6-12 weeks before the lack of response is confirmed. Earlier knowledge of non-response would allow oncologists to switch to alternative regimens, adjust dosing, or accelerate to surgery -- reducing side effects and potentially improving outcomes. A reliable, bedside-compatible, low-cost tool that measures tumor response in real time would change clinical practice significantly.

---

## 2. Why This Problem Deserves a Company Now

- **Breast cancer incidence and treatment intensity are both growing.** The American Cancer Society estimated 310,720 new breast cancer cases in the US in 2024. NAC use is expanding as treatment guidelines favor it for a broader range of subtypes, enlarging the patient population that would benefit from real-time response monitoring.
- **fdNIRS technology maturity.** Frequency-domain near-infrared spectroscopy has been an academic research tool for 30+ years, with well-established physics and validated clinical correlations between tissue optical properties and hemoglobin concentrations. The challenge was miniaturization and usability -- NearWave's claim to be the smallest, fastest, easiest-to-use fdNIRS device represents a maturation of the hardware stack.
- **Companion diagnostics market is growing.** The FDA and oncology community are actively seeking precision medicine tools that match patients to therapies. Regulatory pathways exist for clinical decision support devices.
- **Co-founder academic pedigree provides credibility.** Co-founder Prof. Thomas O'Sullivan brings 30 years of diffuse optics research -- the scientific foundation of fdNIRS. This is not a team applying photonics to a domain they discovered recently; it is the originating research group commercializing decades of work.

---

## 3. What Customers Did Before

Oncologists managing neoadjuvant chemotherapy patients currently rely on:

- **Clinical assessment:** Physical examination and patient-reported symptoms. Highly subjective, late indicator.
- **Anatomical imaging (MRI, ultrasound):** Standard of care for tumor size monitoring. Measured every 2-3 cycles (6-9 weeks into treatment). Expensive ($1K-$5K per scan), requires scheduling, does not measure functional tumor biology.
- **Biomarkers (ctDNA, CA 15-3):** Circulating tumor DNA and cancer antigen tests have emerging predictive value but are not yet standard of care for response monitoring and require blood draws with laboratory turnaround times.
- **Clinical experience and pattern recognition:** Senior oncologists develop intuition about likely responders. Highly variable across providers and institutions.

None of these approaches provide real-time, bedside-compatible, functional tumor biology measurement. NearWave's fdNIRS device -- if clinically validated -- would fill a gap that current tools structurally cannot address.

---

## 4. Product Mechanics

The NearWave Scanner is a handheld, battery-powered fdNIRS device. Technical specifications:

- **Technology:** Frequency Domain Near Infrared Spectroscopy (fdNIRS). Near-infrared light (700-1000nm range) is transmitted into tissue; the frequency-domain modulation of the light source allows quantitative separation of absorption and scattering properties, yielding absolute tissue optical properties rather than relative changes.
- **Depth penetration:** 1-2.5 cm -- sufficient to reach breast tumor tissue in most clinical presentations.
- **Biomarkers measured:** StO2 (oxygen saturation), HHb (deoxygenated hemoglobin), HbO2 (oxygenated hemoglobin), THb (total hemoglobin). These hemoglobin-based metrics reflect tissue oxygenation and vascularity -- surrogate markers of tumor metabolism and viability.
- **Speed:** 36.6 kHz sampling rate enables high-speed 2D spatial mapping rather than single-point measurements.
- **Interface:** iOS companion app with real-time 1D and 2D quantitative mapping display.
- **Form factor:** Smallest, fully integrated, battery-powered handheld fdNIRS device, per company claims.

Current regulatory status: Investigational device only. The NearWave Scanner is not cleared for clinical diagnostic use -- it is currently used in research protocols. FDA clearance or approval is required before commercial clinical deployment in the US.

---

## 5. Key Wedge and Differentiation

- **30 years of diffuse optics science embodied in a handheld device.** Prior fdNIRS systems were bench-top, expensive, and required specialized operators. NearWave's claim to be the smallest and fastest system in the world is a meaningful hardware engineering achievement if validated.
- **Quantitative (not relative) measurements.** Many near-infrared systems provide relative hemoglobin changes rather than absolute concentrations. fdNIRS's ability to separate absorption from scattering yields absolute values, which are more clinically meaningful and comparable across patients and time points.
- **Breadth of potential clinical applications.** While breast cancer therapy monitoring is the lead application, fdNIRS has validated applications in sports medicine, cardiovascular assessment, neonatal monitoring, and muscle physiology.
- **Academic research credibility.** Devices used in research protocols at leading cancer centers generate clinical data that informs regulatory strategy and builds the evidence base for eventual FDA clearance.

---

## 6. Customer Profile

**Near-term (investigational phase):** Academic medical centers and cancer research institutions running clinical trials of fdNIRS for breast cancer monitoring. These customers are research buyers -- purchasing investigational devices for IRB-approved studies. Key research centers include UCSF, MD Anderson, Mayo Clinic, and similar institutions with active biophotonics research programs.

**Post-clearance clinical customers:**
- Breast oncology clinics (hospital-based and independent) managing neoadjuvant chemotherapy patients
- Radiation oncology departments monitoring treatment response
- Breast imaging centers as a functional adjunct to anatomical imaging

**International opportunity:** CE marking in Europe may be achievable on a different regulatory timeline than FDA clearance in the US. European clinical adoption could precede US commercial launch.

---

## 7. Business Model and Pricing

In the investigational phase, revenue likely comes from:
- Sale of NearWave Scanner devices to research institutions (likely $20K-$100K device price range, based on comparable medical device pricing)
- Software subscription for the iOS app and data management platform
- Potential research grants and SBIR/STTR funding to support clinical validation studies

Post-FDA clearance commercial model:
- **Device sale or lease** to oncology clinics and hospitals
- **Per-use consumables** if the probe or light source components require replacement
- **SaaS analytics layer** for longitudinal patient monitoring, data analysis, and predictive modeling

The data layer is strategically important: a platform that accumulates fdNIRS readings paired with pathological response outcomes across hundreds or thousands of patients could train predictive models that make the device far more clinically actionable.

---

## 8. Competitive Landscape

- **Seno Medical Instruments (Imagio):** Opto-acoustic imaging for breast cancer. FDA cleared. Measures oxygenation at higher resolution than fdNIRS but requires a larger, more expensive system. Primarily used in diagnostic imaging rather than treatment monitoring.
- **Cirtec Medical / Moxy Monitor (Fortiori Design):** Wearable NIRS devices for muscle oxygenation monitoring. Not designed for breast cancer therapy monitoring.
- **Dynamic contrast-enhanced MRI:** Gold standard for functional tumor assessment. High fidelity but expensive, access-limited, and not repeatable on a weekly basis.
- **PET/CT with FDG:** Gold standard for metabolic tumor assessment. Very high cost, radiation exposure, access-limited.
- **Emerging liquid biopsy players (Grail, Foundation Medicine):** ctDNA-based monitoring is a different mechanism and the two could be complementary.

NearWave's primary competitive advantage is not clinical superiority to MRI or PET but point-of-care accessibility, cost, and repeatability. A device that costs $50K (vs. $1M for an MRI), requires no radiation, can be used bedside, and takes 5 minutes can be used at every clinic visit -- a fundamentally different clinical workflow.

---

## 9. Expansion Path

**Regulatory:** The critical path is FDA clearance. A 510(k) predicate strategy (if comparable devices exist) or De Novo pathway (for novel indication) would be the approach. Breakthrough Device Designation for oncology applications could accelerate review. This is a multi-year process requiring clinical validation data.

**Clinical applications expansion:**
- Other cancer types: fdNIRS has potential applicability in head and neck cancer, sarcoma, and other tumor types accessible to near-infrared light
- Sports medicine and rehabilitation: Muscle oxygenation monitoring during recovery, already an established fdNIRS application area
- Cardiovascular: Peripheral vascular disease monitoring, limb perfusion assessment
- Neonatal: Brain oxygenation monitoring in premature infants (cerebral NIRS), an established market with multiple cleared devices

**AI/analytics layer:** Longitudinal patient data paired with treatment outcomes is the foundation for predictive models that could transform fdNIRS from a measurement tool into a decision-support system.

---

## 10. What Is Missing from Public Data

- **Clinical validation data.** What peer-reviewed evidence exists linking NearWave Scanner measurements to pathological response outcomes in breast cancer patients? No published results from NearWave-specific trials are publicly visible.
- **FDA regulatory strategy.** The regulatory pathway and timeline to clearance is not disclosed. This is the primary risk factor for the business.
- **Revenue and customer count.** How many research institutions are using the device, at what price, and what is the annual revenue run rate?
- **Team size and composition.** Three people at a medical device company at this stage of clinical development is a very lean team. Whether clinical, regulatory, and commercial expertise is present on the team or outsourced is not clear.
- **Competitive clinical validation.** Other fdNIRS groups (UCSF, Dartmouth, UCL) have published clinical data. How does NearWave's device performance compare to the published academic literature?
- **Co-founder Prof. O'Sullivan's role.** The academic co-founder's active involvement (advisory vs. operational) is not specified and matters significantly for the research credibility story.

---

## 11. Founder Interview Questions

1. What clinical validation data have you generated to date -- can you share published or pre-publication results linking NearWave Scanner measurements to pathological response outcomes in breast cancer patients?

2. What is your FDA regulatory strategy and timeline -- are you pursuing 510(k), De Novo, or PMA, and have you had a pre-submission meeting with FDA?

3. With a team of 3, what is the functional team composition -- who is covering clinical affairs and regulatory, and what is outsourced versus in-house?

4. How many research institutions are currently using NearWave devices, under what terms (purchase, loan, grant), and what are the key academic partnerships?

5. Professor O'Sullivan is a co-founder -- what is his current operational role, and how does the academic-commercial boundary work in practice (IP ownership, time commitment)?

6. What is your current ARR and burn rate, and what milestone -- clinical data, regulatory submission, or other -- triggers your next funding round?

7. The SaaS/analytics layer over longitudinal patient data is a potential differentiator -- how are you capturing and retaining data from investigational device users today, and what is the data ownership model?

8. fdNIRS has been an academic research tool for 30 years without producing a commercially successful clinical product -- what has prevented commercial success to date, and why does NearWave succeed where prior attempts have not?

9. CE marking in Europe may be an earlier commercial path than FDA -- are you pursuing European regulatory clearance, and if so, on what timeline?

10. If you achieve FDA clearance, who are the likely acquirers or strategic partners -- device companies like Hologic, Siemens Healthineers, or Philips, or oncology-focused companies like Myriad or Guardant?