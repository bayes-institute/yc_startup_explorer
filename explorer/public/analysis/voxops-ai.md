# Investment Memo: VoxOps AI (YC W24)

**Company:** VoxOps AI (formerly Konstructly)
**Batch:** Winter 2024
**Stage:** Early-stage, seed
**Location:** London, United Kingdom
**Team Size:** 6
**Website:** https://www.voxopsai.com
**YC Partner:** Brad Flora

---

## 1. Industry Reality and Underlying Pain

The automotive retail and services ecosystem -- franchised dealerships, independent garages, finance and leasing companies -- runs on phone calls. Appointment booking, service reminders, recall notifications, warranty claims follow-up, finance arrears collections, parts availability queries, trade-in inquiries: all of these touchpoints default to voice because the customer relationship requires speed, nuance, and personalization that text-based channels struggle to deliver.

The volume is staggering. A mid-sized UK dealership group with 10-15 franchised locations might handle 3,000-5,000 inbound calls per month. A large independent garage network handles similar volumes. Automotive lenders managing portfolios of 50,000+ active contracts make tens of thousands of outbound calls monthly for arrears management, insurance renewals, and end-of-term communications.

The human cost of handling this volume is a persistent operational drag. Receptionist and contact center staff are expensive (UK minimum wage has risen significantly), turnover is high, coverage is limited to business hours, and quality is inconsistent. Missed calls translate directly to missed appointments and lost revenue. Customers who cannot reach a service advisor quickly call a competitor.

The downstream workflow problem compounds the voice pain. A booked appointment triggers a cascade of tasks: parts ordering, technician scheduling, vehicle check-in updates, customer status notifications, invoice generation, payment collection, and post-service follow-up. Most of this is currently manual, creating administrative overhead that consumes staff time that could be spent on higher-value customer interactions.

---

## 2. Why This Problem Deserves a Company Now

**Voice AI has reached deployable quality.** The combination of large language model improvements and real-time speech synthesis/recognition has, in 2023-2024, crossed the threshold where AI voice agents can handle complex, multi-turn conversations -- understanding accents, handling interruptions, managing context -- in ways that are genuinely useful rather than frustrating.

**Automotive is structurally underserved by AI.** Healthcare and financial services have absorbed the first wave of AI automation investment. Automotive, despite its scale, has received less attention -- leaving a market where the ROI case for automation is clear but the supply of tailored solutions is thin.

**Staffing costs and shortages create urgency.** Post-pandemic labor markets, rising UK minimum wage, and persistent difficulty recruiting for contact center and reception roles have increased the pain of the status quo and the willingness to pay for automation.

**The call-to-workflow integration is the real opportunity.** Most voice AI companies stop at the call. The real value is in what happens after the call -- triggering the DMS (dealer management system) booking, updating the CRM, sending the customer confirmation, scheduling the technician, ordering the part. VoxOps's stated capability to "automate downstream workflows" is where the moat lives.

---

## 3. What Customers Did Before

Automotive operators managing high call volumes have historically used:

1. **Human receptionists and contact centers:** The default. High cost, limited hours, inconsistent quality, and a recruitment headache. Multi-site dealer groups often run centralized booking centers that are still labor-intensive.

2. **Basic IVR (Interactive Voice Response) systems:** Press 1 for service, press 2 for sales. Customers hate these. Deflection rates are poor because the caller wants to talk to a person, and the IVR is not able to handle complex or ambiguous requests.

3. **Online booking tools:** Web-based appointment scheduling integrated into the dealer website or DMS. These work for customers who are already online and motivated to self-serve, but a large proportion of automotive service customers prefer calling.

4. **Third-party call handling services:** Outsourced reception/contact center services that handle overflow or after-hours calls. Adds cost and introduces quality variability; the agent does not know the specific garage's schedule, pricing, or processes.

5. **Outbound dialing teams for collections/reminders:** For automotive lenders, specialist collections agencies or internal teams making high-volume outbound calls for arrears management. Expensive, regulated (FCA in the UK), and difficult to scale without adding headcount.

None of these alternatives combines the conversational quality needed to replace a good human agent with the downstream workflow automation that eliminates the post-call administrative burden.

---

## 4. Product Mechanics

VoxOps AI builds voice AI agents that handle both inbound and outbound calls for automotive operators:

**Inbound call handling:** AI agents answer calls to garages, dealerships, or lenders, handling the most common call types -- appointment booking, service status enquiries, quote requests, general information. The claimed automation rate of "up to 80% of inbound calls" suggests the system handles the long tail of routine inquiries, routing complex or sensitive calls to human agents.

