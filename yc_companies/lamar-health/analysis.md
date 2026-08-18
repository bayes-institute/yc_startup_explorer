# Lamar Health — VC Investment Memo

**Batch:** W21 | **Location:** San Francisco, CA | **Status:** Active
**Tagline:** Take Care of Shitty Paperwork for Expensive Drugs
**Website:** http://www.lamarhealth.com

---

## 1. Industry Reality and Underlying Pain

Specialty pharmaceuticals represent the fastest-growing and most economically significant segment of the US drug market. Drugs in this category — biologics, gene therapies, immunologics, oncology agents — cost an average of $70,000 per patient per year, with many therapies exceeding $200,000 annually. These medications treat conditions where delays in treatment have direct, measurable clinical consequences: cancer stages advance, autoimmune conditions progress, rare diseases cause irreversible damage.

The bottleneck is not drug availability. It is prior authorization.

Prior authorization is the administrative process by which insurance payers verify that a prescribed specialty drug is medically necessary and covered under a patient's benefit plan before the pharmacy dispenses it. The process exists because specialty drugs represent a small fraction of prescriptions by volume but nearly 50% of total pharmacy spend. Payers built PA as a cost control mechanism. It became an administrative catastrophe.

The operational mechanics of specialty PA are genuinely complex. Unlike standard pharmacy PA, specialty drug PA requires coordination across multiple stakeholders: the prescribing physician, the specialty pharmacy, the infusion clinic or home health provider, the patient's commercial insurer or pharmacy benefits manager (PBM), and often a separate medical benefit administrator. Each payer has different forms, different clinical criteria, different documentation requirements, and different timelines. The data standards underlying these systems are poor — HL7 v2 messages, fax transmissions, and proprietary portal formats remain the dominant data transport mechanisms.

The result: what could theoretically be a 24-hour administrative decision routinely takes 2-3 weeks. During that time, a patient who may be in clinical distress waits. The specialty pharmacy absorbs write-off risk on inventory held against authorizations that may not come through. Staff at specialty pharmacies spend 20-30 minutes per PA submission following up with payers, completing portal entries, chasing missing documentation, and managing denials and appeals.

---

## 2. Why This Problem Deserves a Company Now

Lamar Health was founded in 2022 (W21 batch) and has been operating for four-plus years. The underlying pain is chronic and structural.

The answer to why it was not solved before: the prior automation attempts failed for two reasons. First, the data environment was too heterogeneous to automate programmatically — payer portals and fax-based workflows resisted structured extraction. Second, the clinical complexity of specialty PA criteria required genuine judgment, not just data routing.

What changed: modern AI document understanding and information extraction can now handle the heterogeneous data environment that previously required human clerks. LLMs can parse unstructured clinical notes to identify the evidence supporting PA criteria. OCR and NLP pipelines can process fax-based payer communications with sufficient reliability to automate the routine portions of the workflow.

The additional driver: specialty pharmacies are under margin pressure as PBM consolidation squeezes dispensing fees. They need to reduce headcount costs in operations while growing patient volume. AI-driven PA automation is a direct solution to both problems simultaneously.

---

## 3. What Customers Did Before

Specialty pharmacies and infusion clinics handled PA through two primary mechanisms:

**Manual in-house teams:** Patient care coordinators — typically pharmacy technicians with PA-specific training — manage PA submissions end-to-end. A single coordinator handles 15-30 active PA cases daily, accessing payer portals, submitting clinical documentation, following up on pending authorizations, managing denial appeals, and updating pharmacy management systems. At 20-30 minutes per submission, a pharmacy processing 50 new PA requests daily needs a team of 5-8 full-time coordinators just for initial submissions, before counting follow-up and appeals.

**Hub services:** Pharmaceutical manufacturers often fund "hub" programs — third-party patient services organizations that manage PA for their specific drugs. Hub services are drug-specific, not pharmacy-specific, and cover only the drugs the manufacturer funds them to support. They are not a general solution for pharmacies with diverse drug portfolios.

**Clearinghouses and legacy RCM vendors:** Companies like Surescripts, RelayHealth, and various pharmacy IT vendors offer electronic prior authorization for standard pharmacy benefit drugs. But specialty drugs, particularly those processed under the medical benefit, fall outside the reach of standard ePA rails. The very drugs where PA is most burdensome are the ones least well-served by existing automation.

---

## 4. Product Mechanics

Lamar Health's platform addresses the specialty medication workflow from intake through PA completion across four functional areas:

