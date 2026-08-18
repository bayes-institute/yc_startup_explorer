# Careforce -- VC Analyst Investment Memo

**YC Batch:** F24 | **Location:** San Francisco, CA | **Category:** Health Tech / Healthcare AI / Care Coordination Automation
**Team:** 9 | **Founded:** 2024 | **Website:** careforce.ai
**Data Confidence:** High -- Founder credentials are unusually strong and verifiable (UHC/Optum AI leadership, 4 health AI patents, 2 healthcare AI exits, Masters in Clinical Informatics from Northwestern); specific product metrics are disclosed on the website (80% conversation-to-booking rate, 29 languages, 6x ROI, 50+ scripts); the YC launch post and product pages provide substantive detail.

---

## Industry Reality and Underlying Pain

Healthcare organizations across the United States -- health systems, ACOs, physician groups, specialty practices, FQHCs, and value-based care organizations -- are drowning in coordination work. Every patient interaction that is not a direct clinical encounter involves some form of administrative communication: scheduling, reminders, pre-visit instructions, post-visit follow-ups, chronic disease check-ins, screening outreach, care gap closure, and onboarding. This work is executed by call center staff, medical assistants, and care coordinators who are among the most burned-out personnel in healthcare -- responsible for hundreds of patient touchpoints per day across disconnected systems and inconsistent data.

The structural problem has intensified as the US healthcare system has shifted toward value-based care models. Under Medicare Advantage, MSSP ACO contracts, and Stars rating programs, providers bear direct financial risk for patient outcomes and quality metrics (HEDIS measures, CAHPS scores, preventive care completion rates). Closing care gaps -- ensuring diabetic patients complete annual eye exams, hypertensive patients schedule follow-ups, cancer screening rates meet thresholds -- has become a financial imperative, not merely a clinical aspiration. But closing care gaps at scale requires proactive outreach at volumes that most healthcare organizations cannot achieve with existing staff, and traditional automation tools (IVR systems, batch SMS) achieve completion rates too low to move the needle.

## Why This Problem Deserves a Company Now

Voice AI has crossed a practical deployment threshold: AI callers now achieve sufficient naturalness and comprehension that patients complete conversations without significant dropout. Careforce claimed 80% conversation-to-booking rate -- if accurate -- represents a step-change from prior IVR and robocall technology, which typically achieves 20-40% task completion. Additionally, the financial pressure from value-based care contracts has created urgent, budget-ready buyers who are actively seeking solutions to care gap closure at scale. The F24 timing positions Careforce in front of a healthcare AI procurement cycle that opened in 2024-2025 and is accelerating.

## What Customers Did Before

Healthcare organizations used human call center staff -- often outsourced to offshore BPOs -- to conduct patient outreach. Automated IVR systems handled appointment reminders but not scheduling or multi-turn conversations. Point solutions like Phreesia (patient intake), Luma Health (appointment reminders), and Klara (two-way asynchronous messaging) addressed isolated parts of the problem but required staff to act on patient responses. None offered end-to-end autonomous execution from patient list identification through confirmed booked appointment. The result: care gaps remained open, staff remained overloaded, and outreach was inconsistent.

## Product Mechanics

Careforce deploys an AI workforce model with two publicly named agents:

**Angelica -- AI Care Coordinator**
- Ingests a patient outreach list (care gap closure targets, screening-due patients, post-discharge follow-up lists)
- Autonomously contacts patients via phone, text, email, and physical mail
- Conducts natural-language conversations in 29 languages, adapting to patient responses in real time
- Schedules appointments directly into the practice scheduling system
- Claims 80% conversation-to-booking closing rate and access to 50+ pre-built outreach script templates across care gap and visit types
- Requires no EHR integration -- agents navigate existing tools as a human operator would

**David -- AI Data Analyst**
- Provides a conversational query interface for staff to interrogate patient data
- Pulls data via API connectors and UI-based data extraction
- Performs auto-matching logic for data reconciliation across disconnected systems
- Enables continuous monitoring of operational metrics without requiring a dedicated analyst

A key differentiator is the no-integration-required claim: agents navigate existing scheduling systems and EHRs through UI automation rather than requiring custom API integrations, dramatically reducing deployment time from months to days.

## Key Wedge and Differentiation

The no-integration claim is the most strategically provocative element of the product. If Careforce agents genuinely operate by navigating existing EHRs (Epic, Athenahealth, eClinicalWorks, Kareo) and scheduling systems through computer-use/browser automation rather than requiring API integrations, the deployment barrier collapses. This is the primary technical risk to validate in diligence, but if real, it is a durable moat: competitors must either build deep, expensive, EHR-specific API integrations or replicate the computer-use approach.

The 29-language capability is a genuine differentiator for urban and safety-net healthcare organizations serving diverse patient populations. The 50+ pre-built outreach script library eliminates custom development for most standard use cases and accelerates time-to-value.

