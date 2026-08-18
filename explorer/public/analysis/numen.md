# Numen -- Investment Memo

**Batch:** S23 | **Status:** Active | **Team:** 18 | **Location:** San Francisco, CA | **Founded:** 2021
**Tagline:** Engineering a future without cancer deaths.
**Product:** Cleancard -- at-home liquid biopsy cancer screening

---

## 1. Industry Reality and Underlying Pain

Cancer remains the second-leading cause of death globally, killing approximately 10 million people annually. The central tragedy is not a lack of treatment -- it is late-stage detection. Five-year survival rates for most solid tumors drop by 50-80 percentage points between Stage I and Stage IV diagnosis. Pancreatic cancer caught at Stage I has roughly a 20% survival rate; caught at Stage IV, it falls below 3%. The detection problem is not primarily medical; it is behavioral and logistical.

Current cancer screening options are fragmented, specialist-dependent, uncomfortable, expensive, and episodic. Colonoscopies require sedation and bowel prep. Mammograms require an annual clinic visit. CT scans involve radiation exposure. Multi-cancer early detection (MCED) blood tests such as Grail Galleri have emerged but cost $950 and require a physician order. The vast majority of people who could benefit from regular screening -- particularly those without primary care relationships, those in underserved geographies, those without insurance -- never get tested.

The result: roughly 40% of cancers in the US are detected at Stage III or IV, when treatment costs skyrocket and outcomes collapse. This is a structural gap no existing solution has closed at scale.

---

## 2. Why This Problem Deserves a Company Now

Three enabling conditions have converged:

**Liquid biopsy science has matured.** Circulating tumor DNA (ctDNA), cell-free DNA (cfDNA) methylation patterns, and tumor-associated protein biomarkers are now detectable from blood and urine with commercially viable sensitivity and specificity. What required experimental lab infrastructure in 2015 is now manufacturable at scale.

**At-home diagnostics have a proven consumer pathway.** The pregnancy test established the model decades ago. COVID-19 rapid tests demonstrated mass-market willingness to self-test and act on results. Consumers now have a clear mental model for: collect sample at home, read result, seek care if positive.

**Machine learning has improved biomarker interpretation.** Distinguishing true cancer signal from noise in cfDNA or urine metabolomics requires pattern recognition across thousands of molecular features simultaneously -- a task at which modern ML excels. Numen founding team, combining computational biology with clinical bioinformatics, is positioned to own this analytical layer.

Regulatory tailwinds (FDA interest in LDT pathways and OTC diagnostics), declining sequencing costs, and a post-pandemic consumer appetite for proactive health ownership make this a compelling window.

---

## 3. What Customers Did Before

- **Nothing** -- the most common outcome. The majority of cancer-eligible adults in the US skip routine screening because it is inconvenient, anxiety-inducing, or inaccessible.
- **Annual primary care visits** -- which rarely include multi-cancer screening panels; GPs lack the time, tooling, and reimbursement incentive.
- **Existing single-cancer screens** -- Pap smears, colonoscopies, mammograms, PSA tests. Disease-specific, clinic-dependent, and together still miss the majority of common solid tumors.
- **Premium liquid biopsy tests (Galleri, Guardant Health)** -- $950+ out-of-pocket, physician-ordered, not consumer-accessible. Market penetration remains extremely limited outside early-adopter cohorts.
- **Symptom-driven diagnosis** -- by definition too late; presenting symptoms generally indicate advanced disease.

---

## 4. Product Mechanics

Numen flagship product is **Cleancard**, positioned to make cancer screening as easy as a pregnancy test. Based on publicly available launch information, the product architecture is:

- **Sample collection:** Non-invasive or minimally invasive home collection (most likely urine, saliva, or a finger-prick blood spot) requiring no clinical visit.
- **Biomarker detection:** A lateral flow or similar rapid assay strip reading cancer-associated biomarkers -- likely cfDNA, methylation markers, or protein panels.
- **Machine learning interpretation:** Numen core ML layer processes the molecular readout, integrating network science (Springer expertise applied to biomarker interaction networks) and clinical bioinformatics (Carroll expertise) to generate a risk signal.
- **Consumer output:** A simple pass/flag result, analogous to a pregnancy test readout, that prompts follow-on clinical consultation when positive.
- **Care pathway integration:** Linkage to telehealth or clinical referral partners for positive-test follow-through.

The differentiation lies at the intersection of assay chemistry, ML-based signal interpretation, and user experience -- making something clinically meaningful readable by a non-expert consumer.

---

## 5. Key Wedge and Differentiation

Numen wedge is **consumer accessibility combined with multi-cancer signal detection**. The competitive moat is built on:

- **Proprietary assay plus ML stack:** The combination of assay chemistry and the interpretation model creates a system difficult to replicate. Each competitor must solve both problems independently; most diagnostics companies are strong on chemistry but weak on ML, and vice versa.
- **Non-invasive home collection:** Removes the single largest barrier to adoption -- the clinic visit. A test people will actually take is more valuable than a clinically superior test they avoid.
- **Founder configuration:** Luca Springer brings network science, ML, and healthcare policy; Thomas Carroll brings clinical oncology and bioinformatics. Most diagnostics companies are either science-heavy with weak go-to-market, or consumer-oriented with thin scientific differentiation.
- **Data flywheel:** More test users generate more labeled biological data, which improves ML model sensitivity and specificity. A first-mover advantage compounds over time in a way that chemistry-only competitors cannot easily replicate.

---

## 6. Customer Profile

**Primary consumer segment:**
- Adults 40 to 75, the highest-risk demographic for most solid tumors
- Health-conscious early adopters who purchase DTC genomics, wellness tests, or wearables
- Cancer survivors and individuals with family history seeking regular surveillance
- Underserved populations currently excluded from clinical screening pipelines

