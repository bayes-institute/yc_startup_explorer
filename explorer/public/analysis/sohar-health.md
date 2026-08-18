# Sohar Health -- VC Investment Memo

**Company:** Sohar Health
**Tagline:** AI-powered insurance verification to boost patient conversion
**Batch:** YC S23
**Location:** New York City, NY
**Website:** https://www.soharhealth.com
**Status:** Active
**Team Size:** 8
**Founders:** Dr. Ashish Mandavia MD (CEO) and Lucas Gordon (CTO)
**YC Partner:** Gustaf Alstromer

---

## 1. Industry Reality and Underlying Pain

Insurance verification -- confirming that a patient has active coverage, that a provider is in-network, and that specific services are covered before rendering care -- is the economically critical gateway to almost every patient encounter in the US healthcare system. Done poorly, it generates denied claims, surprise bills, patient attrition, and significant administrative cost. Done well, it converts inquiries into booked appointments and clean claims into collected revenue.

The scale of the problem is staggering. The US healthcare system processes hundreds of millions of eligibility verification requests annually. A significant share are still performed manually -- phone calls to payer hotlines, logins to individual payer portals, and manual data entry into practice management systems. Even when electronic verification (the ANSI X12 270/271 EDI transaction set) is used, the responses are often incomplete, payer-specific in their formatting, and require human interpretation to extract actionable benefit details. Front-end RCM failures are the leading driver of claim denials, which cost the US healthcare system tens of billions of dollars annually.

For behavioral health, the problem is acutely worse. Mental health benefits are subject to complex carve-out arrangements, benefit limits that differ from medical benefits, and frequent discrepancies between what the payer reports as covered and what they actually reimburse. The stakes are high: a patient who discovers their therapist is out-of-network after weeks of treatment faces financial and therapeutic disruption simultaneously.

---

## 2. Why This Problem Deserves a Company Now

Several forces converge to make 2023 the right moment. First, the Mental Health Parity and Addiction Equity Act (MHPAEA) has driven explosive growth in behavioral health platforms and telehealth companies, creating a new class of high-volume, digitally native healthcare operators who need insurance verification at scale and lack legacy systems of large hospital systems.

Second, CMS and payers have made meaningful progress on API-based eligibility data access through the 21st Century Cures Act interoperability rules, making real-time programmatic eligibility checks more tractable than five years ago.

Third, LLM-class models are now capable of interpreting the heterogeneous, often ambiguous benefit explanations embedded in payer responses and translating them into actionable patient-facing information -- a task that previously required trained billing specialists.

Fourth, the market increasingly understands that patient conversion is a growth KPI, not just a compliance task. Digital health platforms in particular are measured on conversion funnel efficiency, making Sohar's pitch legible to both clinical and commercial stakeholders.
---

## 3. What Customers Did Before

Healthcare providers and digital health platforms handled eligibility verification through:

- **Manual portal logins:** Staff logging into individual payer portals (Availity, NaviMedix, payer portals) to pull eligibility information -- time-consuming, non-scalable, and produces inconsistent output formats
- **Phone calls to payer hotlines:** Used for complex cases or when electronic responses are ambiguous -- extremely slow, requires trained staff, and produces no structured record
- **Clearinghouse-based batch eligibility (Change Healthcare, Waystar, Availity):** Electronic but not real-time, limited interpretation of benefit details, and the Change Healthcare cyberattack in 2024 exposed the fragility of single-vendor dependency
- **EHR/PM system built-in eligibility:** Most EHR systems offer basic eligibility, but coverage is incomplete, accuracy is variable, and carve-out detection is minimal
- **In-house RCM teams:** Larger providers employ billing specialists who develop institutional knowledge of payer behavior -- expensive, hard to scale, and creates organizational single points of failure

The common failure mode: a patient believes they are covered, schedules an appointment, receives care, and only discovers the coverage issue when the claim is denied weeks later -- creating a patient relations problem on top of a revenue problem.

---

## 4. Product Mechanics

Sohar Health operates as an API-first insurance verification platform with the following capabilities:

