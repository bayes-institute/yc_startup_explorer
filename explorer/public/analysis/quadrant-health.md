# Quadrant Health — Investment Memo

**Batch:** W21 (Winter 2021) | **Stage:** Series A-range (5+ years post-YC) | **Team:** 8 | **Location:** New York City, NY
**Tagline:** Analyzing EHR and messaging data to predict disease before it occurs

---

## 1. Industry Reality and Underlying Pain

Healthcare in the United States operates on a foundational flaw: it is a reactive system dressed up with preventive language. Patients see physicians when something goes wrong, not when computational evidence suggests something is about to go wrong. The data to detect deterioration before it becomes a clinical event has existed for years inside electronic health records — encounter notes, lab trends, medication histories, care gaps, and communication logs — but it sits siloed, unstructured, and largely unused for prospective risk identification.

The operational burden compounds the clinical problem. Providers, payers, and life sciences organizations simultaneously struggle with administrative work that consumes an estimated 30-40% of clinical staff time: prior authorizations, referral coordination, patient outreach, benefits verification, and documentation. This administrative overhead is not just costly; it delays care. The average prior authorization takes 4-7 days. Missed follow-up calls go unreturned for weeks. The result is a healthcare system that is technically sophisticated in its diagnostics and therapeutics but functionally clumsy in its operations.

Quadrant Health's founding thesis addresses both dimensions simultaneously: use AI to mine the EHR and patient communication data that already exists to surface disease risk earlier, while also deploying that same AI layer to execute the operational tasks that currently require human coordination.

---

## 2. Why This Problem Deserves a Company Now

Several forces created the 2021 window that Quadrant entered — and those forces have only accelerated since:

First, EHR adoption reached near-universal penetration in US hospitals and large practices following Meaningful Use mandates. By 2021, the data was there; the question was whether AI could extract signal from it at clinical-grade reliability.

Second, FHIR API standardization driven by the 21st Century Cures Act began mandating data interoperability, making it possible to build a product that works across Epic, Cerner, athenahealth, and other EHRs without custom ETL for each system. This dramatically reduced the integration cost for health IT startups.

Third, voice AI and large language models reached sufficient quality that AI-initiated patient communication calls — previously robotic and easily ignored — became genuinely conversational, improving engagement rates and reducing the cost of patient outreach by an order of magnitude.

The combination of accessible data, mandated interoperability, and capable AI created a tractable product opportunity in 2021 that was not present in 2018.

---

## 3. What Customers Did Before

