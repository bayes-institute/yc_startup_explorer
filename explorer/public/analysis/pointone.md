# Investment Memo: PointOne

**Batch:** YC Winter 2024 (W24)
**Stage:** Series A
**Category:** AI, SaaS, B2B, Legal
**Location:** New York City, NY
**Team Size:** 35
**Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Legal timekeeping is one of the most universally despised administrative tasks in the legal profession. Attorneys at firms that bill by the hour -- the dominant billing model across Am Law 200 firms, regional practices, and boutique firms -- are required to record time in increments as small as 0.1 hours (6 minutes) for every task performed throughout the day. These entries must then be described in sufficient detail to survive client scrutiny, pass billing guidelines compliance review, and ultimately get paid.

The structural failure is this: lawyers do actual legal work throughout the day (calls, drafting, research, strategy sessions), and are then expected to reconstruct a precise account of how they spent every 6-minute interval, often hours or days later from memory. The result is predictable: attorneys forget to bill for time spent, underestimate the duration of tasks, skip short administrative tasks entirely, write vague descriptions that get rejected during bill review, and spend an estimated 30-60 minutes per day on the administrative overhead of logging what they already did. Industry estimates suggest that attorneys lose 10-15% of billable hours to undercapture -- real work that was performed but never invoiced.

At a billing rate of 500-1,500 USD per hour for partners at major law firms, the revenue leakage from undercaptured time is material. For a 200-attorney firm with average billing rates of 600 USD per hour, a 10% undercapture rate represents 30M USD+ in annual uncollected revenue.

Pre-bill review -- the process of reviewing draft invoices for errors, compliance issues, and narrative quality before sending to clients -- compounds the problem. Partners reviewing bills must read every entry, identify problems, send back for correction, and re-review, consuming hours each billing cycle.

---

## 2. Why This Problem Deserves a Company Now

Three enabling conditions converged in 2023-2024 to make an AI-native timekeeping solution viable. First, large language models reached a capability threshold where they can parse meeting transcripts, emails, document drafts, and calendar data to generate plausible, detailed, compliant time entries without human prompting -- the "passive capture" model. Second, enterprise software integration capabilities (particularly with Microsoft 365, Outlook, Teams, and billing systems like 3E, Aderant, and Elite) matured enough that a new vendor can deeply embed in attorney workflows without replacing core systems. Third, law firm leadership has accepted AI as a necessary tool rather than a reputational risk following the broader enterprise AI adoption wave of 2023-2025.

The category also benefits from a clear economic argument: time saved on timekeeping administration plus revenue recovered from undercaptured time generates a measurable ROI that requires no leap of faith from law firm managing partners.

---

## 3. What Customers Did Before

Without AI-native timekeeping, attorneys and firms relied on:

- **Manual daily time entry:** The disciplined minority who entered time in real-time throughout the day. Effective but requires constant self-interruption during substantive legal work.
- **End-of-day reconstruction:** The most common approach. Attorneys write entries in bulk at 5-9pm from memory, calendar, and email. Inaccurate, incomplete, and resented.
- **Traditional time capture software (iTimeKeep, TimeSolv, Clio):** Digital interfaces for manual entry; made the mechanical act of submitting easier but did not address the fundamental problem of remembering and reconstructing time
- **Voice-to-text dictation:** Some attorneys dictate time entries, marginally reducing friction but still requiring active reconstruction
- **Pre-bill review by staff:** Billing coordinators and partners manually read every invoice before sending, flagging obvious errors and compliance violations -- a labor-intensive, slow, and inconsistent process

None of these approaches addressed the core problem: that human memory of 6-minute work intervals decays rapidly, and manual reconstruction is fundamentally incompatible with lawyer cognitive workflows.

---

## 4. Product Mechanics

PointOne operates as a passive AI timekeeping layer that monitors attorney activity across the tools they already use and generates detailed time entries without requiring active input. The product has four interconnected modules:

**Passive Time Capture:** The system observes attorney work activity -- emails sent and received, documents edited, meetings attended (via calendar integration), calls made -- and synthesizes this into draft time entries with narrative descriptions. The attorney reviews and approves, rather than creating from scratch. This is described by users as "magic" and reduces time entry from an active, effortful task to a passive, approval-oriented one.

