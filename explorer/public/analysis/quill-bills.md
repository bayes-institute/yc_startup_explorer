# Quill Bills — Investment Memo

**Batch:** S23 (Summer 2023) | **Stage:** Seed (3 years post-YC) | **Team:** 3 | **Location:** San Francisco, CA
**Tagline:** AI-Powered Medical Billing

---

## 1. Industry Reality and Underlying Pain

Medical billing is one of the most economically consequential administrative processes in the United States, and it is operationally broken in ways that have been documented for decades without being fixed. Private practice physicians and small medical groups typically outsource billing to third-party billing companies or hire in-house billers — a workforce that is expensive, error-prone, and increasingly difficult to recruit and retain. The American Medical Association estimates that administrative costs consume 34 cents of every healthcare dollar, and billing and insurance-related costs represent the largest single component of that overhead.

The specific failure modes are well-known: coding errors that result in underpayment or claim rejection, failure to verify patient eligibility before service delivery, delayed submission that causes claim timekeeping issues, poor denial management that results in revenue simply left on the table, and inability to track the full revenue cycle in real time. Denial rates across the industry average 5-10%, but practices with inadequate billing infrastructure see denial rates of 20-30%, with a significant fraction of those denials never successfully appealed. For a private practice generating $2M in annual revenue, that can represent $200,000-400,000 in recoverable revenue going uncaptured.

The problem is also getting harder. Payer contracts are more complex. Prior authorization requirements have expanded dramatically. ICD-10 code sets are larger and more specific. A biller who was competent five years ago needs continuous training to remain competent today. And the labor market for experienced billers tightened significantly post-pandemic, driving up wages while the supply of experienced billing staff stagnated.

---

## 2. Why This Problem Deserves a Company Now

Three specific forces converged in 2023 to make this the right moment for an AI-native billing company:

First, large language models reached sufficient capability to read and interpret superbills, progress notes, and clinical documentation accurately enough to assign CPT and ICD-10 codes with meaningful reliability. Coding had previously resisted automation because it requires reading clinical context, not just pattern-matching keywords. The generation of LLMs that emerged in 2022-2023 crossed a threshold where clinical note interpretation became tractable.

Second, the 837P electronic claim format, ERA (Electronic Remittance Advice) processing, and 270/271 eligibility checking are all standardized EDI transactions — structured data that AI can process reliably at scale. The automation of the mechanical parts of billing (claim submission, eligibility verification, ERA posting) had been achievable for years but required significant infrastructure investment. Cloud services and modern API ecosystems reduced that infrastructure cost to something a small team could build.

Third, private practices are under increasing financial pressure from rising costs, stagnant reimbursement rates, and competition from hospital systems and PE-backed practice aggregators. A billing solution that demonstrably increases revenue capture and reduces administrative overhead addresses an existential financial concern, not just a convenience.

---

## 3. What Customers Did Before

Private practice physicians and small medical groups historically managed billing through one of three models:

- **In-house billing staff:** One or two billers employed directly by the practice, responsible for the full billing workflow. Expensive in terms of salary and benefits; creates key-person risk when the biller leaves; difficult to scale when practice volume grows.
- **Third-party billing companies:** Outsourced to a revenue cycle management company that charges either a percentage of collections (typically 5-8%) or a flat monthly fee. Quality varies enormously; many billing companies are themselves understaffed and rely on offshore labor; practices often feel they lack visibility into what is happening with their claims.
- **Hybrid EHR billing modules:** Some EHRs (Practice Fusion, Kareo, Modernizing Medicine) include billing features, but these are typically limited to claim submission and basic reporting, not intelligent denial management or AI-driven coding.

The pain across all three models is consistent: lack of transparency, inability to scale, human error in coding, slow denial appeal cycles, and a general sense that the practice is leaving money on the table but cannot easily quantify how much.

Medical MSOs (Management Services Organizations) — which manage billing and administrative functions for networks of practices — face the same problems at larger scale: they have billing operations that are labor-intensive, inconsistently quality-controlled, and slow to respond to denial spikes.

---

## 4. Product Mechanics

Quill Bills operates as an AI-native RCM platform that replaces or substantially augments the in-house or outsourced billing function:

