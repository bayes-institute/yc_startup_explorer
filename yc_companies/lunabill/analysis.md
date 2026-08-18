# LunaBill -- VC Investment Memo

**Batch:** F25 | **Stage:** Seed | **ARR:** $764K contracted ($428K live) | **Team:** 4 | **Location:** San Francisco
**Tagline:** AI Voice callers for healthcare billing teams.
**Group Partner:** Aaron Epstein

---

## 1. Industry Reality and Underlying Pain

The US healthcare revenue cycle management (RCM) industry represents $50B+ in annual spend, yet it operates largely as it did in the 1990s: billers sit on hold with insurance payers, portal-hop across dozens of logins, manually draft appeal letters, and chase claims through a bureaucratic maze designed by payers to make collection difficult and expensive.

The structural problem is threefold. First, the volume of claims has grown steadily while the manual workforce required to process them has not scaled proportionally. Insurance claim follow-up calls consume 80% of a billing team's daily workload, with each call averaging 30 minutes on hold or navigating IVR systems. Second, the economics of claim recovery make large swaths of the AR book unworkable at manual unit costs. Reworking a denied commercial claim costs $63.76 on average per Premier Inc. ($43.84 across all payers). At that cost-per-touch, billing teams rationally triage and let the long tail rot -- which is why, per the Change Healthcare Revenue Cycle Denials Index, 65% of denied claims are never reworked at all. Third, US hospitals collectively lose billions annually to this unworked revenue: claims that were valid but simply not pursued because the economics of manual follow-up did not pencil.

The consequence falls disproportionately on smaller and rural hospitals. When a local hospital is destabilized by unrecovered revenue, patients face longer travel distances for care. The staffing problem is particularly acute post-COVID: clinical and administrative labor costs have risen sharply while reimbursement rates have not kept pace, compressing margins that were already thin.

---

## 2. Why This Problem Deserves a Company Now

Voice AI has reached a quality threshold where it can reliably navigate IVR systems, hold for live payer agents, and conduct structured claim status conversations -- tasks that were not automatable at commercial quality even two years ago. This is the technical precondition that unlocks the entire LunaBill product thesis.

Beyond voice capability, agentic AI frameworks now support multi-step reasoning across portals, calls, denial codes, and resubmission logic. Each step in claim resolution previously required a human with judgment; the combination of voice AI and reasoning agents enables the full workflow to be automated rather than just individual steps.

On the demand side, healthcare is under severe financial pressure. CFOs and revenue cycle VPs are receptive to tools with concrete, quantified ROI, particularly tools with no upfront cost and aligned incentive structures. Performance-based pricing removes the budget friction that buries enterprise software pitches in prolonged procurement cycles.

Finally, EHR integrations (Epic, Cerner, GoRev) and clearinghouse APIs (Waystar, Availity) have matured to the point where a small team can integrate into major health systems within 48 hours rather than months -- compressing the trial and adoption timeline dramatically.


---

## 3. What Customers Did Before

- **Manual billers on hold:** The baseline state. A biller calls the payer, waits 22 minutes on average, navigates the IVR, reaches a live rep, captures the claim status, and moves to the next claim. Throughput is completely constrained by headcount and hold time.
- **RPA bots:** Replayed a fixed sequence of screen clicks to automate portal checks. Failed when portals changed (which is constant), could not make phone calls, could not read unstructured denial codes, and required ongoing maintenance by specialized RPA developers. High implementation cost, brittle in practice.
- **Offshore billing teams (BPO):** Moved labor cost offshore but did not change the ceiling: throughput still tracked headcount, quality and turnaround depended on offshore team consistency, and communication overhead added friction. Cost savings were real but scalability remained linear.
- **Collection agencies:** Engaged only after claims had aged significantly, taking a large percentage (often 25-35%) of recovered revenue. Left money on the table by definition since agencies only touch the oldest, hardest claims.
- **Denial management software:** Provided dashboards and workflow routing but still required billers to do the actual calling, portal work, and appeal drafting. Automated the logistics, not the work.

---

## 4. Product Mechanics

LunaBill deploys a coordinated team of 13 specialized AI agents that work the full AR queue from claim identification through payment posting.

**Voice calling:** Luna places real calls to payer phone lines, navigates IVR systems, holds for live representatives, and captures claim status, reference numbers, and next-action information. Across the LunaBill portfolio (trailing 30 days), the system handles 90,000+ payer interactions per month without any staff time spent on hold.

**Portal retrieval:** Luna logs into payer portals including Availity, Waystar, and payer-specific portals to retrieve claim status, eligibility, and remittance data. When portals cannot answer, the system automatically falls back to voice calls.

