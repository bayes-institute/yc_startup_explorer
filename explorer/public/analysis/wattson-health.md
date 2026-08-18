# Wattson Health — Investment Memo

**Batch:** S23 | **Stage:** Early | **Category:** Healthcare AI / Voice and SMS Automation
**Founders:** Justin Spitz, Cleophus Robinson IV | **Team:** 3 | **HQ:** Not disclosed
**YC Launch:** Pharmacy automation (S23); current product is AI patient access and engagement

---

## 1. Industry Reality and Underlying Pain

Healthcare is one of the world's largest phone-based industries. A primary care practice with 3 providers handles 200-300 patient calls per day. Across the industry, roughly 20-30% of calls go to voicemail or are missed entirely — each missed call is a potential appointment slot worth $150-400 that never makes it onto the schedule. Simultaneously, the average practice loses revenue through four specific, recurring failure modes: referred patients who never schedule (referral leakage), patients who cancel with no rebook (cancellation leakage), no-shows who never reschedule, and patients who are overdue for recall care who drift out of the care cycle.

Healthcare front-desk staff spend 40-60% of their time on phone-based scheduling and follow-up work — exactly the category most amenable to AI automation. Yet the administrative staffing crisis in healthcare is acute: front-desk turnover exceeds 25% annually, wage pressure is rising, and practices cannot hire enough staff to cover volume. The financial consequence is visible: roughly 25% of US healthcare spend goes to administrative activities that do not directly benefit patients. Wattson Health is building to automate the specific portion of that administrative overhead that lives on the phone and in the scheduling system.

---

## 2. Why This Problem Deserves a Company Now

Three enabling conditions converge to make AI voice automation in healthcare viable at this moment. First, AI voice technology has crossed the threshold for natural, low-latency phone conversation that patients will not immediately identify as robotic. The uncanny valley of AI voice is narrowing rapidly, and healthcare conversations — structured, purposeful, with limited small talk — are among the easiest to automate convincingly. Second, healthcare scheduling workflows are sufficiently documented (standard EHR APIs, ICD codes, appointment type taxonomies) to enable AI agents to complete scheduling actions rather than merely collect intake information. Writing a booked appointment back to Epic requires integration depth, not general intelligence. Third, HIPAA-compliant AI infrastructure has matured: signed BAAs, US-only data residency, zero data retention architectures, and audit trails are now standard offerings from infrastructure vendors, lowering the compliance barrier.

The healthcare staffing crisis provides the economic motivation for practices to buy: ROI calculations are immediate and verifiable. If the agent books 2 additional visits per month at $300 average reimbursement, it pays for its $499 monthly fee. The sale is not about innovation — it is about math.

---

## 3. What Customers Did Before

**For inbound access:** Practices hired more front-desk staff (expensive, high turnover, finite scheduling capacity), outsourced to medical answering services (poor patient experience, cannot complete scheduling, hand off to staff who are already overwhelmed), or deployed IVR phone trees (low patient satisfaction, high abandonment, no scheduling completion). Missed calls generated voicemails that accumulated and required manual callback batches.

**For outbound engagement:** No-show management was manually executed: staff calling each no-show patient individually, low completion rates because the task is unpleasant and time-consuming. Recall outreach was typically done quarterly via mass email blasts with 5-15% open rates and minimal conversion to scheduled appointments. Reactivation of lapsed patients was almost never systematically done — the patients simply fell out of the care cycle.

The status quo is a combination of expensive labor for high-urgency tasks and neglect for lower-urgency tasks. Wattson Health automates both.

---

## 4. Product Mechanics

Wattson Health operates two distinct product lines with a shared underlying AI agent infrastructure, plus a productized entry point:

**AI Patient Access (inbound):** Handles all inbound patient demand — missed calls, new patient referral follow-up, abandoned scheduling forms, and cancellation slot recovery. The agent answers the call, collects insurance, intake, and consent information, applies the practice's scheduling rules, and either completes the booking in the EHR or escalates to staff with full context (what was collected, what is missing, what the exception is). The access queue gives front-desk staff a structured view of all pending requests with next-action status, so their work becomes exception-handling rather than raw call-handling.

**AI Patient Engagement (outbound):** Wattson Pulse analyzes the patient panel, identifies follow-up gaps (post-visit with no next appointment, recalls due, canceled visits without rebook, overdue patients), scores urgency, and routes the appropriate outreach workflow — voice call, SMS, or email — with the right message for each patient type. Attribution tracks from outreach contact through to booked appointment and attended visit.

