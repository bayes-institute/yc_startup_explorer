# Knowtex — VC Investment Memo

**Batch:** YC S22
**Category:** AI, Health Tech, B2B, Digital Health
**Location:** San Francisco, CA
**Website:** knowtex.ai
**Founders:** Caroline Zhang (CEO, Stanford CS/AI + Econ; ex-Morgan Stanley, Schmidt Futures, Salk Institute) | Jocelyn Kang (CTO, Stanford CS + Linguistics/Psychology; ex-Learn to Win)

---

## 1. Industry Reality and Underlying Pain

American healthcare runs on documentation that was never designed to be done by physicians. The shift to electronic health records (EHRs), mandated by the HITECH Act and later accelerated by value-based care requirements, turned doctors into data-entry clerks. A physician in a busy practice now spends an estimated two hours on administrative work for every one hour of direct patient care. Surveys by the American Medical Association consistently find that EHR burden is the leading driver of burnout — a crisis with real economic consequences: replacing a physician costs $500,000 to $1 million.

Compounding the note-taking problem is medical coding. ICD-10 contains over 145,000 diagnostic codes; CPT adds another 10,000 procedural codes. Accurate, defensible coding is legally required for reimbursement, and CMS audits are unforgiving. Yet most clinicians receive no systematic coding education after residency. The result is systematic under-coding (leaving money on the table) and incorrect coding (triggering audits and clawbacks). Industry estimates put the revenue leakage figure at $125 billion annually for U.S. health systems — not from fraud, but from honest documentation and coding failures.

The market is enormous and largely undigitized in the workflow sense: roughly 1 million active U.S. physicians, 6,000 hospitals, tens of thousands of outpatient groups, and a federal payer (VA, CMS) system that is finally open to AI solutions.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged around 2022–2023 to make the moment right:

- **Large language models matured for medical transcription.** Earlier ASR tools could transcribe but not understand clinical context, specialty-specific terminology, or billing implications. GPT-4-class models changed that.
- **Ambient AI became viable.** The ability to passively listen to a full doctor-patient encounter and extract structured data — rather than requiring the physician to dictate to a template — is genuinely new. The ambient paradigm eliminates workflow friction entirely.
- **The VA and large health systems opened their procurement doors.** The VA AI Tech Sprint Competition, of which Knowtex became a finalist, signals that government health buyers are now actively seeking AI documentation solutions, creating a legitimate enterprise sales path that did not exist at scale before 2023.

Prior to large foundation models, AI coding meant rule-based extraction from typed notes — still requiring the physician to write the note first. The leap to ambient, conversational AI that generates the note and the codes simultaneously is a qualitative shift.

---

## 3. What Customers Did Before

Before Knowtex, clinicians had three unappealing options:

1. **Type it themselves.** Most physicians — particularly in specialties like oncology and primary care — type their own notes after hours, contributing to what is colloquially called pajama time. This is the default for most solo and small-group practices.
2. **Human medical scribes.** Scribes (in-person or virtual) sit in on encounters and type structured notes. The VA and large hospital systems use thousands of scribes. Costs run $30,000–$50,000 per scribe annually; the workflow still requires physician review but does reduce real-time documentation burden. Scribe agencies represent a market exceeding $5B.
3. **Traditional dictation plus outsourced transcription.** The older model: physician records a verbal note, offshore transcriptionists type it, then the physician reviews and signs. Turnaround is hours to days; coding is still manual; the process is error-prone and expensive.

None of these options close the coding gap — billing still went to a separate medical coding department that had no access to the full conversation, only the transcribed note.

---

## 4. Product Mechanics

Knowtex's core product is an ambient clinical AI platform with four integrated layers:

**Ambient Transcription and Note Generation:** A microphone (device-agnostic) records the doctor-patient encounter. The AI processes the conversation in real time or post-encounter, generating a structured SOAP note (Subjective, Objective, Assessment, Plan) or specialty-specific format. Physicians can review and sign within seconds rather than spending 5–15 minutes typing.

**Automated Charge Capture (Ambient Billing):** This is the true differentiator from simple ambient scribing tools like Nuance DAX. The platform analyzes the generated note and the underlying conversation to recommend CPT (procedure) and ICD-10 (diagnosis) codes, with explainability — the physician sees why each code was recommended. Codes are linked to the documentation that supports them, making audits defensible.