- **Real-Time Eligibility Verification:** Connects to payers programmatically, pulls current eligibility status and benefit details, and returns structured results. Median latency of 6 seconds; 90%+ of checks returned within 30 seconds.
- **Verification of Benefits (VoB):** Goes beyond binary eligibility to extract and interpret specific benefit details -- deductibles, out-of-pocket maximums, copays, coinsurance, session limits -- in a standardized format regardless of payer response format.
- **Insurance Discovery:** Given minimal patient information, identifies active insurance coverage for patients who present as uninsured or self-pay. Disclosed 60% success rate.
- **Network Status:** Confirms whether a specific provider has an active, contracted relationship with a specific payer -- moving beyond inaccurate provider directory data to actual contract status verification.
- **Carve-Out Detection:** Identifies when behavioral health benefits are managed by a separate entity from the primary payer -- a common source of verification errors in mental health. Greater than 90% detection rate disclosed.
- **Cost Estimation:** Provides patient-facing cost estimates based on verified benefit details.

The platform integrates into existing workflows via API, embedded in EHR/PM systems, patient intake platforms, and scheduling tools rather than requiring staff to use a standalone interface.

---

## 5. Key Wedge and Differentiation

**Accuracy with speed:** The combination of 6-second median latency and 96%+ accuracy on benefit details is genuinely differentiated from existing clearinghouse-based tools. The 99% accuracy claim for eligibility determination is particularly strong if validated.

**Behavioral health specialization:** The carve-out detection capability and the specific call-out of behavioral health in the YC launch title suggest Sohar has built depth in the most complex vertical first. Winning behavioral health creates a beachhead where alternatives are worst and the need is greatest.

**Insurance Discovery:** The ability to identify coverage for self-pay patients is a revenue-generation capability, not just a cost-reduction one -- it converts patients who would otherwise be turned away into insured revenue. The 60% success rate means Sohar finds coverage for more than half of self-pay patients it checks.

**Founder credentials:** Dr. Ashish Mandavia brings clinical practice experience, health-tech entrepreneurship background, and strategy consulting -- a combination that builds trust with clinical stakeholders while maintaining commercial credibility. The clinical founder is genuinely important in healthcare sales.

**Validated outcomes:** The quoted 8x ROI within 12 months, 12% patient conversion boost, and the specific Talkiatry reference are credible third-party validation signals.
---

## 6. Customer Profile

**Primary buyers:** Outpatient clinics, specialty behavioral health practices, and digital health platforms. Talkiatry is explicitly named as a customer, suggesting they have penetrated the tech-enabled behavioral health market.

**Ideal customer characteristics:**
- High volume of insurance verification checks (hundreds to thousands per week)
- Significant self-pay or complex payer mix
- Digital-first or API-friendly infrastructure
- Operate in behavioral health, where carve-out complexity is highest and traditional tools fail most
- Measured on patient conversion and denial rate as business KPIs

**Secondary buyers:** Revenue cycle management companies and billing services that serve multiple provider clients -- becoming infrastructure they resell rather than direct provider relationships.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed, but the API-first positioning and the emphasis on volume metrics (5M+ verifications annually) suggest usage-based pricing:

- **Per-verification pricing:** A fee per eligibility check, VoB, or insurance discovery query -- directly tied to the volume and value delivered
- **Tiered subscription:** Monthly/annual contract with a base volume of verifications included, overage pricing above threshold
- **Module-based pricing:** Different rates for different products (basic eligibility vs. VoB vs. Insurance Discovery vs. Carve-Out detection)

The 8x ROI claim within 12 months frames the product as a revenue generator rather than a cost center, which supports premium pricing. A platform running 5M+ verifications annually with even 0.50-2.00 per check represents meaningful ARR.

---

## 8. Competitive Landscape