**Outbound call automation:** Proactive outbound calls for service reminders, MOT due notifications (critical in the UK market where annual vehicle testing is mandatory), recall notifications, arrears follow-up for finance customers, and end-of-contract communications. Outbound is arguably more valuable than inbound because it is pure cost-to-revenue conversion -- every automated outbound call that books an appointment or prevents a missed payment is directly measurable ROI.

**Downstream workflow automation:** Integration with dealer management systems (DMS) and CRM platforms to trigger actions from call outcomes -- booking appointments, updating customer records, sending confirmation communications, scheduling technicians, ordering parts. This is the stickiest part of the product because it embeds VoxOps into the operator's core operational systems.

The company's description emphasizes both call handling AND workflow automation, suggesting the product is not just a voice front-end but an operational automation layer that extends beyond the call itself.

---

## 5. Key Wedge and Differentiation

**Automotive-specific domain training:** Generic voice AI agents struggle with the domain vocabulary of automotive services -- make and model identification, service codes, parts terminology, finance product structures. A voice AI trained specifically on automotive conversations will perform better in this domain than a horizontal solution. This domain specialization takes time to build and improves with each additional call processed.

**Downstream workflow integration:** The ability to actually DO something after a call -- book the appointment in the DMS, update the arrears record in the lending system -- creates stickiness that pure voice-layer solutions lack. Once VoxOps is integrated with a DMS like CDK, Reynolds and Reynolds, or Kerridge, switching costs are high.

**UK regulatory familiarity for lending use cases:** Automotive finance is heavily regulated by the FCA (Financial Conduct Authority) in the UK. Outbound calls for arrears management must comply with FCA conduct rules. A UK-native team building for UK automotive lenders will understand these requirements better than a US-based horizontal voice AI company.

**The pivot narrative:** VoxOps launched YC W24 as "Konstructly" (construction payments) and pivoted to voice AI for automotive. The question is whether the team has genuine insight into automotive or whether automotive is simply where they found early traction.

---

## 6. Customer Profile

**Primary buyers:**
- **Franchised automotive dealer groups** (5-50 locations): Large enough to have a meaningful call volume problem and a contact center or centralized booking function, but typically not large enough to build custom solutions in-house. UK-based groups like Sytner, Arnold Clark, Pendragon, and Vertu Motors are illustrative examples.
- **Independent garage networks and franchise groups** (Halfords Autocentres, Kwik Fit, National Tyres): High-volume, price-sensitive, with standardized services (MOT, servicing, tyres) that are highly amenable to scripted AI handling.
- **Automotive finance lenders** (Black Horse, Santander Consumer Finance, MotoNovo, Alphera): Large outbound call volumes for arrears management, renewals, and end-of-term communications. Regulatory compliance requirements make this a specialized market with barriers to entry.

**Buyer motivation:** ROI is quantifiable -- each human FTE in a contact center or reception role costs PS25,000-PS35,000 per year in the UK including on-costs. If VoxOps can automate 80% of calls at a fraction of that cost, the payback period is months.

---

## 7. Business Model and Pricing

No public pricing is available. The likely model for a voice AI platform serving UK automotive is:

**Subscription with usage component:** A base monthly or annual platform fee per location or per seat, plus a per-call or per-minute charge for AI voice usage. This mirrors the economics of other voice AI platforms (Aircall, JustCall, Retell AI).

**For dealerships:** Pricing likely in the range of PS500-PS2,000 per location per month, depending on call volume and DMS integration complexity. At a 10-location dealer group, that is PS60,000-PS240,000 per year.

**For lenders:** Enterprise pricing with longer sales cycles and higher ACVs, potentially structured around outbound call volume or portfolio size.

**Implementation fees:** DMS integrations are complex. An implementation fee to cover the cost of connecting to CDK, Reynolds and Reynolds, or other DMS platforms is standard.

The key pricing risk is the per-call cost of the underlying LLM and voice infrastructure, which needs to stay well below the revenue per call to maintain margins.

---

## 8. Competitive Landscape

**Horizontal voice AI platforms:**
- **Bland AI, Retell AI, Vapi:** Developer-focused voice AI infrastructure that enables building custom voice agents. Not vertical-specific; require customer engineering effort to implement. Competitors for price-sensitive buyers who want to build their own.
- **Synthflow, Aire:** Similar horizontal voice AI agent builders targeting small businesses. Lower price point, less vertical depth.
- **Twilio, Five9, NICE inContact:** Established CCaaS (Contact Center as a Service) platforms adding AI features. Incumbents with deep DMS integrations but less agile AI capability.