1. **Data ingestion:** Providers drag-and-drop paperwork or sync encounters directly from their EHR on a schedule. The platform accepts both document uploads (superbills, progress notes) and structured EHR data.

2. **Extraction and structuring:** Every ingested document is parsed into structured data — encounters, patient demographics, and insurance plans are extracted from unstructured clinical and administrative text.

3. **Auto-coding:** The AI reads superbills and progress notes and assigns CPT codes (procedure billing codes) and ICD-10 codes (diagnosis codes) with payer-specific code conversion rules applied automatically. This is the highest-value and technically hardest step — accurate coding is the primary driver of claim acceptance and reimbursement rate.

4. **Eligibility verification:** Real-time 270/271 EDI transactions check patient insurance eligibility before claim submission. If automated checking fails, an AI phone agent makes the eligibility call as a fallback — replacing a task that previously required a staff member to be on hold with an insurance company.

5. **Claim submission:** Clean 837P electronic claims go out in one click, individually or in bulk. Claims that are flagged as potentially problematic are held for human review before submission — the system is explicit that it does not auto-submit blind, which is important for maintaining provider trust and regulatory compliance.

6. **ERA posting and denial management:** Electronic Remittance Advices post automatically through configurable rules. Denied claims route to a denial workbench where they can be worked systematically. Patient balances are rolled into statements.

The end state is a system that performs most of a skilled biller's job autonomously, with human oversight concentrated on edge cases and disputed claims.

---

## 5. Key Wedge and Differentiation

Quill Bills' wedge is end-to-end automation with human-in-the-loop safeguards, specifically designed for the private practice context where billing errors have direct financial consequences and provider trust is paramount.

The key technical differentiator is the auto-coding step. Assigning accurate CPT and ICD-10 codes from clinical documentation requires understanding clinical context — the reason a visit happened, the procedures performed, the diagnoses established — not just keyword matching. Getting this right is where human billers spend most of their cognitive effort, and where AI has historically underperformed. Quill Bills' bet is that current LLM capability crosses the threshold for reliable clinical note interpretation, at least for common procedure and diagnosis types.

The payer-specific code conversion rules component is also differentiated: different payers have different rules about which codes they accept, which code combinations trigger review, and which codes require modifiers. Encoding these payer-specific rules into the AI reduces rejection rates in ways that generic coding AI cannot.

The denial management workbench positions Quill Bills as a revenue recovery tool, not just a billing efficiency tool — the latter is a nice-to-have, the former is existential for practices that are currently losing 10-20% of revenue to unworked denials.

---

## 6. Customer Profile

Primary customers are private practice physicians across specialties — primary care, internal medicine, psychiatry, physical therapy, and similar — who either have inadequate in-house billing capacity or are paying a percentage-of-collections billing company that is underperforming.

Secondary customers are medical MSOs that manage billing operations for multiple practices. MSOs are particularly attractive because a single MSO relationship can provide access to dozens or hundreds of practice billing accounts, creating economies of scale for both the customer (shared billing infrastructure) and Quill Bills (one integration point, multiple practices).

The ideal Quill Bills customer has: recurring, predictable procedure codes (not surgical outliers or complex hospital billing), a practice volume of 100-2,000 encounters per month, and current billing costs of $2,000-20,000 per month against which Quill Bills can compete on price while demonstrably recovering more denied claims.

---

## 7. Business Model and Pricing

Medical billing companies traditionally charge a percentage of collections (5-8% is common) or a flat monthly fee. Quill Bills almost certainly prices on a similar model — either percentage of collections or a flat SaaS fee — since that is the frame of reference buyers understand and can evaluate ROI against.

A percentage-of-collections model aligns incentives perfectly: Quill Bills only makes money when the practice makes money, and the platform's ability to reduce denials and recover claims directly increases both the practice's revenue and Quill Bills' take.

At current team size (3 people), the operational leverage of the AI-native approach is the core business thesis: one human-equivalent billing function deployed as software can serve dozens of practices simultaneously, without the per-biller staffing costs of a traditional RCM company. The gross margin opportunity is substantially better than a traditional billing company if the AI actually performs the work.

---

## 8. Competitive Landscape

The medical billing market is large ($15-20B in annual RCM services revenue) and competitive:

- **Traditional RCM companies (Athena Collector, Kareo, AdvancedMD):** Large, established, deeply embedded in EHR workflows. Moving slowly toward AI integration; better positioned for large practice groups and hospitals than small private practices.
- **AI-native RCM platforms (Waystar, Omega Healthcare, nThrive):** Primarily serving larger organizations; have significant AI investment but not as focused on private practice or AI-native autonomous billing.
- **Physician billing services (local and regional billing companies):** Numerous, fragmented, often offshore or hybrid; compete on price but not on technology quality. The primary competition for private practice dollars today.
- **EHR-integrated billing (Modernizing Medicine, Kareo/Tebra):** Embedded billing modules that are convenient but limited; practices already using these EHRs are the most natural customers for a Quill Bills integration.

The competitive risk is that large EHR platforms (Epic, athenahealth) embed better AI billing directly into their workflows, reducing the need for an independent billing platform. Epic in particular has been building revenue cycle AI capabilities; if they achieve meaningful auto-coding accuracy, small practices already on Epic may not see a compelling reason to add Quill Bills.

---

## 9. Expansion Path

- **Near-term:** Depth in one or two specialty verticals where procedure and diagnosis code sets are manageable (primary care, psychiatry, physical therapy) before attacking more complex specialties (surgery, interventional cardiology).
- **Medium-term:** MSO partnerships that provide multi-practice account access. A single MSO integration could represent 10-50 practice accounts, dramatically accelerating customer acquisition.
- **Long-term:** Full RCM platform expansion — add patient payment processing, patient financing, payer contract analytics, and practice financial reporting to create a comprehensive financial operations layer for private practices.
- **Geographic expansion:** International markets where private practice billing is similarly fragmented (UK private pay, Australia, Canada private billing) could be addressable once the US product is mature.

---

## 10. What Is Missing from Public Data

- Revenue and customer count are not available. Three years post-YC with a three-person team could indicate either focused, lean growth or a challenging traction environment.
- Coding accuracy rates are not published — this is the critical performance metric. What percentage of claims submitted by Quill Bills are accepted on first submission, and how does that compare to the national average?
- The denial recovery rate and the typical revenue recovery per customer versus their prior billing approach would be the most compelling data for sales conversations.
- How the product handles complex billing scenarios — multiple payers, coordination of benefits, workers compensation, Medicare Advantage specifics — is unclear. The complexity of edge cases in medical billing is where automation typically breaks down.
- The relationship between the older Quill AI product (financial research assistant) that appears in earlier launches and the current medical billing focus suggests a pivot. Understanding the history of that pivot and why medical billing was chosen would clarify the founders' conviction and domain preparation.

---

## 11. Founder Interview Questions

1. The YC launch history shows an earlier product called Quill AI focused on financial research, and a later pivot to medical billing. Walk me through that transition — what did you learn from the financial research product, and what made you confident that medical billing was the right problem to attack?

2. What is your current coding accuracy rate — meaning what percentage of CPT and ICD-10 code assignments match what an experienced human coder would assign — and how do you measure and validate that accuracy?

3. What is your current ARR, and how many practices or MSOs are paying customers? What is the average revenue per customer?

4. You say the platform flags anything questionable for review rather than auto-submitting blind. What percentage of claims require human review before submission, and is that percentage decreasing over time as the AI improves?

5. How do you handle payer-specific rules — are those rules encoded manually by your team, derived algorithmically from observed claim acceptance patterns, or some combination? How many payer rule sets do you currently cover?

6. Denial management is often the highest-value part of RCM. What is the average denial rate for your customers before and after adopting Quill Bills, and what is the successful appeal rate on denials that go through your workbench?

7. The AI phone agent for eligibility verification — has this seen real usage in production, and what is the success rate compared to a human calling the payer directly?

8. What is the biggest category of billing scenario that your platform currently cannot handle reliably, and what would it take to extend coverage to that scenario?

9. Your team is three people. How are you thinking about when to hire, and what are the first two or three roles you add?

10. What would it take to convince a regional MSO managing 30 practices to move their billing operations onto Quill Bills, and what is the longest runway you have to demonstrate results before they evaluate whether to stay?