**Clinical Intelligence Layer:** The platform produces a structured Face Sheet that aggregates EHR data — past notes, active diagnoses, comorbidities, lab trend graphs — into a pre-visit briefing. This is distinct from documentation tools that are purely retrospective.

**EHR Integration:** Knowtex connects to EHR systems (Epic, Cerner, and specialty-specific systems like 4D EMR), enabling the generated note and codes to flow directly into the patient record without copy-paste.

Governance and audit rails are built in: the platform logs AI outputs, flags deviations from documentation guidelines, and provides clinician-facing explanations for all coding recommendations. This matters for healthcare compliance and is a deliberate differentiator from black-box AI tools.

---

## 5. Key Wedge and Differentiation

Most ambient clinical AI companies (Nuance DAX, Abridge, Suki) stop at the note. Knowtex closes the loop to billing. This is the critical wedge:

- **Revenue recovery makes ROI immediate and calculable.** A hospital can measure coding improvement in dollars. If Knowtex lifts a physician's coding accuracy by even 5–10%, the revenue gain exceeds the software cost within weeks for a typical hospitalist or specialist. Documentation tools require the buyer to believe in physician satisfaction and retention ROI — which is real but harder to quantify.
- **Specialty-specific depth.** The partnership with 4D EMR (oncology-focused) and with Integrated Oncology Network signals that Knowtex is building specialty-specific coding intelligence. Oncology codes are among the most complex and highest-value in medicine. This creates a defensible moat that general-purpose transcription tools cannot easily replicate.
- **Explainability and traceability.** Healthcare buyers — compliance officers, CMOs, coding directors — are deeply risk-averse about AI. Knowtex's architecture surfaces why codes were recommended, which positions it as a compliance-supportive tool rather than a compliance risk.
- **VA selection.** The Department of Veterans Affairs operates one of the largest integrated health systems in the world (170 medical centers, 1,074 outpatient facilities). Being selected as a finalist in their AI Tech Sprint is validation that Knowtex's security architecture and clinical quality meet federal standards — a barrier very few startups have cleared.

---

## 6. Customer Profile

**Primary buyers:**
- Hospital systems and health networks (enterprise contracts for deployment across clinical departments)
- Specialty-specific physician groups (oncology, primary care, surgical specialties)
- Federal and government health systems (VA)

**Economic buyers:** Chief Medical Officers, Chief Financial Officers, VP of Revenue Cycle
**Technical evaluators:** IT/EHR integration teams, coding directors, compliance officers
**End users:** Attending physicians, hospitalists, APPs (nurse practitioners, physician assistants)

**ICP profile:** Mid-to-large health system (50+ physicians) with measurable coding leakage, active physician burnout concerns, and existing EHR infrastructure. Specialty groups in high-complexity coding areas (oncology, cardiology, orthopedics) are particularly strong targets because the coding upside per encounter is highest.

**Geographic focus:** Currently U.S.-centric, with a natural expansion path to Canada and Australia (similar documentation burden, English language, comparable regulatory environment).

---

## 7. Business Model and Pricing

Knowtex operates on a SaaS model with two primary revenue mechanisms:

**Per-physician subscription:** Likely in the range of $200–$500/physician/month based on comparable ambient AI tools in the market. For a 100-physician group, this represents $240,000–$600,000 in ARR per customer.

**Enterprise/system-level licensing:** For large health networks and the VA, pricing shifts to site-level or system-level licensing with custom terms, implementation fees, and ongoing support components. These contracts are larger ($500K–$5M+ ACV) but have longer sales cycles.

**ROI story:** The billing/coding recovery story anchors pricing to value. If a specialist has $50,000/month in billings and Knowtex recovers 5% through more accurate coding, that is $2,500/month in incremental revenue — well above a subscription fee. This makes Knowtex self-funding for most purchasers, which dramatically reduces sales friction.

The company has two job postings open as of the data scrape date, suggesting active growth mode but a lean team — typical for a YC-stage company that has closed a few enterprise contracts and is preparing to scale.

---

## 8. Competitive Landscape

**Nuance DAX (Microsoft):** The incumbent. Deeply embedded in large health systems, particularly those running Epic. Strong brand trust, but focused primarily on ambient note generation — coding integration is less mature and less specialty-specific. Microsoft's distribution is a meaningful moat, but also creates complacency. Knowtex differentiates on the billing side and specialty depth.

