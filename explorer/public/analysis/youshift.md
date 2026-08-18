# Investment Memo: YouShift
**Batch:** W25 | **Category:** AI, Health Tech, HR Tech, Operations | **Stage:** Early | **Location:** New York City, NY

---

## 1. Industry Reality and Underlying Pain

Hospital workforce scheduling is one of the most structurally broken administrative processes in healthcare. Unlike most industries where scheduling involves matching willing workers to available slots, hospital scheduling must simultaneously satisfy: regulatory compliance requirements (ACGME duty hour limits for residents, state nurse-patient ratios, fatigue rules), contractual obligations (union agreements, specialty-specific shift minimums), clinical coverage guarantees (no specialty can go uncovered regardless of staff availability), and individual clinician preferences and time-off requests -- all while minimizing cost and preventing burnout.

The result is a process that typically consumes 10-40 hours per month from a nurse manager, department chief, or dedicated scheduler per unit. In a large hospital system with 30-50 departments, this represents hundreds of labor-hours monthly on a task that is purely administrative -- not clinical, not strategic, not value-additive. The human schedulers doing this work are almost always senior clinical or administrative staff whose time is both expensive and in short supply.

Physician burnout has reached crisis levels in US healthcare, and scheduling inequity is a documented contributor. When schedules are made manually, biases -- conscious or unconscious -- affect who gets preferred weekends, who gets holiday shifts, and whose requests are accommodated. The absence of transparent, auditable scheduling logic undermines team morale and clinician retention at precisely the moment hospitals face staffing shortages.

---

## 2. Why This Problem Deserves a Company Now

Three forces are converging to make this the right moment:

**AI scheduling maturity:** Constraint satisfaction optimization is a well-understood problem domain. Large-scale scheduling problems (airline crew scheduling, university timetabling) have been solved computationally for decades. What is new is the ability to combine constraint optimization with natural language interfaces -- allowing schedulers to configure complex rules conversationally rather than through rigid form-based systems -- and to use LLMs to interpret clinician preference inputs, exception requests, and edge cases without hard-coded logic.

**The labor economics of healthcare:** Travel nurse costs ($150-200/hour) and locum physician rates ($300-500/hour) represent a hemorrhaging cost line for hospitals that deploy them to fill scheduling gaps. Any tool that reduces locum dependency by improving internal capacity utilization has an obvious, measurable ROI.

**Legacy software vulnerability:** The incumbent scheduling vendors (QGenda, Shift Admin, AMiON) are 10-20 year old software businesses built on pre-cloud, pre-mobile, pre-AI stacks. Their user interfaces are notoriously poor, their configuration is rigid, and their customer satisfaction is low. A modern AI-native replacement has a clear technical differentiation story.

---

## 3. What Customers Did Before

Hospital scheduling has historically relied on:

- **Spreadsheets and manual coordination:** The default for smaller groups and departments -- Excel or Google Sheets shared via email, with a scheduler spending hours per cycle managing constraints manually. Error-prone, opaque, non-auditable.
- **Legacy scheduling software (QGenda, Shift Admin, AMiON):** Established but not AI-native. These tools automate some rule enforcement but still require significant manual configuration and intervention. Schedulers still spend many hours per cycle. The systems were not designed for the complexity of modern multi-specialty, multi-site hospital systems.
- **Dedicated scheduling staff:** Larger hospitals employ full-time scheduling coordinators whose entire job is managing shift coverage. A full-time scheduler costs $60,000-$90,000/year -- a direct displacement target for an AI solution.
- **Informal negotiation and tribal knowledge:** In practice, even with software, much scheduling at the unit level is driven by individual relationships, informal trades, and the scheduler's personal knowledge of each clinician's preferences. This knowledge is not captured anywhere and creates single points of failure.

---

## 4. Product Mechanics

YouShift's platform has four stated capability layers:

**Smart Scheduling:** Constraint optimization engine that generates fair, balanced schedules in minutes. Automatically enforces coverage minimums, rotation rules, weekend distributions, and workload balance. The "one click" assignment claim suggests a generative approach: the system produces a full schedule draft rather than assisting a human doing incremental assignment.