**Pre-Bill Review Intelligence:** Before invoices are sent to clients, PointOne's AI reviews draft bills for narrative quality, billing guideline compliance (many large clients have detailed billing guidelines -- no block billing, no excessive staffing, no vague entries), calculation errors, and write-down risks.

**Compliance Enforcement:** Automated enforcement of firm-level and client-specific billing rules. Reduces client-imposed fee reductions and disputed invoices.

**Practice Analytics:** Aggregate time data across the firm provides insights into matter profitability, attorney utilization, client realization rates, and workload distribution -- data that most firms have never had in structured form because time entries were never captured comprehensively enough to be analytically reliable.

Security posture: AICPA, ISO 27001, GDPR certified. This is a prerequisite for Am Law 200 adoption where data security diligence is intense.

---

## 5. Key Wedge and Differentiation

The wedge is the passive capture model itself. Prior timekeeping software made billing mechanics easier but still required attorneys to actively create entries. PointOne flips the model: the default is AI-generated entries that attorneys approve, not blank fields attorneys fill. This is a workflow-level transformation, not an incremental feature improvement.

The attorney testimonials from the product page reflect this distinction with unusual emotional intensity ("magic," "revolutionized," "no brainer") -- language rarely associated with enterprise SaaS tools. When a product eliminates a universally hated daily task, the emotional response is disproportionate to the feature set.

The Cooley Fund's participation in the seed round is a notable validator: Cooley is itself a major law firm and legal services innovator, and their investment signals internal conviction that the product works well enough to bet on from a firm-operator's perspective.

---

## 6. Customer Profile

**Primary ICP:** Law firms with 50-500 attorneys, predominantly operating on hourly billing models, with existing practice management and billing systems (3E/Elite, Aderant, Clio, Smokeball). The Am Law 200 and leading regional firms represent the highest-value segment -- large enough to justify enterprise deployment, billing at rates that make undercapture recovery significant, and under sufficient client-side billing compliance pressure to value the compliance module.

**Secondary ICP:** Boutique firms (10-50 attorneys) where the managing partner also serves as chief administrator and wants to reduce administrative burden without hiring a billing coordinator.

**Buyer persona:** Managing partners and firm administrators who control technology purchasing; occasionally IT/Operations directors at larger firms.

At 35 employees, 12 open job postings (primarily engineering and sales), and having just closed a 16M USD Series A in March 2026, PointOne is in aggressive growth mode.

---

## 7. Business Model and Pricing

No public pricing page. Based on the product structure and comparable legal tech SaaS, pricing likely follows:

- **Per-attorney, per-month subscription:** Industry norms for attorney-facing legal tech are 50-300 USD per attorney per month depending on capability depth. For a tool that directly impacts revenue capture, the upper end of this range is defensible.
- **Firm-level enterprise pricing:** Annual contracts with implementation support and training, likely 50K-500K USD per year depending on firm size.
- **ROI-based pricing conversations:** The sales pitch is straightforward -- if an attorney captures one additional hour per month that would otherwise be lost, the additional revenue at 300-1,500 USD per hour billing rate exceeds the cost of the software.

Funding history: 3.5M USD seed (July 2024, including Cooley Fund), 16M USD Series A (March 2026). The 18-month gap and team growth from roughly 10 to 35 employees suggests the Series A was raised on strong early customer metrics.

---

## 8. Competitive Landscape

**Direct:**
- **Smokeball:** Practice management platform with built-in automatic time tracking; focused on smaller firms (1-20 attorneys)
- **iTimeKeep (Bellefield Systems):** Mobile-first time capture for attorneys; improves capture convenience but not passive AI generation
- **Intapp Time:** Enterprise-grade time capture with some AI features; targets large law firms; potentially the most direct head-to-head competitor at the Am Law 200 segment

**Adjacent:**
- **Litify / MyCase / Rocket Matter:** Practice management platforms that include time tracking as a component
- **Harvey / Robin AI / Ironclad:** AI legal platforms focused on document work rather than billing infrastructure

**Emerging threat:** Major legal software vendors (Thomson Reuters Elite, Aderant) adding AI timekeeping features to existing systems. These vendors have deep law firm relationships and could bundle an "adequate" AI timekeeping feature that reduces switching motivation to an independent tool.