**Denial handling and appeals:** Luna reads denial reason codes, classifies the root cause, drafts the appeal with payer-specific supporting detail, attaches relevant documentation, and files it through the clearinghouse.

**Claim resubmission:** Corrects payer ID errors, coordination-of-benefits issues, and other fixable problems, then resubmits through the existing clearinghouse and tracks to resolution.

**EHR integration:** Operates inside Epic, Cerner, GoRev, Waystar, and Availity. No new software for billers to learn. Agent actions write back as structured notes with full audit trails.

**Compliance and security:** HIPAA compliant, SOC 2 Type II certified, BAA executed in under a day. Public trust center at trust.lunabill.com.

**Reference case study (Nutex Health, 24-campus US health system):**
- $32M+ of AR worked in 30 days with zero added headcount
- Days in AR on 60+ day commercial claims: from 45 to 7 within three months
- Fully loaded cost per claim: from $22.28 (internal benchmark) to $2.00
- Staff time per claim: from 22 minutes to 4 minutes


---

## 5. Key Wedge and Differentiation

**Voice as the trust-building wedge.** Payer phone calls are the most visible, most painful, and most measurable part of the billing workflow. When Luna sits on hold for 30 minutes and gets the same answer a biller would, the trust signal is immediate and dramatic. The demo is self-proving: let the customer listen to a real call, and the product sells itself. From voice, LunaBill expands into the surrounding workflow.

**Performance-based pricing removes adoption friction completely.** The 1.5% of net collections recovered model means: no upfront cost, no implementation fees, no license fees, no risk. If LunaBill recovers nothing, the customer owes nothing. Incentives are perfectly aligned: LunaBill earns more only when it collects more. This structure short-circuits the procurement cycle entirely.

**100% pilot-to-paying conversion.** Every pilot has converted to a paying customer, which is the strongest possible early commercial signal. This suggests the product delivers obvious enough value that renewal is a non-decision.

**Founder operator-authenticity.** Suhail Parry operated a medical billing company with 200+ healthcare clients (Mediregi) and built AI automation for hospitals before LunaBill. David Day founded Taiwan's largest AI scribe company and was a UCSF data scientist auditing medical coding accuracy. They understand the payer-provider dynamic from the inside, not from a software vendor's external view.

---

## 6. Customer Profile

**Primary buyer:** Revenue cycle VP or Director at a hospital or health system (50-500+ biller team). Economic motivator: CFO pressure on days-in-AR and net patient revenue. The pitch is financial -- LunaBill ties directly to recovered cash, not abstract efficiency.

**Secondary buyer:** RCM/BPO firms serving multiple hospital clients. LunaBill enables these firms to scale client portfolios without proportional headcount growth, turning a labor-intensive business into a software-leveraged one.

**Notable enterprise relationships:** UC health systems, Mayo Clinic, and Experian Health are cited as partnership relationships. These are marquee names that accelerate trust with new health system buyers.

**Champions within customer organizations:** Billing team leads and AR managers are the day-to-day users and internal advocates. They stop spending time on hold and shift to reviewing outcomes -- a qualitative improvement that makes them internal advocates rather than resistors.

**Size dynamics:** The reference case (Nutex, 24-campus system, 60+ billers) validates the large health system segment. The performance-based pricing model also makes smaller and rural hospitals accessible -- a segment underserved by expensive RCM software vendors.

---

## 7. Business Model and Pricing

**Model:** 1.5% of net collections recovered, billed only after money lands. Zero upfront. No license, implementation, or seat fees.

**Unit economics illustration:** At Nutex Health, $32M of AR worked in 30 days implies approximately $480K in monthly revenue potential at 1.5% (assuming full recovery). A single large health system can generate $2-6M ARR annually.

**Portfolio proof point:** LunaBill worked $64.4M of claim value across all customers in the trailing 30-day period. At 1.5% take rate, this implies approximately $966K in potential monthly revenue across the portfolio.

**Expansion revenue built-in:** As customers work more of their backlog through LunaBill and as LunaBill expands into adjacent workflows (prior auth, coding), the percentage of the customer's total revenue cycle flowing through the platform grows without additional sales effort.


---

## 8. Competitive Landscape

**Thoughtful AI:** AI-native RCM automation startup, the most direct competitor. Key differentiator question: depth of voice AI capability and EHR integration breadth relative to LunaBill.

**Infinitus Systems:** Voice AI for healthcare, but focused primarily on prior authorization calls rather than payer AR follow-up. Adjacent rather than directly competitive, but may expand into LunaBill's territory.