**Unified intake from every source:** Specialty pharmacy intake is chaos — prescriptions arrive via fax, EHR integration, phone, patient portal, and physician eFax. Lamar unifies these into a single structured intake layer, normalizing data regardless of source format.

**Coverage verification and patient responsibility:** Before PA submission, the pharmacy must verify the patient's insurance coverage, determine which benefit (medical or pharmacy) applies to the specific drug, and estimate patient out-of-pocket responsibility. Lamar automates this eligibility and benefit verification step.

**Clinical and payer requirements validation:** Each payer has specific clinical criteria for each drug — the patient must have tried and failed alternative therapies, have documented diagnoses, have specific lab values on file. Lamar validates whether the incoming clinical documentation satisfies these criteria before submission, reducing first-pass denial rates.

**Prior authorization submission and tracking:** The core product: automated submission to payer portals, status tracking, automated follow-up on pending authorizations, and structured appeals workflow for denials. The headline metric — PA turnaround reduced from 20-30 minutes of staff time to under a minute — suggests that the routine submission workflow is now nearly fully automated for supported payer/drug combinations.

---

## 5. Key Wedge and Differentiation

Lamar Health's primary wedge is specialty pharmacy workflow expertise accumulated over four-plus years of production operation. PA automation for specialty drugs requires a payer-specific knowledge base — each of the hundreds of commercial payers has different submission interfaces, different clinical criteria for each drug, and different appeals processes. Building this knowledge base requires time in market, real PA submissions, and iteration against real payer responses. A new entrant cannot replicate this knowledge base quickly.

The founder's background is a specific differentiator in the clinical layer. Eesha Sharma's PhD in Genetics and work on precision medicine AI — including the Pfizer COVID vaccine optimization model — gives the company a scientifically credible approach to interpreting clinical criteria. The difference between "patient has failed adequate trial of methotrexate" (language in a PA criterion) and evidence in a clinical note is a clinical judgment call. Building AI systems that make that judgment reliably at scale is a genuine technical challenge that a founder with Sharma's background is well-positioned to address.

The 15-person team with 3 open positions suggests the company has reached a scale that implies real customer traction — a team this size is not pre-revenue.

---

## 6. Customer Profile

Lamar Health sells to three closely related buyer types:

**Specialty pharmacies:** Independent specialty pharmacies and specialty pharmacy chains that process high volumes of specialty drug prescriptions. The most addressable initial customer is the independent specialty pharmacy with 3-10 pharmacist staff and an operations team that is overwhelmed by PA volume.

**Infusion clinics:** Outpatient infusion centers that administer specialty biologics (oncology, rheumatology, neurology agents) directly to patients. These clinics manage medical-benefit PA rather than pharmacy-benefit PA — a harder problem with different payer interactions.

**Home infusion pharmacies:** Pharmacies that dispense specialty drugs for home administration or coordinate home nursing for infusion. These are high-volume, high-complexity operations where PA turnaround directly affects patient safety.

The buyer profile in all three cases is the pharmacy owner/operator or VP of Operations — someone who directly manages headcount and sees labor costs associated with PA as a controllable expense.

---

## 7. Business Model and Pricing

Lamar Health's pricing model is not explicitly disclosed. Two models are standard in this market:

**Per-transaction pricing:** The pharmacy pays a fee for each PA submitted through the Lamar platform. This aligns Lamar's revenue directly with the pharmacy's PA volume. Typical range for PA processing services: $15-40 per authorization.

**Seat-based subscription:** Monthly or annual fee per user or per location, covering unlimited PA submissions. This is more predictable for both buyer and seller.

The economic case for buyers is clear: at 20-30 minutes of staff time per PA, and a staff cost of $20-30 per hour fully loaded, each PA costs $7-15 in labor. If Lamar reduces that to under a minute at a per-PA price of $15-25, the pharmacy pays slightly more per PA but saves staff capacity for volume growth — effectively allowing the same team to handle 20-30x more PA volume.

---

## 8. Competitive Landscape

**Surescripts and standard ePA networks:** Cover standard pharmacy benefit PA but do not address specialty drug medical-benefit PA. Not a direct competitor for Lamar's core use case.

**Hub service operators (Biologics, Inc., Asembia, RxElite):** Manufacturer-funded patient services organizations that handle PA for specific drugs. Not a general-purpose pharmacy solution; complementary more than competitive.

**General RCM automation (Olive AI, Waystar, Availity):** Healthcare revenue cycle automation vendors with prior authorization modules. These are primarily hospital and physician group oriented, not specialty pharmacy. They do not have the specialty pharmacy workflow depth Lamar has built.

