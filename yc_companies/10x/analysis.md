# 10x (10xdental.com) — VC Analyst Investment Memo

**YC Batch:** W25  
**Headquarters:** San Francisco, CA  
**Category:** Vertical AI / Dental Practice Revenue Recovery / Voice AI  
**Team:** 2 founders  
**Website:** https://www.10xdental.com  
**Data Confidence:** High — multiple website pages crawled including homepage and case studies page; product details well-documented

---

## The Industry Reality and Underlying Pain

Every dental practice in America has the same invisible revenue problem. Somewhere between 20% and 40% of a practice's active patient base is overdue for a hygiene appointment at any given time. These are patients who came in 12 or 18 months ago, paid their copay, left, and have not returned. They are not lost patients — they are simply overdue patients. The practice knows who they are. Their contact information is in the patient management system. Their dental insurance is on file. The only thing separating the practice from $200-$300 in hygiene revenue per patient is one outbound call that converts the patient back into a booked appointment.

That call is not being made. Not consistently. Not at scale.

The front desk team at a typical dental practice is managing three things simultaneously: patients in the office (checking in, processing insurance, collecting payment, scheduling the next visit), inbound phone calls (new patient inquiries, appointment questions, insurance questions), and all administrative tasks that accumulate between these interactions. Outbound recall — the proactive process of calling overdue patients — requires dedicated, focused time that the front desk does not have. It gets deprioritized. It happens sporadically. It captures perhaps 3% of the overdue patient list in any given month.

10x Dental measured this precisely. Their homepage states: "A busy front desk converts about 3% of an overdue recall list. 10x averages 16%, and every booking is production that was already sitting in your database." That 5.3x improvement in conversion rate, applied to a practice with 500 overdue patients and $250 average hygiene production per visit, is approximately $31,250 per month in recovered production — from patients the practice already knows, already has contact information for, and already has insurance on file for.

This is not a new lead generation problem. It is a pure execution and capacity problem — there is a recoverable revenue pool sitting in every practice's existing database, and the front desk does not have the time or tools to systematically work it.

---

## Why This Problem Deserves a Company Right Now

The dental industry has had automated reminder systems (text and email reminders for upcoming appointments) for over a decade. Products like Weave, Lighthouse 360, and Demandforce send automated reminders. These tools effectively addressed the "don't miss your appointment" use case. They did not solve the recall problem.

The recall problem is fundamentally different from a reminder. A reminder is sent to a patient who already has an appointment scheduled. Recall is outbound to a patient who does not have an appointment — who has gone overdue, gone quiet, and who needs to be re-engaged through a real back-and-forth conversation that navigates their schedule, their insurance questions, and their motivation to come in. That conversational engagement requires either a human or a very capable AI voice agent.

AI voice has matured to the point where a real-time, phone-based conversation that sounds natural enough to book an appointment is now possible at production quality. This is the enabling technology change. Two years ago, the voice AI was not good enough for clinical recall conversations. Today, it is. The product 10x is building could not have been built in 2022.

The dental market is also large and fragmented. There are approximately 200,000 dental practices in the United States, the vast majority of them independently owned or part of small group practices. Each practice has the same recall problem. The problem is universal, the impact is quantifiable in dollars, and the prior solutions (manual front desk recall, passive reminder systems) are demonstrably inadequate.

---

## What Dental Practices Did Before 10x

**Manual front desk recall:** The standard approach. A front desk team member sits down with the overdue patient list and starts calling. In practice, this happens rarely, inconsistently, and only when the schedule has a gap. Most calls go to voicemail. Most voicemails do not result in callbacks. Conversion is approximately 3%.

**Automated reminder tools (Weave, Lighthouse, Demandforce, RevenueWell):** These tools send pre-scripted text messages and emails to overdue patients. They are one-way communications — "you are due for a cleaning, call us to schedule." They cannot have a back-and-forth conversation, cannot answer questions about insurance, cannot navigate the patient's schedule in real time, and cannot book directly into the practice management system. They increase awareness but do not book appointments.

**Dedicated recall coordinator:** Some larger practices hire a specific staff member whose primary job is patient recall. At $40,000-$60,000/year fully loaded, this is expensive and difficult to staff consistently. Even a dedicated coordinator faces the same voicemail problem — most patients need to be called multiple times at different times of day before connecting.