The defensible position is quality of AI generation: if PointOne's passive capture produces meaningfully more accurate and detailed time entries than incumbent tools' AI add-ons, the superior capture quality justifies the cost even alongside an incumbent system.

---

## 9. Expansion Path

**Phase 1 (current):** Establish dominance in the attorney timekeeping workflow across Am Law 200, regional, and boutique segments. The Series A funds this expansion.

**Phase 2:** Expand compliance and analytics modules into core product differentiation. Pre-bill review intelligence becomes a platform-level capability that reduces the billing coordinator headcount needed at large firms.

**Phase 3:** Practice intelligence. The aggregate time data across a firm -- structured, comprehensive, and AI-enriched -- enables insights that no prior tool could generate: matter profitability by phase, rate realization by client, partner utilization trends, associate workload equity.

**Phase 4:** Adjacent professional services markets. The passive time capture model is directly transferable to consulting firms, accounting firms, and other hourly-billing professional services businesses.

**Phase 5:** Financial intelligence layer. As PointOne aggregates billing, realization, and matter profitability data across its firm customer base (anonymized), it could offer benchmarking and competitive intelligence services.

---

## 10. What Is Missing from Public Data

- **Attorney count on platform:** No disclosed number of attorneys or firms using PointOne; critical for assessing traction at the time of the Series A
- **Revenue and ARR:** 16M USD Series A suggests the company demonstrated meaningful revenue momentum, but ARR is undisclosed
- **Billing system integration depth:** Which practice management and billing systems PointOne integrates with, and how deep those integrations are, is not detailed publicly -- this is a key sales blocker at many firms
- **Time capture accuracy rates:** What percentage of AI-generated time entries require material attorney editing vs. simple approval -- this is the core quality metric and not disclosed
- **Churn:** Whether firms that adopt PointOne renew and expand or face buyer's remorse after implementation
- **Intapp competitive displacement:** No data on how often PointOne wins against Intapp Time specifically

---

## 11. Founder Interview Questions

1. You raised a 16M USD Series A in March 2026, 18 months after your seed. Walk me through the milestone that unlocked the Series A -- what metric or proof point convinced your investors that this was the right moment and the right scale?

2. The passive capture model is compelling, but attorneys are famously resistant to new technology adoption, particularly tools that touch billing (which is politically sensitive inside firms). How does the sales and implementation process work -- who is the economic buyer, who is the user, and how do you manage the power dynamics between managing partners who want to buy and associates who may resist?

3. Intapp Time is the established enterprise player in this category and has existing relationships with your target Am Law 200 customers. When you compete against Intapp in an active deal, what is your win rate, and what is the deciding factor when you win?

4. AI-generated time entries must survive billing guideline compliance review by the client -- and many major corporate clients have very specific billing guidelines. How does your system handle client-specific billing rules, and what happens when an AI-generated entry violates a guideline that the attorney was not aware of?

5. The data PointOne sees -- time entries, matter descriptions, billing rates, client names -- is extremely sensitive attorney-client privilege information. Walk me through your data architecture and your security model, and describe a scenario where a breach or misuse of that data would be detected and contained.

6. You are growing from roughly 10 to 35 people with 12 open positions. What are the three most critical hires you are making right now, and what does the organizational structure look like at the 100-person stage?

7. The Cooley Fund invested in your seed round. How active is that relationship -- do Cooley attorneys use the product, and has that investment created warm introductions to other Am Law 200 firms?

8. Your Series A description mentions "automated time entry, compliance, and analytics" as the platform. How much of the Series A is being used to build out the analytics module specifically, and what is the earliest customer use case for practice analytics that you expect to monetize?

9. Law firm practice management is dominated by Thomson Reuters (3E), Aderant, and a few other legacy players. When those vendors ship their own AI timekeeping features -- and they will -- what is the moat that keeps your customers from switching to the bundled solution they already pay for?

10. You have backgrounds from Google and Amazon in search relevance and ML. How directly does that technical experience translate to what PointOne is building -- are you solving a fundamentally new AI problem, or applying known techniques to a new domain, and where are the genuinely hard technical problems you are encountering?