**Institutional B2B2C channel:**
- Employers offering preventive health benefits
- Health insurance plans seeking to reduce late-stage treatment costs (actuarially compelling if early detection reduces Stage IV claims)
- Direct primary care practices and telehealth platforms
- Large retail pharmacy chains (Walgreens, CVS) as distribution partners

---

## 7. Business Model and Pricing

Specific pricing is not publicly disclosed, but the likely model follows DTC diagnostic precedents:

- **Direct-to-consumer test kit:** One-time purchase or annual subscription. Comparable products (Galleri at $950, single-cancer at-home tests at $30-$149) suggest a target price in the $150-$400 range -- calibrated below physician-ordered liquid biopsies but above single-analyte tests.
- **Employer and insurer B2B:** Volume licensing or per-member-per-year fee, bundled into wellness or preventive health benefit packages. This channel dramatically improves unit economics through distribution leverage.
- **Pharmacy retail:** Revenue share with pharmacy distribution partners.
- **Subscription monitoring plan:** Annual retesting subscriptions represent a higher-lifetime-value model, particularly for high-risk individuals.

Gross margin dynamics in diagnostics are favorable at scale -- consumable kits and software-based ML interpretation carry high margins once R&D and regulatory fixed costs are amortized.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness |
|---|---|---|
| Grail (Galleri) | Blood-based MCED, physician-ordered | $950 OOP, clinical channel only, limited adoption |
| Exact Sciences (Cologuard) | Stool DNA for colorectal | Single cancer only, prescription required |
| Guardant Health | Liquid biopsy for oncology monitoring | Not consumer-facing; treatment monitoring focus |
| Foundation Medicine | Comprehensive genomic profiling | Treatment setting only, not screening |
| Volition | Nucleosome-based cfDNA | Pre-commercial, B2B lab focus |

Numen primary differentiation is the consumer and OTC positioning with home-collection format. No major player has successfully brought a multi-cancer screen to OTC distribution at consumer price points. This is both the opportunity and the central regulatory challenge.

---

## 9. Expansion Path

**Near-term:** Validate Cleancard clinical performance (sensitivity, specificity) in US populations. File for FDA Breakthrough Device designation or pursue LDT regulatory pathway. Build evidence base via clinical studies partnered with oncology centers.

**Medium-term:** Expand detection panel across additional cancer types. Establish pharmacy retail or DTC e-commerce channel. Build employer and insurer distribution. Pursue FDA 510(k) or De Novo clearance.

**Long-term:** International expansion to UK, EU, and high-burden markets in Asia. Annual subscription-based cancer monitoring platform. Longitudinal biomarker tracking creates a proprietary dataset powering a cancer risk prediction business beyond diagnostics.

Adjacent opportunities: Numen biomarker ML layer could extend to cardiovascular, metabolic, and infectious disease surveillance -- the assay platform and data flywheel are the durable assets.

---

## 10. What Is Missing from Public Data

- **Clinical validation data:** Sensitivity and specificity for Cleancard across cancer types and stages -- the central unanswered question. A test detecting 30% of Stage I cancers is insufficient; one detecting 70-80% with acceptable false positive rates changes the calculus.
- **Regulatory pathway clarity:** Whether Numen is pursuing FDA OTC clearance, LDT exemption, or a hybrid approach -- this defines timeline, cost, and market size.
- **Revenue and customer traction:** No disclosed revenue, customer numbers, or pilot data. Three open job postings and 18 employees suggest active buildout but pre-commercial stage.
- **Assay chemistry details:** The specific biomarker panel (ctDNA, cfDNA methylation, protein markers, urine metabolomics) determines scientific defensibility.
- **Reimbursement strategy:** Insurance coverage is the single largest determinant of adoption at scale. Galleri has struggled to achieve broad coverage despite clinical data.
- **Cap table and funding history:** No disclosed prior raises. Runway and investor base are unknown.

---

## 11. Founder Interview Questions

1. What is Cleancard current sensitivity and specificity for early-stage cancer detection, and across which cancer types -- and how does that compare to existing MCED benchmarks like the Galleri PATHFINDER study results?

2. Walk me through the exact regulatory pathway you are pursuing with FDA: LDT, 510(k), De Novo, or Breakthrough Device designation -- and what clinical evidence package is required to achieve it?

3. What is the specific biomarker modality at the core of the assay -- ctDNA, cfDNA methylation, protein markers, urine metabolomics, or a combination -- and what was the scientific rationale for choosing it over alternatives?

4. Where are you today on go-to-market: DTC launch, pharmacy partnerships, or B2B employer and insurer sales -- and what does the first revenue-generating deal look like?

5. Cancer screening creates a significant downstream care burden on positive results. What is your plan for the care pathway after a positive Cleancard result -- who handles follow-up, and how do you think about liability?

6. The false positive problem is central to consumer cancer screening -- unnecessary biopsies cause real harm. What is your target false positive rate, and how have you validated it is acceptable to clinicians and regulators?

7. Reimbursement is the graveyard of diagnostics companies. What is your payer engagement strategy, and do you have any early signal from insurers or self-insured employers about willingness to cover the test?

8. Given that Luca comes from a VC and policy background and Thomas from clinical research, who owns the commercial and operational execution -- and what key hires are you making with the current team of 18 to bridge toward commercialization?

9. What does the data flywheel look like: as more people take Cleancard, how does the ML model improve, and what is your data governance strategy for the biomarker dataset you are building?

10. If a well-capitalized competitor like Exact Sciences or Guardant Health decided to build an OTC consumer multi-cancer screen tomorrow, what specifically in your stack -- chemistry, ML model, regulatory approvals, brand -- would prevent them from displacing you within 24 months?
