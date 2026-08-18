# Qventus -- VC Investment Memo

**Batch:** W15 | **Stage:** Growth | **Location:** San Francisco, CA | **Team:** 230 | **Founded:** 2012
**Website:** http://qventus.com | **YC Partner:** N/A

---

## 1. Industry Reality and Underlying Pain

Hospitals are among the most operationally complex institutions on earth. A large academic medical
center runs thousands of simultaneous processes across dozens of departments, 24 hours a day, with
regulatory and patient safety constraints overlaid on every decision. The decision-making
infrastructure remains a combination of whiteboard-and-clipboard workflows, pager-based alerts,
and Microsoft Excel. The result is chronic inefficiency in three forms.

First, capacity underutilization: operating rooms sitting idle between cases, staffed ICU beds
unavailable because discharge processes stall, and elective procedures cancelled due to bed
shortages. Each idle OR minute costs a hospital approximately $60-$100 in direct cost and several
multiples in foregone revenue.

Second, staff burnout from administrative overhead: nurses spending 30-40% of their time on
documentation, coordination tasks, and status-chasing rather than patient care. At a time when
healthcare faces a structural nursing shortage, administrative burden is both a retention problem
and a care quality problem.

Third, delayed or suboptimal decisions: triage decisions made without full visibility into
downstream capacity, discharge plans built on incomplete data. The fundamental problem is that
healthcare generates massive real-time data but the intelligence layer to convert it into
operational decisions in real time has been absent.

---

## 2. Why This Problem Deserves a Company Now

Qventus was founded in 2012, well ahead of the current AI wave, built on a conviction that
real-time data processing combined with behavioral science could change how hospitals operate.
What has changed since then is the maturation of the enabling technology stack -- machine learning
inference at scale, large language models that can interpret clinical text, and widespread EHR
adoption driven by the HITECH Act.

The current moment is shaped by post-pandemic financial strain. Hospitals face a dual pressure:
costs have risen sharply (labor, supply chain, inflation) while reimbursement rates from payers
have not kept pace. Margins across the industry compressed significantly through 2022-2024. CFOs
who might have deprioritized operational software during boom years are now actively looking for
platforms that demonstrably recover capacity, reduce labor expense, or improve throughput.

---

## 3. What Customers Did Before

Before platforms like Qventus, hospital operational management relied on:

- **Human coordinators and huddles:** Daily bed management meetings, charge nurse shift huddles,
  and OR scheduling coordinators managing capacity by phone and whiteboard. High labor intensity,
  low real-time visibility, decisions made on stale data.
- **EHR-native reporting:** Epic and Cerner offer dashboards and operational reporting, but these
  are primarily retrospective and require manual interpretation. They are not designed to trigger
  automated workflows or push proactive recommendations to front-line staff.
- **Manual scheduling systems:** OR scheduling ran on systems like Kronos or paper-based block
  scheduling that did not dynamically respond to day-of changes. Block utilization inefficiency
  was and remains widespread.
- **Point solutions by department:** Individual departments purchased specialized software creating
  data silos rather than an integrated operational intelligence layer.
- **Consultants:** Major health systems periodically engaged McKinsey, Advisory Board, or
  specialty consultants for process improvement. These engagements produced recommendations but
  did not create persistent operational change without a software layer to embed new processes.

---

## 4. Product Mechanics

Qventus offers an AI-based software platform that integrates with the hospital's existing EHR and
operational data sources to generate real-time recommendations and automate routine operational
decisions. The platform covers multiple care areas:

**Emergency Department:** Qventus monitors ED patient flow -- arrival rates, acuity distribution,
bed availability, physician staffing -- and proactively surfaces recommendations to charge nurses
and department managers, including predicting surge periods before they occur.

**Perioperative / OR Management:** The platform analyzes OR scheduling patterns, case duration
variances, surgeon preferences, and PACU capacity to reduce block time waste, improve
first-case-on-time rates, and optimize add-on case placement. Recovering idle OR time directly
translates to surgery revenue -- one of the highest-ROI use cases in the hospital.

**Inpatient / Bed Management:** Qventus tracks patient status across inpatient units, predicts
discharge readiness, and coordinates the discharge workflow so beds turn over faster. Reducing
average length of stay by even a fraction of a day per patient at scale has multi-million-dollar
capacity implications.

**Pharmacy:** AI-assisted recommendations for medication management workflows, reducing pharmacist
administrative burden and improving adherence to formulary protocols.

The platform's mechanism is to push recommendations through channels where staff already work --
mobile alerts, EHR-integrated notifications, dashboard views -- rather than requiring staff to log
into a separate application.

---

## 5. Key Wedge and Differentiation

Qventus's primary differentiation is depth of EHR integration and clinical workflow embedding.
Healthcare software notoriously fails when it requires staff to log into yet another system.
Qventus built its product around surfacing recommendations inside existing workflows, requiring
deep technical integration with Epic and Cerner APIs -- a capability that took years to establish
and represents a meaningful moat against new entrants.

The second differentiator is the behavioral science layer embedded in recommendation design. It is
not sufficient to surface a correct recommendation; the recommendation must be presented to the
right person at the right moment in the right format to produce a behavior change. Qventus
invested in designing recommendations that work within the cognitive constraints of healthcare
workers operating under stress.