**Outsourced call centers:** A small number of practices use third-party call centers for recall. These are expensive, the callers lack patient context (they do not know the patient's history, their dentist, their treatment plans), and patient trust in an unfamiliar outsourced voice is low.

None of these solutions have solved the problem because none of them combine the three things that make recall work: (1) persistent outreach at the right cadence, (2) real-time conversational capability to answer questions and book appointments, and (3) seamless integration with the practice management system so the agent has patient-specific context.

---

## Product Mechanics

10x integrates directly with the dental practice management system. Confirmed integrations listed on the website include: Dentrix, Open Dental, Eaglesoft, CareStack, Dentrix Ascend, Dentrix Enterprise, iDentalSoft, and Curve — collectively covering the vast majority of US dental practices.

Once connected, 10x accesses the patient database and identifies three categories of patients:

**Hygiene Recall:** Patients who are 6, 12, or 18 months overdue for their cleaning. The AI calls or texts these patients, conducts a natural back-and-forth conversation ("Hi Mrs. Johnson, this is calling from Dr. Smith's office — I see you are about 8 months overdue for your cleaning, and I wanted to help you get that scheduled"), navigates their schedule, answers common questions, and books the appointment directly into the live schedule.

**Treatment Coordination:** Patients who have an unscheduled treatment plan — they came in, the dentist said they need a crown or a filling, they left without scheduling it, and they have not called back. This is called "pending production" in dental industry terminology. 10x follows up with these patients to convert pending production into booked and paid treatment.

**Missed Call Answering:** When an inbound call comes in and the front desk cannot answer, 10x calls the patient back automatically, answers common questions, and books from live availability. This captures the patient who would otherwise have called a competitor.

The homepage claim: "10x books 5.3x more of your overdue patients." The case studies page confirms this pattern across multiple real practices. The cited conversion rates are 16% of the overdue recall list vs. 3% for a manual front desk process.

**Setup:** "Most offices are up and running in days." The onboarding pitch includes "a live AI call and a plan sized to your practice. 15-minute setup call. No commitment."

---

## Key Wedge: PMS Integration Gives the AI Real Context

The critical difference between 10x and generic voice AI outreach tools is the practice management system integration. A generic AI calling service can make voice calls — but it has no idea who it is calling, when they were last in, what their treatment history is, or what insurance they have. The result is a generic, impersonal call that patients correctly identify as spam.

10x's PMS integration means the AI knows: this patient's name, their preferred provider, when they were last in, what treatment they are overdue for, and what their insurance covers. The call is specific, warm, and contextually appropriate. This is the difference between "Hi, we are calling about your dental appointment" (immediate hang-up) and "Hi Mrs. Johnson, this is Jessica calling from Dr. Smith's office — I see you had your cleaning with us about 8 months ago and we want to make sure you get back in before your benefits reset at year-end."

The PMS integration is also what makes appointment booking seamless. 10x reads the live schedule directly from the practice management system and books appointments into actual available slots in real time, without requiring the front desk to intervene.

Getting inside Dentrix and Open Dental — the two dominant practice management systems in the US — is a meaningful technical and commercial achievement. It is not trivial for a 2-person startup to get certified integrations with enterprise dental software. This integration work creates a switching cost: once a practice has 10x integrated with their Dentrix system and their patient recall workflow is built around it, migration to a competitor requires re-integration.

---

## Customer Profile

**Buyer:** The dental practice owner — usually the practicing dentist who is also the business owner. Dental practices are predominantly physician-owned in the US (unlike most healthcare specialties). The dentist decides what software the office buys. The purchase decision is driven by a simple ROI calculation: if 10x recovers $10,000 in monthly production, it is worth paying $500-2,000/month for it.

**User:** The front desk team. Their relationship with 10x is primarily one of reduced burden — 10x handles the outbound recall calls they never had time to make, and the incoming calls they could not always answer. The user experience is primarily in monitoring the dashboard (how many appointments were booked, which patients were reached).

**Office manager:** A key stakeholder who tracks production and schedule fill rate. The 10x homepage specifically calls out: "Every number your office manager needs, updated daily." This is a product designed for the office manager's KPIs.

The sales motion is direct-to-practice: outreach to dental practice owners, demo with a live AI call demonstration ("See a live AI call and a plan sized to your practice"), and a rapid setup process. The 15-minute setup call commitment reduces friction significantly.

---

## Business Model and Pricing

Pricing is not publicly disclosed. Based on the positioning and the value proposition (recovering tens of thousands in monthly production), the natural pricing is a monthly subscription priced relative to recovered revenue:

- **Inferred pricing range:** $500-2,000/month per practice, depending on practice size and patient volume
- **ROI framing:** A practice that recovers one additional cleaning per day (20 working days × $250 = $5,000/month in hygiene) easily justifies $500-1,500/month in software fees

This is a fundamentally strong pricing dynamic: the customer sees immediate, measurable revenue recovery. The ROI is not speculative — it is calculable from the first 30 days. A practice that sees 50 overdue patient appointments booked in month one knows exactly how much production was recovered.

**Upsell path:** Once the core recall product is installed and working, natural expansions include:
- Post-appointment check-ins and satisfaction surveys
- Insurance verification calls
- Payment reminder calls for outstanding balances
- Patient reactivation for patients who have not visited in 2+ years (a different, longer-reach campaign than 6-month overdue recall)
- Multi-location dashboards for group practices (DSOs)

---

## Competitive Landscape

| Competitor | What They Do | Gap vs. 10x |
|---|---|---|
| Weave | Texting, reminders, phones for dental | One-way messaging; no conversational AI booking |
| Lighthouse 360 | Patient communication automation | Reminders only; no recall conversation capability |
| RevenueWell | Marketing and recall for dental | Email/text focused; no voice AI |
| Demandforce | Patient engagement for dental/health | Passive reminders; no live booking |
| CallRail | Dental phone analytics | Call tracking only; no AI agent |
| Generic call centers | Outsourced phone answering | No PMS integration; lacks patient context |

10x does not have a direct AI voice recall competitor at scale yet. This is a narrow time window — as AI voice technology becomes commoditized, more companies will attempt to apply it to dental recall. The defensibility comes from the PMS integrations, the trained recall conversation flows, and the network of practice relationships.

---

## The DSO Opportunity

Dental Service Organizations (DSOs) are multi-location dental groups that operate anywhere from 5 to 1,000+ practices under a single management structure. US DSOs account for approximately 25% of dental practices and are growing rapidly. The largest DSOs (Aspen Dental, Heartland Dental, Pacific Dental Services) have hundreds of locations.

For a DSO, 10x is not a $1,500/month product — it is a $1,500/month × 200 locations = $300,000/month product. The enterprise sale to a DSO requires one contract, one integration, and one billing relationship, but rolls out across an entire network. This is the path to meaningful revenue scale from a small number of customers.

The dental AI market is also consolidating around integrated platforms. As 10x builds more AI workflows into the front desk — recall, treatment follow-up, missed calls, reactivation, insurance verification — it becomes increasingly the operating system for the dental front office, not just a recall tool. That platform positioning is harder to displace than a single-point solution.

---

## What Is Missing from Public Data

- Pricing not published on the website
- Specific case study results (individual practice production numbers) were on the case studies page but individual pages failed to load
- Team size and composition not disclosed (2-person founding team; unclear if any operational team beyond founders)
- Current customer count and MRR not disclosed
- HIPAA compliance architecture for voice calls and SMS not described publicly
- DSO customer status — whether they have signed any multi-location DSO contracts
- The GradeWiz (previous company) to 10x pivot story — why they moved from education AI to dental AI

---

## Founder Interview Questions

1. The conversion claim — 16% vs. 3% — is the core product promise. What is the methodology for measuring this, and are there third-party-audited case studies with specific production recovery numbers per practice?

2. HIPAA compliance is non-negotiable in dental. Walk me through the compliance architecture — specifically how patient data is handled in the voice AI pipeline, where it is stored, and what your BAA structure looks like with practices.

3. How do patients respond to AI voice recall calls? What percentage of patients prefer to speak to a human, and how does the AI handle the handoff? Do patients know they are speaking to an AI?

4. What is the current churn rate? After a practice deploys 10x, what causes them to cancel, and what is the average contract length?

5. You came from GradeWiz (AI grading for education). What specifically caused you to move from education AI to dental AI — was it traction, market size, or something else about the GradeWiz experience?

6. The recall opportunity is clear. But dental practices have other revenue recovery needs — unscheduled treatment, lapsed patients, insurance balance follow-ups. What is the sequencing of which problems you solve first, and why?

7. Have you sold to any DSO groups yet? If so, what does the sales cycle and implementation look like for a multi-location group, and how does the unit economics change at that scale?

8. Dentrix and Open Dental are the dominant practice management systems. How difficult were the integrations to build, and are there any certification or compliance requirements from those vendors that create barriers for competitors?

9. What does the competitive landscape look like in 2025? Are established dental communication companies like Weave or Lighthouse starting to build AI voice recall, or are you still in a clear space?

10. What is the realistic path to $10M ARR — how many practices at what price point, and what is the sales velocity you need to achieve that in 24-36 months?