**Revenue Recovery Sprint (entry product):** A time-boxed, 30-day campaign product designed as a low-risk landing motion for new practices. The practice imports a cohort of lapsed patients from a connected EHR or a mapped CSV. Wattson analyzes the cohort, builds a recovery plan across cancellation, no-show, reactivation, and referral workflows, and presents the plan for review before any outreach begins. The practice can see exactly which patients will receive which outreach before launch, move ambiguous cases to staff follow-up, and resolve configuration issues. Attribution tracks every automated attempt to attributed booking and attributed visit. The product shows 1,358 automated attempts generating 47 attributed bookings, 41 attributed visits, $11,750 in booked value, and $10,250 in attended value — a 23:1 revenue-to-product-cost ratio at the $499/month base price.

Integrations: Epic, PioneerRx (pharmacy), Stripe, Salesforce, Slack, Autotask — covering both clinical (EHR) and operational (billing, CRM) system connectivity.

---

## 5. Key Wedge and Differentiation

The Revenue Recovery Sprint is the product wedge. It is designed to reduce sales friction to near zero: low price ($499), no credit card for trial, time-bounded commitment (30 days), and fully transparent launch review (the practice approves the plan before any outreach begins). The sprint produces quantified outcomes (attributed bookings, attended visits, dollar value recovered) that make the ROI immediately visible and verifiable. This converts the subsequent ongoing subscription sale from a pitch to a calculation.

The attribution model is the key innovation in the engagement product. Tying AI outreach attempts directly to booked and attended visits — not just call completions or patient responses — converts the AI from a cost center to a revenue generator. Practices do not need to understand AI; they need to understand the return on their revenue recovery investment.

The compliance-first design (HIPAA/BAA required before launch, consent-aware exclusions enforced, data minimization) de-risks adoption for practices whose primary fear is regulatory exposure. The consent and opt-out management being authoritative — meaning the AI agent cannot contact patients who have opted out, regardless of campaign configuration — is a trust-builder that reduces the legal review burden for cautious practice administrators.

---

## 6. Customer Profile

**Primary:** Independent and group medical practices with 2-20 providers using Epic or similar EHR, with meaningful no-show rates (10-20% is the industry average, higher in behavioral health and primary care), and scheduling staff operating at or near capacity. The practice administrator or office manager is the buyer; the pain is real and quantifiable.

**Secondary:** Pharmacies — the original YC launch focused on pharmacy automation, and the PioneerRx integration in current product materials suggests this segment is still served. Pharmacy use cases (refill reminders, pickup confirmation, patient reactivation for maintenance medications) share many mechanics with medical practice scheduling.

**Tertiary:** Multi-location health systems seeking to scale patient access and engagement without proportional front-desk headcount growth.

---

## 7. Business Model and Pricing

Published pricing starts at $499/month for Access or Engagement standalone, and $999/month for Access + Engagement combined. Price scales based on: launch support scope, number of locations and providers served, integration depth, and conversation volume. Enterprise tier pricing for health systems is custom.

The entry pricing is deliberately accessible for independent practices. At $499/month, any practice where Wattson recovers 2 appointments per month at $300 average reimbursement is net-positive from day one. The Revenue Recovery Sprint, with its transparent attribution, is designed to demonstrate this math before the practice commits to ongoing subscription.

The 14-day free trial with 1,000 AI credits and no credit card required creates a product-led growth motion: practice administrators can run the trial, see the outreach plan and results, and self-serve the subscription decision without requiring a sales call. This reduces CAC dramatically if conversion rates are reasonable.

---

## 8. Competitive Landscape

**Relatient, Luma Health, Klara:** Patient engagement platforms focused primarily on SMS-based appointment reminders, recalls, and two-way messaging. Not voice-capable agents that complete scheduling actions autonomously. Strong in reminders; weak on no-show recovery and scheduling completion.

**Artera (formerly Well Health):** Broader patient communication platform (acquired by Intone in 2024), but not an AI voice agent focused on scheduling completion.

**Notable Health, Nuance (Microsoft):** AI ambient documentation and clinical workflow automation — different workflow, not patient-facing scheduling.

**Hyro, LifeLink, Syllable Health:** Healthcare AI voice companies, but generally positioned as call center / FAQ / triage bots rather than scheduling-completion agents with EHR write-back and multi-channel outreach coordination.