**Vertical-specific competitors:**
- **Numa (US), Impel (US):** US-based automotive AI platforms with voice components. Not UK-native; US automotive market has different DMS and regulatory environment.
- **Dealertrack, CDK Global:** DMS providers adding AI features to their existing platforms. The risk that the DMS incumbent bundles a "good enough" voice AI capability into their platform -- making VoxOps's standalone value proposition harder to sell.

**The structural competitive risk** is that horizontal voice AI infrastructure becomes cheap and easy enough that any determined automotive software vendor can build VoxOps-equivalent capability and bundle it into their existing DMS relationship.

---

## 9. Expansion Path

**Near-term (0-18 months):** Build deep penetration in one automotive sub-segment (independent garages or franchised dealer groups) in the UK. The MOT reminder use case is a clear entry point -- every UK car owner needs an annual MOT, and garages have a massive outbound calling need to retain customers whose MOT is due. This is a high-volume, low-complexity, high-ROI first use case.

**Medium-term (18-48 months):** Expand the DMS integration library to cover the major UK and European platforms. Add inbound and outbound use cases across the full automotive lifecycle -- from lead qualification through service, finance, and end-of-life. Build automotive lending as a second vertical with specific FCA compliance capabilities.

**Geographic expansion:** The automotive retail and finance model is similar across Western Europe (Germany, France, Spain, Nordics). A UK-proven product with appropriate language models can expand into these markets with lower marginal cost than starting from scratch.

**Platform play:** If VoxOps becomes the default voice AI layer for UK automotive, it could expand into adjacent mobility categories -- fleet management, EV charging networks, insurance telematics, vehicle subscription services.

---

## 10. What Is Missing from Public Data

- **Pivot clarity:** The company launched as Konstructly (construction payments) in W24. What drove the pivot to voice AI for automotive, and when did it happen? Understanding the pivot timeline and what customer conversations drove it is important for assessing founder conviction.
- **Customer count and ARR:** No disclosed metrics. Given the W24 batch (now 2+ years post-YC), meaningful traction should exist. A company at this stage with no public signals of customers is a yellow flag.
- **DMS integrations:** Which dealer management systems is VoxOps integrated with? This is the critical enabler of the downstream workflow automation claim.
- **Call quality and automation rate validation:** The "up to 80% automation" claim needs context. What percentage of calls is actually being handled without human escalation, and what is the customer satisfaction rate?
- **FCA compliance posture:** For automotive lending use cases, FCA compliance is essential. Has VoxOps engaged with the FCA or obtained relevant permissions?
- **Website inaccessibility:** The website timed out during crawling, which limits independent verification of product claims.
- **John Hesler's role:** His bio describes a construction background and references "Konstructly" -- the previous company. What is his specific role in the pivot to automotive voice AI?

---

## 11. Founder Interview Questions

1. You launched YC W24 as Konstructly (construction payments) and are now VoxOps AI (voice AI for automotive). Walk me through that pivot -- what did you learn from construction payments that made you choose automotive voice AI, and why automotive specifically rather than another vertical?

2. What does your current customer base look like -- how many paying customers, what segments (garages, dealers, lenders), and what is your current ARR or MRR? What has your growth rate been over the past 6 months?

3. The 80% automation rate claim -- what does that actually mean in practice? Of the calls your system handles, what proportion are completed without any human escalation, and what is the customer satisfaction score on those AI-handled calls?

4. Downstream workflow automation is where you claim to differentiate. Which DMS platforms are you currently integrated with, and how long does a typical DMS integration take to complete? What does the conversation look like when a garage tells you they run Kerridge or Pinewood and asks if you support it?

5. The UK automotive finance market is heavily regulated by the FCA. For lenders doing outbound arrears calls, what compliance guardrails does your system implement, and have you had any FCA-related conversations with your lending customers or with the regulator?

6. CDK, Reynolds and Reynolds, and the major DMS vendors all have significant customer relationships and are adding AI features. What happens if CDK announces an AI voice product bundled into the platform your customers already pay for? How do you win that conversation?

7. The website was inaccessible during our research. Is there a technical issue, and more broadly, what is your current state of marketing investment -- are you finding customers through inbound or purely outbound and referral?

8. You are a team of 6 based in London. What is the current team composition, and what are your hiring priorities for the next 6 months -- engineering, sales, or automotive domain expertise?

9. What is the unit economics of a typical garage customer -- monthly contract value, cost to acquire, cost to serve (including underlying AI infrastructure costs), and monthly gross margin?

10. If you had to bet on where VoxOps is in 3 years -- a UK-dominant automotive voice AI company being acquired by a large automotive software vendor, a standalone European expansion play, or a pivot into a different vertical -- what is the most likely outcome, and is that the outcome you are optimizing for?