The founder background is unusually strong for a seed-stage company: 14+ years leading AI at United Healthcare and Optum, 4 health AI patents, and 2 prior healthcare AI exits provide both domain depth and credibility in enterprise procurement conversations.

## Customer Profile

The product targets organizations across the care continuum -- language encompassing health systems, ACOs, primary care groups, specialty practices, and potentially payers. The value-based care orientation -- care gap closure, HEDIS measure improvement, Stars rating enhancement -- points most specifically to Medicare Advantage plans, MSSP ACOs, and large primary care groups as the highest-value buyers. Healthcare BPOs and outsourced call centers are also a plausible channel partner or customer.

## Business Model and Pricing

Not publicly disclosed. Given the call center automation positioning and ROI framing (6x ROI, 3x faster care coordination), per-usage pricing -- cost per call, cost per booking, or cost per care gap closed -- would align Careforce economics with customer value and create a natural land-and-expand motion tied to outreach volume. Enterprise SaaS contracts with performance-based components (shared savings from improved Stars ratings, cost savings relative to equivalent BPO staffing) are increasingly common in healthcare AI and would align incentives appropriately.

## Competitive Landscape

- **Luma Health** -- appointment reminders and patient engagement; not autonomous outreach; requires staff action on responses
- **Phreesia** -- intake automation; outbound is not its focus
- **Klara** -- asynchronous messaging; not AI callers; requires patient to initiate or staff to act
- **Notable Health** -- AI for healthcare operations; more focused on EHR automation than outbound patient engagement
- **Hyro** -- conversational AI for healthcare; earlier-generation technology, less autonomous
- **Artera (Solutionreach)** -- patient communication platform; not autonomous
- **Nuance/Microsoft DAX** -- ambient clinical documentation; different workflow entirely
- **Human offshore BPO call centers** -- the largest competitor in dollar terms; the status quo that Careforce is replacing

No competitor publicly claims an 80% booking rate or 29-language capability for autonomous AI outreach in healthcare. The founder credibility from prior exits and UHC/Optum leadership likely accelerates enterprise trust in procurement.

## Expansion Path

1. **Deepen in value-based care** -- land in care gap closure with Medicare Advantage and ACO customers where ROI is most quantifiable against Stars ratings and shared savings contracts
2. **Specialty practice expansion** -- oncology, cardiology, and endocrinology have intensive follow-up cadences and high care gap financial consequences
3. **Payer-side use cases** -- member engagement, preventive care outreach, prior authorization communication, and chronic disease management programs for health plan members
4. **David analytics expansion** -- move from reactive data querying to predictive prioritization: which patients to call first, which gaps have highest financial or clinical risk if unclosed
5. **International expansion** -- NHS UK, Australian Medicare, Canadian provincial health authorities face the same structural coordination problem in systems with preventive care financial incentives
6. **Platform and API** -- allow health systems to embed Careforce as the autonomous outreach layer within their existing EHR and care management platforms

## What Is Missing from Public Data

- Revenue or ARR since the F24 batch
- Names and profiles of current customers -- particularly whether any are health systems or large medical groups vs. smaller practices
- Technical evidence for the no-integration-required claim -- what specifically underlies the UI navigation capability (computer-use AI, RPA, screen scraping)
- Precise definition of the 80% booking rate -- is it measured per outreach attempt, per conversation started, or per completed conversation
- Independent validation of the 6x ROI figure and methodology
- Retention and churn data from the first 12+ months of operation
- Current customer count and distribution by organization type

## Founder Interview Questions (10 questions)

1. Walk me through one live customer experience with Angelica -- which care gaps are being closed, what was their booking rate before vs. after Careforce, and what are they paying?
2. The no-integration-required claim is striking -- how exactly do the agents navigate existing scheduling systems and EHRs? Is this browser-based computer-use AI, RPA, screen scraping, or a combination?
3. How precisely is the 80% conversation-to-booking closing rate defined -- what is the denominator (outreach attempts, answered calls, conversations started, conversations completed)?
4. Given your background leading AI at United Healthcare and Optum, are any of your early customers organizations from those networks or adjacent to them?
5. What is your current ACV, and how does the sales cycle differ for a health system vs. a physician group vs. an ACO?
6. Healthcare autonomous AI raises significant HIPAA and patient liability questions -- how do you structure the compliance and liability dimensions of autonomous patient communication contractually?
7. What happens when Angelica schedules an appointment that the clinical system subsequently needs to cancel or reschedule -- how do error cases propagate and how are they resolved without creating patient trust issues?
8. What is your ARR today relative to the F24 batch start, and what has been the single biggest growth driver?
9. If Epic launches an autonomous patient outreach product built natively into their scheduling system, how does your competitive position evolve?
10. The 29-language capability -- which specific languages have been tested in production at scale, and what is the accuracy gap between English and the next most-used language in your customer base?