**AI Scheduling Agents:** Conversational agents that handle the administrative loop around scheduling -- collecting availability from clinicians, explaining rule changes, communicating draft schedules, and processing exceptions -- reducing back-and-forth email and phone coordination.

**Operations Intelligence:** Real-time dashboards providing visibility into coverage gaps, cost trends, provider mix, and overtime exposure. This is the analytical layer that converts scheduling from a reactive administrative function to a proactive management tool.

**Capacity Management:** The most strategic layer -- aligning staffing with projected patient demand. This extends the value proposition from scheduling efficiency to revenue cycle optimization: understaffing loses revenue (patients turned away, procedures delayed); overstaffing wastes money. Matching supply to demand dynamically is the hospital CFO's value proposition, not just the scheduler's.

---

## 5. Key Wedge and Differentiation

YouShift's wedge is the combination of AI-native scheduling (not rules automation layered on legacy software) with a full operational intelligence layer -- entering as a scheduler but expanding into a workforce OS. The scheduling problem is the beachhead because it is acute, owned by a specific buyer (department chief or nurse manager), and measurable in time saved. But the expansion surface is the operations intelligence layer, which surfaces data that existing scheduling tools do not capture.

The team composition is distinctive: Lucia Vives Martorell (Biomedical Science, UCL/Harvard -- clinical domain knowledge), Jota Chamorro (Harvard CS), and Adolfo Roquero Gimenez (Google Ads Infrastructure -- large-scale low-latency systems engineering). This is a credible team for building both the clinical workflow intuition and the technical infrastructure required to handle large multi-site scheduling problems.

Tom Blomfield (Monzo founder) as YC group partner adds fintech-to-enterprise scaling credibility that is relevant for hospital enterprise sales.

---

## 6. Customer Profile

**Primary buyers:**
- Department chiefs or nurse managers in hospital systems who own the scheduling function for their unit
- Hospital operations directors and CMOs who want to reduce locum spend and improve workforce utilization
- Physician group practices (especially specialties with complex coverage requirements: Emergency Medicine, Anesthesia, Radiology, Hospitalist medicine)

**Ideal early customer:**
- Medium-sized hospital system (5-30 departments) where scheduling is painful but not yet addressed by an enterprise-wide incumbent solution
- High locum usage -- creates clear, measurable ROI for displacing temporary staffing costs
- Multi-specialty, multi-site complexity that defeats spreadsheets but is not yet locked into a sophisticated EHR-integrated legacy system

**Enterprise customers (later):**
- Large academic medical centers and health system networks where the Operations Intelligence and Capacity Management layers justify a system-wide deployment

---

## 7. Business Model and Pricing

Based on public data (pricing FAQ referenced but not detailed), YouShift likely operates on a SaaS model with the following structure:

- **Per-clinician or per-provider licensing:** $X/clinician/month across the scheduled workforce, priced similarly to how HR software (Rippling, Workday) charges per employee
- **Module-based pricing:** Scheduling as the base module, with Operations Intelligence and Capacity Management as premium add-ons
- **Implementation fees:** Healthcare software sales typically include a professional services component for configuration, data migration, and training
- **Potential managed service model:** The FAQ mentions "our team manages your scheduling end-to-end" -- this suggests a higher-tier managed offering where YouShift acts as the outsourced scheduling department, charging a higher monthly fee for full administration

Comparable pricing benchmarks: QGenda charges approximately $5-15/provider/month. A modern AI-native tool could command $15-30/provider/month if the time savings are demonstrable. A 200-physician group paying $20/provider/month yields $48,000 ARR -- reasonable for early customer discovery, and scalable as health system deal sizes grow.

---

## 8. Competitive Landscape

| Competitor | Strength | Gap vs. YouShift |
|---|---|---|
| QGenda | Deep penetration in physician groups, strong integrations | 15-year-old product, not AI-native, rigid configuration |
| Shift Admin | Physician scheduling specialist | Similar legacy limitations, UX outdated |
| AMiON / PerfectServe | Clinical communication + scheduling integration | Communication-first, scheduling secondary |
| Kronos (UKG) | Enterprise WFM for nurses | Nurse-specific, not physician-optimized, complex implementation |
| Epic (scheduling module) | EHR integration advantage | Not a standalone scheduling product, extremely expensive |
| Legion / Assembled | AI-native WFM for retail/support | Not healthcare-specific, lacks clinical compliance logic |