**Traditional RCM vendors (nThrive, Ensemble, Optum):** Legacy incumbents with large installed bases. Strengths: existing relationships, broad product portfolios. Weaknesses: slow to adopt AI, rely on offshore labor arbitrage, slow implementation cycles.

**Epic and Oracle Health:** EHR vendors with native revenue cycle modules. Could theoretically add AI follow-up capabilities. LunaBill's specialized focus and speed of deployment are advantages, but EHR integration depth creates both a distribution advantage and a vulnerability if Epic builds competing capabilities.

**Offshore BPO providers:** Compete on cost, not AI. As voice AI quality improves and offshore labor costs rise, the cost-per-claim advantage shifts steadily toward LunaBill.

**Olive AI (cautionary tale):** Raised $860M+ for healthcare automation, failed publicly in 2023. The market is aware of this failure; LunaBill's performance-based pricing and specific AR focus -- versus broad automation claims -- is a deliberate contrast positioning.

---

## 9. Expansion Path

**Workflow expansion within existing customers:** Starting with AR follow-up calls, LunaBill can expand into prior authorization management, eligibility verification, coding audit automation, and full revenue cycle management. Each expansion deepens integration and increases switching costs.

**From hospitals to physician practices:** The same product works for outpatient practices and specialty groups facing identical payer dynamics. The sales motion is different (smaller ACVs, faster cycles) but the product requires minimal modification.

**RCM firm channel:** When LunaBill signs one RCM firm, it gains access to dozens of hospital clients. This is a leverage play that scales ARR without proportional customer acquisition costs.

**International healthcare markets:** UK NHS, Australian health systems, and Canadian provincial health authorities all face RCM challenges. Regulatory complexity creates a moat against fast followers but requires meaningful localization investment.

**Platform play:** Becoming the operating system for hospital revenue cycle operations -- owning the workflow layer, the data layer (claims intelligence), and the analytics layer (denial pattern prediction). Network effects accrue as more claims and payer interactions generate training data that improves the models.

---

## 10. What Is Missing from Public Data

- **Discrete customer count:** The company cites ARR and partnership names but does not disclose how many distinct paying health system customers are live.
- **Gross margin:** The 1.5% fee model is clear, but AI infrastructure costs, customer success staffing, and onboarding overhead per customer are not disclosed. Unit economics at scale depend heavily on these figures.
- **Definition of partnership vs. paying customer:** UC health systems, Mayo, and Experian Health are cited as partnerships. The distinction between paid partnerships, pilots, reseller agreements, and full paying customers is not clear.
- **Denial resolution rate:** What percentage of claims worked by LunaBill result in actual payment? The worked metric counts activity; the recovery rate is the economic proof.
- **Third founder role:** Yash is described as a researcher at Mayo Clinic in the company description but does not appear on the LunaBill website. His current role and contribution are unclear.
- **Payer pushback risk:** Some payers are beginning to restrict automated caller behavior. Any regulatory or contractual risk from payers who may block AI caller access is not addressed publicly.


---

## 11. Founder Interview Questions

1. How many distinct paying health system customers are live today, and what is the average ACV of a typical health system contract at steady state?

2. Of the 90,000+ payer interactions per month, what percentage are successfully resolved on first contact versus requiring escalation to a human biller -- and how does that split affect your unit economics?

3. How does LunaBill handle the subset of denied claims that require clinical judgment in the appeal -- where exactly does the AI stop and the human take over, and how do you route those efficiently?

4. Have any payers pushed back on or attempted to block your AI voice agents, and what is your contingency if major commercial payers restrict automated caller access to claim status systems?

5. What is your gross margin on the 1.5% fee after AI infrastructure, customer success, and any human escalation labor costs?

6. How are you defining the UC health system and Mayo partnerships -- are these revenue-generating contracts, pilots at zero cost, or channel agreements?

7. Thoughtful AI is targeting the same RCM automation market. What is your specific differentiation in voice quality, payer coverage depth, or workflow integration that a head-to-head comparison would reveal?

8. Epic has deep hooks into health system workflows and a strong incentive to protect its revenue cycle market. What is your theory on why they do not build a native AI follow-up capability that would displace LunaBill for Epic-running customers?

9. What is the full onboarding cycle from signed BAA to the first $1M of AR worked through LunaBill?

10. Describe the state-level AI disclosure requirements for automated callers -- which states require disclosure that the caller is AI, and how does this affect your completion rate and payer willingness to engage with Luna on calls?