Providers managing chronic disease populations historically used risk stratification tools embedded in the EHR (e.g., Epic's predictive models) or bolted-on population health management platforms (Arcadian, Innovaccer, Healthjump). These tools produced risk scores that sat in dashboards no one had time to act on, because acting on a risk score required a human to initiate outreach — scheduling a call, sending a letter, or flagging a chart for a care manager.

Payers used claims-based risk models (HCC coding, HEDIS gap analysis) that are inherently retrospective — they reflect last year's costs and diagnoses, not this week's clinical trajectory. A patient whose labs are trending toward kidney failure in March does not appear on a payer's high-risk list until they are admitted for dialysis in November.

Life sciences organizations used CROs and site management organizations for patient identification and recruitment, a process that is slow, expensive, and geographically constrained. Finding the right patients for a clinical trial typically takes 12-18 months and accounts for 30% of trial costs.

The common thread across all three customer segments is that they had data that implied risk but lacked the AI infrastructure to act on that risk at the pace and scale the data demanded.

---

## 4. Product Mechanics

Quadrant Health's product operates as an AI workforce layer embedded into the healthcare organization's existing EHR and communication infrastructure:

- **EHR and messaging data ingestion:** The platform reads structured and unstructured EHR data — encounter notes, labs, medication lists, care gaps, secure messages — across the EHR systems the customer already uses.
- **Predictive disease risk modeling:** The AI identifies patients at elevated risk for specific conditions or near-term events (hospitalization, medication non-adherence, chronic disease progression) before those events are clinically apparent.
- **Voice AI outreach:** AI voice agents proactively contact patients identified as high-risk, conducting conversations that range from appointment scheduling and medication adherence checks to symptom triage and social determinant screening.
- **Agentic workflow execution:** Beyond voice, the platform executes administrative workflows autonomously — prior authorization drafting, referral coordination, care gap closure documentation — reducing the manual burden on clinical and administrative staff.
- **EHR-native operation:** The product runs inside the EHR systems the care team already uses, reducing the adoption friction of asking staff to use a new tool.

The value proposition is closing the loop: predict who needs action, take the action autonomously, and document the outcome back into the clinical record.

---

## 5. Key Wedge and Differentiation

Quadrant's differentiation is the combination of predictive intelligence and autonomous action in a single platform, operating natively within existing EHR workflows.

Most competitors do one or the other: risk stratification platforms identify who needs intervention but leave the intervention to humans. Patient engagement platforms execute outreach but do not originate from a predictive model. Practice management platforms handle operations but do not have disease prediction capability.

The wedge also includes data depth. Reading EHR messaging data — not just structured claims or lab values but the actual clinical communication between providers and patients — provides signals that claims-based competitors cannot see. A patient who sends their care manager three messages about medication side effects in two weeks is at very different risk than the same patient's claims profile would suggest.

After five years in market, Quadrant should have a compounding data advantage: every patient interaction logged by the voice AI and every workflow executed by the agentic layer becomes training signal that improves prediction accuracy and workflow reliability for the next patient.

---

## 6. Customer Profile

Three customer segments are addressable:

- **Providers (primary care, specialty practices, health systems):** The immediate buyer is a CMO, VP of Population Health, or COO. Value is framed around quality metrics (HEDIS scores, Stars ratings), staff efficiency, and patient outcomes.
- **Payers (health plans, managed care organizations):** The buyer is a VP of Care Management or Medical Director. Value is framed around medical cost reduction through earlier intervention and administrative efficiency.
- **Life sciences (pharmaceutical companies, CROs):** The buyer is a VP of Clinical Operations or Patient Recruitment. Value is framed around trial enrollment speed and patient identification accuracy.

The provider segment is likely the initial wedge given direct EHR access; payers and life sciences represent expansion with larger average contract values.

---

## 7. Business Model and Pricing

No public pricing is available. The most likely model for a healthcare AI company at this stage is:

- **Per-member-per-month (PMPM) for payer contracts:** Standard in population health management; pricing typically $1-10 PMPM depending on intervention intensity.
- **Annual SaaS fee for provider organizations:** Sized by patient panel or number of providers, typically $50K-500K per year for a mid-size practice or health system.
- **Per-patient or milestone-based for life sciences:** Clinical trial recruitment is often fee-for-patient-enrolled or time-and-materials.

The healthcare AI space generally requires 6-18 month sales cycles, particularly for health systems and payers, which is consistent with an 8-person team still building the business five years post-founding.

---

## 8. Competitive Landscape

The market is active and increasingly crowded:

- **Population health management:** Innovaccer, Arcadian Management Services, Lightbeam Health — established players with large data networks but slower AI integration.
- **AI voice and patient engagement:** Nuance (Microsoft), Notable Health, Syllable — well-funded competitors with significant enterprise deployments.
- **Agentic healthcare AI:** Corti, Nabla, Abridge — focused on clinical documentation and ambient AI, overlapping with operational workflow automation.
- **Payer-focused analytics:** Clarify Health, Apixio, Cotiviti — strong in retrospective analytics and claims processing but weaker in prospective real-time intervention.

Quadrant's positioning — predictive plus agentic plus EHR-native across all three customer segments simultaneously — is differentiated on paper. The risk is that trying to serve providers, payers, and life sciences with a team of eight spreads resources thin and prevents the depth of product investment needed to win a category outright.

---

## 9. Expansion Path

A credible expansion path for Quadrant runs as follows:

- **Near-term:** Deepen penetration in one provider segment (primary care or specialty), using demonstrated clinical outcomes (disease caught earlier, hospitalizations avoided) to build reference customer base.
- **Medium-term:** Use provider relationships as a data bridge into payer contracts. Payers pay for the same AI layer that providers use, but payers fund it as a care management service, improving unit economics.
- **Long-term:** The data asset — millions of patient-level predictions, voice interaction logs, and workflow outcomes — becomes a proprietary signal source that could support real-world evidence generation for life sciences, a much larger revenue opportunity.

The company could also expand internationally, particularly into markets with integrated payer-provider systems (NHS in the UK, private insurers in Germany) where the administrative fragmentation is lower and the AI layer can operate with less EHR integration complexity.

---

## 10. What Is Missing from Public Data

Critical questions that cannot be answered from public sources:

- What is the company's current ARR and growth rate? Five years post-YC with eight people suggests either slow revenue traction or intentional pace-setting in a regulated market.
- What specific disease states or clinical use cases have generated the clearest customer outcomes? Demonstrating that the AI caught something clinically meaningful — not just that it made outreach more efficient — is the proof point that changes sales conversations.
- How does the company handle HIPAA, BAAs, and the data governance requirements of health system IT departments? This is often the real bottleneck, not the AI.
- Is the voice AI product generating independent revenue, or is it bundled with the analytics platform?
- What is the retention and expansion rate within existing customers? In healthcare AI, the hardest part is getting adopted; the second hardest is getting used consistently.

---

## 11. Founder Interview Questions

1. You have been building for five years. What does the customer portfolio look like today — can you share the number of customers, approximate ARR, and which of the three segments (providers, payers, life sciences) has generated the most traction?

2. What is the most clinically significant outcome you can point to — a specific case where Quadrant's prediction led to an intervention that demonstrably improved a patient outcome or prevented a hospitalization?

3. EHR integration is famously painful. How are you handling the integration layer across Epic, Cerner, and athenahealth — are you using FHIR APIs exclusively, and what does onboarding a new customer actually look like in terms of time and engineering resources?

4. How does HIPAA compliance and data governance work in your architecture? Who owns the data, and how do you handle patient consent for AI-driven outreach?

5. Your voice AI is doing proactive outreach — what are the patient opt-out rates, and have you encountered any regulatory pushback from state insurance commissioners or CMS about AI-initiated patient contact?

6. The disease prediction use case requires your model to be accurate enough that clinicians trust and act on it. What is the validation data behind your predictions, and have you published or shared outcomes data with clinical reviewers?

7. You are serving providers, payers, and life sciences simultaneously. Which segment is the core business, and how do you prevent the product roadmap from fracturing across three different buyer priorities?

8. Who are your two or three most dangerous competitors, and what is the honest reason a sophisticated buyer should choose Quadrant over them?

9. What does the typical sales cycle look like — from first conversation to signed contract to live deployment — and what is the single biggest bottleneck in that process?

10. Where do you expect the company to be in 24 months, and what would have to be true about product, revenue, and team for you to have achieved that?