- **Waystar (formerly ZirMed/Navicure, now publicly traded):** Enterprise-grade RCM platform including eligibility; deep EHR integrations but slower to innovate and less accurate on complex behavioral health cases
- **Availity:** Payer-owned clearinghouse and provider portal; broad but designed for compliance, not conversion optimization
- **Change Healthcare (Oracle Health):** The dominant clearinghouse, severely damaged by the 2024 cyberattack, creating significant customer anxiety about single-vendor dependency and opening evaluation opportunities
- **Athenahealth:** Built-in eligibility within its PM/EHR, but limited to athena customers and weaker on behavioral health specialty
- **Ribbon Health:** Network status and provider directory accuracy; adjacent but not a direct eligibility verification competitor
- **Opkit, Nirvana, Ava (behavioral health billing AI startups):** Smaller, more focused competitors attacking the behavioral health RCM stack; the most direct competitive threats

The Change Healthcare disruption is worth emphasizing. The February 2024 attack created a structural opening for any provider of eligibility services that can credibly position as a resilient alternative.
---

## 9. Expansion Path

1. **Broaden beyond behavioral health:** The carve-out and verification accuracy capabilities translate to other specialty areas with complex benefit structures -- physical therapy, chiropractic, infusion therapy, home health.
2. **Prior Authorization:** The natural adjacency to eligibility is authorization -- confirming that a specific service will be covered before rendering it. This is an even larger administrative burden than eligibility and equally AI-addressable.
3. **Full Front-End RCM Suite:** Patient intake, insurance verification, cost estimation, prior auth, and scheduling confirmation could be bundled into a comprehensive intake platform that replaces multiple point solutions.
4. **Hospital Systems:** The enterprise hospital market is larger in dollar terms but requires longer sales cycles and deeper EHR integrations.
5. **Payer-Side:** The same AI that interprets payer responses for providers could help payers standardize and improve their eligibility response quality -- a B2B opportunity with the other side of the market.

---

## 10. What Is Missing from Public Data

- Current ARR and number of active customers
- Breakdown of revenue between behavioral health and other specialties
- Specific payer coverage (how many of the ~900 US commercial payers are in the network, and depth of integration for top 20)
- Whether the 5M annual verification claim is based on one large customer (Talkiatry) or distributed across many
- Pricing per verification and typical contract structure
- Integration depth with major EHRs (Epic, Athena, Kareo, SimplePractice)
- Accuracy methodology -- how they define and audit the 96% and 99% accuracy claims
- Fundraising status beyond YC
- Net revenue retention and expansion rates from existing customers

---

## 11. Founder Interview Questions

1. Talkiatry is cited as a reference customer achieving 8x ROI. How many customers of similar or larger scale have you landed since them, and what does the ARR concentration look like -- is Talkiatry still a dominant share of revenue?

2. The Change Healthcare outage in February 2024 disrupted eligibility verification for thousands of providers. How did that event affect your pipeline and how are you positioning Sohar as a resilient alternative?

3. You claim 99% accuracy for eligibility determination and 96% for benefits details -- those are exceptional numbers. How are you measuring accuracy, against what ground truth, and what is the failure mode in the remaining 1-4% of cases?

4. Insurance Discovery is a product capability that most competitors do not have. What is the technical mechanism -- are you hitting specific payer APIs, working with data aggregators like Experian Health, or doing something proprietary -- and how sustainable is that data access?

5. The behavioral health carve-out problem requires knowing not just what the primary payer says but whether a separate behavioral health managed care organization controls the benefit. How did you build that carve-out detection, and how do you keep it current as carve-out arrangements change?

6. As a clinician, you have direct insight into how verification errors affect patients -- particularly vulnerable behavioral health patients. How has that clinical perspective shaped product decisions in ways a non-clinical founder would have missed?

7. Prior authorization is the obvious next product. What would it take to build a credible prior auth solution, and is that on your roadmap?

8. Your current integration approach appears to be API-first. How do you integrate with providers whose practice management systems do not have modern APIs -- do you have a portal-based fallback, and what percentage of your target market requires one?

9. Healthcare AI companies face significant scrutiny around HIPAA compliance and liability if verification errors lead to denied claims or patient harm. What is your contractual posture around accuracy -- do you offer SLAs, indemnification, or any outcome guarantees?

10. You have a team of 8 with dual founders -- a clinical CEO and a technical CTO. How are you thinking about the next key hires, and is the bottleneck currently in sales, engineering, or product?