**Human medical answering services:** Low-tech, high labor cost, cannot complete scheduling, poor patient experience outside business hours. The incumbent alternative that Wattson directly replaces.

Wattson Health's differentiated position: voice + SMS + email in one workflow, actual EHR scheduling completion (not just intake), transparent pre-launch plan review, and outcome-attributed ROI tracking. No single competitor appears to combine all four of these elements for the independent practice segment at $499/month price points.

---

## 9. Expansion Path

**Near-term:** Deepen Epic integration and expand to eClinicalWorks, Athena, and Cerner — each additional EHR integration unlocks a large new practice segment. Broadening the EHR compatibility list is the fastest path to growing the addressable market without changing the product.

**Medium-term:** Move from individual and small group practices to multi-location groups and regional health systems. Enterprise customers have higher ACV, more complex integration requirements, and longer sales cycles — but also more AI conversation volume, more scheduling complexity, and more ROI potential per customer.

**Longer-term:** The patient engagement data (what messages drive bookings across practice types, specialties, demographics, time-of-day patterns) becomes a proprietary training dataset for a healthcare-specific engagement model. Wattson with 10 million attributed outreach interactions is better at predicting which message converts which patient than a competitor starting with zero data.

Adjacent expansion: Insurance eligibility verification (referenced in the access workflow) and prior authorization automation are adjacent high-friction workflows in the same administrative overhead category — natural product extensions for a healthcare admin automation platform.

---

## 10. What Is Missing from Public Data

- Revenue and active customer count are not disclosed. The S23 batch timing and 3-person team suggest the company is in early growth rather than scale.
- The pharmacy automation pivot — the original YC launch was specifically for pharmacy, but the current product is broader patient access and engagement. The reasons for this pivot and how much of the current customer base is pharmacies vs. medical practices is unknown.
- EHR write-back depth — the critical question is whether Wattson actually completes the scheduling action in Epic/Athena/eClinicalWorks automatically, or whether it hands off a structured request to front-desk staff who complete the final booking.
- Voice agent quality in healthcare context — HIPAA, liability, and patient safety considerations constrain what an AI voice agent can say or do without triggering regulatory exposure.
- Free trial to paid conversion rate — critical for assessing the PLG motion's effectiveness.
- Enterprise tier pricing — not disclosed; needed to assess upmarket potential.

---

## 11. Founder Interview Questions

1. You launched at YC with pharmacy automation focused on increasing prescription throughput and accuracy. What happened in that market that caused you to expand or pivot to broader patient access and engagement? How much of your current revenue comes from pharmacy customers versus medical practices?

2. Your Revenue Recovery Sprint shows 47 attributed bookings from 1,358 automated attempts — a 3.5% conversion rate. Walk me through how an attributed booking is defined. How do you distinguish a patient your agent converted from one who would have rescheduled on their own? What is the control group methodology?

3. What is the depth of your Epic integration? Can your agent write a completed, confirmed appointment back to the Epic schedule automatically, or does it hand off to a staff member to complete the booking? What percentage of scheduling completions are fully autonomous?

4. At $499/month with a 14-day free trial and no credit card, you have a product-led growth motion. What is your free trial to paid conversion rate, and what is the primary reason trials do not convert?

5. What is your current ARR and month-over-month growth rate? How many active practices are currently live on the platform?

6. Walk me through your HIPAA compliance infrastructure for voice calls: how is PHI handled during a live call, where is it stored, how long is it retained, and what are the limits on what your agent can tell or ask a patient without triggering regulated clinical advice?

7. No-show rates vary dramatically by specialty: behavioral health averages 25-30%, primary care 15%, dermatology 5-8%. Do you have specialty-specific engagement data showing which specialties convert most effectively, and does the product need to be tuned differently by specialty?

8. You are a 3-person team. What does your go-to-market motion look like — direct sales to practices, inbound from the 14-day trial, partnerships with practice management consultants or billing companies, or something else? What is your median sales cycle from first contact to active subscription?

9. Your pricing starts at $499/month. At what practice size (providers, call volume, no-show rate) does the product become definitively ROI-positive, and below what threshold does it not make economic sense for the practice to subscribe?

10. If Epic, Athena, or a major EHR vendor decided to build AI scheduling automation natively into their platform — which they have the data access, integration depth, and distribution to do — how does Wattson defend its position and what is the moat that survives that scenario?