**New AI-native PA competitors (CoverMyMeds, AKASA, Infinx):** CoverMyMeds (McKesson) is the largest electronic PA platform but is focused on commercial payers and standard drugs. AKASA and Infinx target hospital revenue cycle teams.

**Internally built solutions:** Large specialty pharmacy chains may attempt to build internal PA automation. These attempts typically underestimate payer-specific workflow complexity and fail to maintain currency as payer criteria change.

Lamar Health's durable competitive position is its specialty pharmacy-specific workflow knowledge, its payer-specific automation library, and four-plus years of production experience generating signal on what works across payer/drug combinations.

---

## 9. Expansion Path

**Near-term — Product deepening within specialty pharmacy:** Expand the payer coverage matrix (more commercial payers, more PBM/medical benefit combinations, more drug categories) and deepen the appeals automation layer.

**Medium-term — Infusion clinic and home infusion expansion:** Infusion clinics process the same PA workflows but in a medical billing context with different revenue cycle systems (Epic, Athena, eClinicalWorks rather than pharmacy management systems). Extending to this buyer opens a new customer segment with significant PA burden.

**Medium-term — Manufacturer integration:** Pharmaceutical manufacturers care deeply about PA outcomes for their drugs. Time-to-treatment directly affects drug adherence, outcomes data, and competitive positioning. Manufacturers could fund Lamar access for their drug-specific cases, creating a manufacturer-funded revenue layer that subsidizes pharmacy access.

**Long-term — Full specialty pharmacy workflow platform:** PA is the wedge, but specialty pharmacy operations include many adjacent workflows: benefits investigation, patient financial assistance enrollment, cold chain logistics coordination, and adherence management. Lamar's unified operations view positions it to expand into each of these over time.

---

## 10. What Is Missing from Public Data

- Revenue and ARR are not disclosed. Given the 15-person team, 4-year operating history, and YC backing, the company is presumably generating meaningful revenue — but the range could be anywhere from $500K to $10M+ ARR.
- Customer count and pharmacy volume processed are not disclosed. Knowing how many pharmacies are on the platform and how many PA submissions are processed monthly would clarify whether the platform has achieved meaningful network-wide payer coverage.
- The specific payers and drug categories covered by the automated PA submission are not disclosed. Payer coverage is a critical constraint — automation against 10 major payers covers a large portion of volume; automation against 100 payers covers the long tail but requires significant ongoing maintenance.
- Denial rate improvement and time-to-authorization metrics are cited directionally but no payer approval rate outcomes are available.
- Fundraising history beyond the YC round is not available.

---

## 11. Founder Interview Questions

1. What is your current ARR, how many specialty pharmacies are on the platform, and what percentage of your customers' total PA volume runs through Lamar versus manual processes?

2. Your headline metric is reducing PA turnaround from 20-30 minutes of staff time to under a minute — is that measured for first-pass automated submissions only, or does it include the appeals and follow-up workflows? What percentage of PAs require human intervention after initial automated submission?

3. Specialty PA automation requires payer-specific workflow logic for each commercial payer, PBM, and medical benefit administrator. How many payers are in your coverage matrix today, and what is your process for maintaining currency as payers update their portal interfaces and clinical criteria?

4. Your batch is W21 and the company was founded in 2022 — you have been at this for four-plus years. Walk me through the three biggest product pivots or directional changes you made based on what you learned in the market.

5. You have a PhD in Genetics and worked on precision medicine AI. How specifically does that scientific background inform how you handle the clinical criteria interpretation problem — the part of PA that requires judgment about whether documented clinical evidence satisfies payer requirements?

6. What is your pricing model, and what is the average contract value per pharmacy customer?

7. Medical-benefit PA (infusion clinic use case) and pharmacy-benefit PA (specialty pharmacy use case) have different payer relationships and different back-office systems. Are you operating in both today, and if so, which generates more revenue?

8. The specialty pharmacy market includes large chains (CVS Specialty, Walgreens) and thousands of independent pharmacies. Which segment has been your primary customer, and why?

9. You have 3 open positions while running a 15-person team. What functions are you hiring for, and what does your organizational bottleneck look like right now?

10. Pharmaceutical manufacturers have a clear financial interest in reducing PA friction for their drugs — faster approvals mean faster drug starts and better adherence. Have you pursued manufacturer-funded access or hub-adjacent commercial models, and what did you learn?