The third differentiator is domain depth and case history across a large installed base. With over
a decade in market, Qventus has trained its models on a volume and variety of clinical-operational
data that a new entrant cannot quickly replicate.

---

## 6. Customer Profile

Qventus's core customer is a US acute care hospital or health system, typically defined by:

- **Size:** Mid-to-large (200+ bed) acute care facilities or multi-hospital health systems
- **EHR:** Epic or Cerner customers -- the EHR integration dependency implicitly filters to
  hospitals that have already made significant EHR investments
- **Financial profile:** Systems under margin pressure who have a clear CFO or COO mandate to
  recover capacity and reduce labor cost
- **Buyer:** The purchasing decision involves CMO or CNO (clinical sponsorship), CIO (technical
  approval), and CFO (financial sign-off). A complex, multi-stakeholder enterprise sale.

---

## 7. Business Model and Pricing

Qventus's pricing is not publicly disclosed. Based on the category (enterprise healthcare SaaS),
the likely structure involves annual or multi-year subscription contracts priced either per
hospital facility, per bed, or as a percentage of recoverable value created. Enterprise healthcare
software in comparable categories (patient flow, OR management) typically commands $500K-$2M+
annually per health system.

Performance-based or value-based contracting is possible -- where a portion of the fee is tied to
measured outcomes (OR utilization improvement, length-of-stay reduction, ED throughput metrics).
This model is increasingly common in healthcare software as CFOs demand demonstrated value before
committing to multi-year agreements.

---

## 8. Competitive Landscape

**LeanTaaS:** The most direct competitor, focused specifically on OR scheduling optimization
(iQueue for Operating Rooms) and capacity management. Has raised hundreds of millions of dollars,
is well-established with large health systems, and operates in exactly the same space as Qventus's
perioperative module. LeanTaaS has broader market penetration in OR scheduling specifically.

**Teletracking:** A long-standing patient flow and capacity management platform with significant
installed base. More mature than Qventus, but deeply embedded in many large health systems.

**Epic and Cerner themselves:** Both EHR giants have been adding operational intelligence features
to their core platforms. As the EHR becomes more AI-native, the risk is that hospitals ask why
they need a third-party operational AI layer on top of their EHR vendor's native capabilities.
This is the long-term platform risk that all healthcare point solutions face.

**Pieces Health / Abridge:** AI-driven care management and clinical documentation automation,
overlapping with Qventus's inpatient and capacity management modules.

---

## 9. Expansion Path

**Module depth within existing accounts:** Each new care area module (adding outpatient, pharmacy,
or patient safety to a customer that began with ED or perioperative) is an incremental contract
expansion within the same health system. Land-and-expand within large systems is the primary
near-term growth motion.

**International:** Analogous operational problems exist in NHS trusts in the UK, hospital networks
in Germany, Australia, and Canada. International expansion requires regulatory familiarity and
local EHR integration partnerships, but the underlying AI models are largely transferable.

**Outpatient and ambulatory:** As healthcare delivery shifts from inpatient to outpatient settings,
the same operational intelligence needs exist in surgical centers, urgent care networks, and
multispecialty clinic groups.

---

## 10. What Is Missing from Public Data

- **Financial performance:** ARR, revenue growth rate, net revenue retention, and gross margin are
  not publicly disclosed. At 230 employees, burn rate and path to profitability are critical.
- **Customer count and retention:** The number of health systems on contract and annual churn rate
  are unknown. Healthcare software churn can be surprisingly high given implementation complexity.
- **LeanTaaS win/loss dynamics:** Understanding how Qventus wins against LeanTaaS in competitive
  evaluations is a key diligence question.
- **Implementation complexity:** Enterprise healthcare software often has 6-18 month implementation
  cycles. Average time from contract to measurable outcome is not disclosed.
- **Current leadership:** After 13 years, the current leadership team and board composition are the
  relevant signals of trajectory, and these are not available in public materials.

---

## 11. Founder Interview Questions

1. What is the current ARR and year-over-year growth rate, and how does net revenue retention
   (expansion minus churn) compare to the prior two years?

2. LeanTaaS has built a substantial position in OR scheduling optimization and has raised
   significant capital. When you compete head-to-head with LeanTaaS, what determines who wins?

3. Epic has been expanding its operational AI capabilities. Walk me through a deal where a health
   system chose Qventus over going deeper with Epic's built-in tools, and what was their rationale?

4. What is the average implementation timeline from contract signature to first measurable outcome
   for a new health system customer, and what are the primary sources of delay?

5. At 230 employees and over a decade in market, Qventus is a mature company. What does the path
   to profitability look like -- at what revenue level does the business become cash-flow positive?

6. Describe the typical customer expansion motion: what module does a health system buy first, and
   over what time period do they typically expand to additional care areas?

7. What is the hardest module to sell into a health system -- which department is most resistant
   to AI-driven operational recommendations -- and how have you adapted the product for it?

8. How has the rise of generative AI changed your product roadmap and competitive positioning in
   the last 18 months -- are you rebuilding modules on LLM-based architectures?

9. What are the primary reasons health systems have churned from Qventus, and what has changed in
   the product or implementation approach to reduce churn in the most recent cohort?

10. If you had to identify the single biggest strategic risk to Qventus over the next three years,
    what would it be and how are you preparing for it?