**Abridge:** Well-funded ($150M+ raised), excellent clinical relationships (UPMC partnership), and strong note quality. Less focused on charge capture. Competes directly on ambient scribing.

**Suki AI:** Focused on voice-driven documentation with EHR integration. Earlier-stage coding capabilities. Competes on UX simplicity.

**Cohere Health / revenue cycle AI:** These companies attack the revenue cycle from the back end (prior auth, claims processing) rather than the point of care. They are potential partners more than competitors.

**DeepScribe:** Direct ambient competitor with coding features, focusing on multi-specialty deployment.

**Key insight:** The ambient AI scribing market is crowded at the note-generation layer. Knowtex's bet is that the coding-plus-documentation bundle is defensibly differentiated — and that specialty-specific depth (especially oncology) provides a wedge that generalist tools will struggle to match quickly.

---

## 9. Expansion Path

**Near term (0–18 months):**
- Deepen oncology vertical through Integrated Oncology Network and 4D EMR partnership
- Expand VA footprint from finalist status to contracted deployment
- Add 2–4 more specialty verticals (cardiology, orthopedics, primary care networks)
- Build out EHR integrations with Epic App Orchard and Cerner marketplace listings for inbound distribution

**Medium term (18–36 months):**
- Launch revenue cycle analytics dashboard giving CMOs and CFOs a real-time view of coding performance across departments
- Pursue payor partnerships: health insurance companies have strong incentives to improve documentation quality for risk adjustment (Medicare Advantage in particular)
- International expansion to Canada and Australia

**Long term (3–5 years):**
- Platform play: Knowtex becomes the operating layer for clinical AI across the entire episode of care — pre-visit intelligence, ambient documentation, post-visit coding, and longitudinal outcome tracking
- Potential adjacency into prior authorization automation (natural extension of structured clinical data already captured)
- Acquisition target for Epic, Oracle Health (Cerner), or a large RCM company once scale is proven

---

## 10. What Is Missing from Public Data

- **ARR / revenue figures.** No public disclosure. Given S22 batch timing and the VA/ION partnerships, ARR is likely $1–5M but this is an inference.
- **Physician count on platform.** The job postings indicate active deployment but no user metrics are public.
- **Churn and net revenue retention.** Critical for a healthcare SaaS with complex implementation — not disclosed.
- **Gross margin.** If Knowtex has human review QA on coding outputs (common in regulated healthcare AI), margins may be structurally lower than pure SaaS. This needs clarification.
- **Clinical accuracy / audit performance.** The product claims coding accuracy improvements but no peer-reviewed or audited accuracy figures are publicly available.
- **Regulatory posture.** FDA has been deliberating on whether AI that influences billing codes constitutes a medical device. Knowtex's positioning and FDA strategy is not publicly stated.
- **Team size and composition.** The YAML data shows team_size as null — unclear whether the company is 5 or 50 people.

---

## 11. Founder Interview Questions

1. What is your current ARR, and what were the three biggest sales wins that got you there — and what made each deal close?
2. Your differentiation from Nuance DAX and Abridge centers on billing/charge capture. What percentage of your revenue currently comes from customers who chose you primarily for coding versus ambient scribing, and how does that inform your product roadmap?
3. Walk me through the VA finalist process — what stage are you at, what is the contract structure, and what is the realistic deployment timeline given federal procurement cycles?
4. Specialty-specific coding intelligence is your stated moat. How deep does your oncology model go today versus a well-trained coder, and which specialties are next and why?
5. What is your gross margin today, and does it include any human-in-the-loop QA on coding outputs? If yes, what is your path to reducing that labor cost as a percentage of revenue?
6. Healthcare AI faces a regulatory fork: some products are being classified as Software as a Medical Device (SaMD) by the FDA. How are you thinking about your regulatory posture for the coding recommendation feature specifically?
7. Describe a coding error your system made that resulted in a customer complaint or an audit finding. What happened, and what did you change?
8. Your founders have strong analytical and policy backgrounds but limited clinical backgrounds. Who on your team or advisory board provides clinical validation for your coding recommendations?
9. EHR integration is table stakes but also a graveyard for health IT startups. What is your current Epic integration status, and what does that pathway look like to get into the App Orchard?
10. If Microsoft/Nuance offered a partnership that gave you distribution through their existing DAX customer base in exchange for white-labeling your coding layer, would you take it — and what would make you say yes or no?