YouShift's clearest competitive advantage is in the gap between what legacy tools handle (rigid rule enforcement on pre-configured schedules) and what modern healthcare operations require (dynamic, multi-constraint optimization with AI agent automation of administrative workflows).

---

## 9. Expansion Path

**Phase 1 (Current):** Win department-level scheduling contracts at mid-size hospital systems. Focus on specialties with the most scheduling complexity: Emergency Medicine, Anesthesia, Hospitalist, Radiology.

**Phase 2:** Expand within accounts from department to system-wide deployment. Cross-sell Operations Intelligence and Capacity Management to hospital CFOs and COOs -- this changes the buyer from a department administrator to a C-suite economic buyer with a much larger budget.

**Phase 3:** International expansion. The UK NHS, European hospital systems, and private healthcare networks in Asia-Pacific all face analogous scheduling problems without the same degree of incumbent penetration.

**Long-term:** Become the workforce OS for healthcare -- incorporating credentialing management, onboarding, time-and-attendance, workforce analytics, and potentially integration with EMR/EHR systems for demand-side clinical data (patient census, procedure volumes).

The "OS for hospital workforce management" tagline is the long-term vision. Scheduling is the entry point because it is the most acute pain with the most measurable ROI, but the value compound comes from owning the data layer that all workforce decisions flow through.

---

## 10. What Is Missing from Public Data

- **Customer count and ARR:** No public metrics; understanding whether YouShift is at 5 or 50 customers changes the investment thesis significantly
- **Specific ROI metrics:** How many hours of scheduling time are actually saved per department, and what is the measurable reduction in locum usage for deployed accounts
- **EHR integration depth:** Whether YouShift integrates with Epic, Cerner, or other EMR systems -- in enterprise healthcare sales, integration with existing clinical systems is often a prerequisite
- **Compliance certifications:** SOC 2 Type II, HIPAA BAA -- table stakes for healthcare enterprise sales
- **Churn and expansion data:** Whether early customers are expanding from pilot departments to system-wide, or churning after initial contracts
- **Sales cycle length:** Healthcare enterprise sales typically run 6-18 months; understanding current sales velocity matters for capital planning
- **Competitive displacement:** Whether wins are greenfield (replacing spreadsheets) or competitive (replacing QGenda or Shift Admin) -- the latter is a stronger signal of product differentiation

---

## 11. Founder Interview Questions

1. What does a typical first customer deployment look like -- which specialty, how many providers, how long from contract to live schedules, and what was the before/after in hours spent scheduling?

2. You're positioning as the "OS for hospital workforce management" but entering through scheduling -- what is your expansion playbook within an account, and what has been the actual upsell motion with your earliest customers?

3. How do you handle the political complexity of healthcare scheduling, where physicians and nurses often have strong views about schedule fairness and department chiefs may be resistant to ceding control to an algorithm?

4. What is your current competitive displacement rate -- are you winning against QGenda and Shift Admin, and if so, what is the primary reason customers switch?

5. Healthcare enterprise sales typically require HIPAA BAAs, SOC 2 certifications, and integration with existing EHR systems -- where are you on each of these, and how are they affecting your sales cycle?

6. Your team has one founder with clinical domain expertise (biomedical science) and two with strong CS backgrounds -- how are you building the deep healthcare workflow knowledge that enterprise customers require for configuration and implementation?

7. What is your current ARR run rate, and what does your pipeline look like in terms of deal size and stage? Are early contracts at the department level or system-wide?

8. The managed scheduling service tier -- "our team manages your scheduling end-to-end" -- is an interesting model. Is that a deliberate revenue strategy or a workaround for product limitations, and how do you think about scaling that if it becomes a significant portion of revenue?

9. How do you think about the data moat from scheduling data across multiple hospital systems -- what can you do with aggregate clinical workforce data that a single-hospital scheduling tool cannot?

10. What is your 18-month milestone for demonstrating product-market fit in a way that sets up a Series A -- specific customer count, ARR threshold, or net revenue retention target?
