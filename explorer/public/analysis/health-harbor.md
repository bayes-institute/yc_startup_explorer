# Health Harbor - VC Investment Memo

**Company:** Health Harbor | **Batch:** S23 (Summer 2023)
**Category:** Healthcare IT, SaaS, B2B, AI, Billing
**Location:** San Francisco, CA | **Team Size:** 4
**Website:** https://healthharbor.co/

---

## 1. Industry Reality and Underlying Pain

Healthcare revenue cycle management is one of the most friction-laden administrative
processes in the US economy. Benefits verification -- confirming what a patient's
insurance will pay for a specific service before it is rendered -- is a mandatory
upstream step that every clinical practice must complete for every insured patient.
Without it, providers risk billing denials, delayed reimbursements, and write-offs
representing 5-15% of gross revenue.

A mid-sized private medical practice or dental office may process dozens to hundreds
of insurance verifications per week. Staff pick up the phone and call insurance carrier
lines -- navigating IVR menus, waiting on hold for 15-45 minutes per call, and
manually transcribing information. When practices outsource to BPOs, turnaround slows
to 2-3 days, accuracy depends on individual call agents, and coverage for smaller
payors is inconsistent.

Specialty dental payors -- such as Seledent and many regional carriers -- have never
built digital portal access for benefits queries. They remain phone-call-only. Any
solution dependent on API or portal integration simply cannot reach them. Front-desk
staff at a busy practice spend 30-40 hours per week on insurance calls. That labor is
expensive, repetitive, and error-prone.

---

## 2. Why This Problem Deserves a Company Now

**Generative AI voice capability maturation.** Prior to LLMs capable of real-time
spoken conversation, automating a complex, branching phone call with an insurance
representative was not tractable. The call involves navigating IVR trees, responding
to live agent questions, clarifying member identifiers, and capturing structured
benefit data under conversational uncertainty. LLMs crossed this threshold in
2022-2023, making the workflow automatable for the first time.

**No digital alternative for a meaningful market segment.** Unlike EHR integrations
or clearinghouse APIs that digitally query major national payors (UHC, Aetna, Cigna,
BCBS), phone calls remain the only channel for hundreds of smaller and regional payors.
A phone-native AI solution captures the entire market.

**The labor market for billing staff has tightened.** Post-pandemic, healthcare
administrative staff turnover is elevated and wages have risen. Health Harbor claims
savings of up to 40 hours per week per clinic -- the ROI case has never been cleaner.


---

## 3. What Customers Did Before

**In-house staff calling.** Dedicated front-desk or billing staff spending significant
portions of their week on hold with insurance. Results are inconsistent: questions get
skipped, agents miss edge cases, and the clinic has no audit trail of what was confirmed.

**Outsourced human BPOs.** Third-party billing companies and offshore call centers
(e.g., Coronis Health, Infinx, IOA) offer benefits verification services. Median
turnaround is 2-3 days. Quality varies by individual agent and per-verification costs
remain high. Coverage of obscure payors is often limited.

**Digital portals and clearinghouse APIs.** Services like Availity, Waystar, and Change
Healthcare offer automated eligibility checks for major national carriers but cannot reach
the phone-only long tail. Practices still need human fallback for the remainder of their
payor mix.

Health Harbor eliminates the phone call entirely for the clinic, replacing all three paths
with a single AI-executed call service.

---

## 4. Product Mechanics

Health Harbor's core product is a generative AI system that calls insurance companies by
phone on behalf of healthcare clinics. The workflow: (1) the clinic submits a patient
insurance record and the benefit questions needed (deductibles, copays, in-network status,
visit limits); (2) Health Harbor's AI places the call -- navigating IVR, waiting on hold,
engaging live agents -- and extracts the relevant benefit data; (3) the clinic receives a
structured benefits verification report within 24 hours.

The AI is payor-agnostic: as long as an insurance company has a phone line, Health Harbor
can call them, including regional dental payors and medical carriers with no digital portal.

Key product properties:
- **Consistency:** Same verification script every time -- no skipped questions
- **Speed:** 24-hour turnaround vs. the 3-day median for human outsourcing
- **Coverage breadth:** Reaches payors that portal-only competitors cannot
- **Audit trail:** Every call is logged and structured for dispute resolution

---

## 5. Key Wedge and Differentiation

Health Harbor's primary wedge is phone-native AI in a market that has assumed phone calls
are irreplaceable. Existing software incumbents (Waystar, Availity) built their businesses
around digital data exchange, gated by payor adoption of electronic standards. Health Harbor
short-circuits this constraint by automating the phone channel directly.

The deeper moat over time is data accumulation: every call Health Harbor's AI makes against
every payor builds a dataset of IVR structures, hold times, agent dialogue patterns, and
benefit data formats. This proprietary payor knowledge base -- usable for optimizing future
call routing and offering predictive benefit estimates -- becomes defensible.


---

## 6. Customer Profile

**Primary target:** Private medical practices and dental offices in the US. The ideal
early customer is a practice with 3-15 providers where billing staff spend 10-40 hours
weekly on insurance calls, with a mixed payor base that includes regional or specialty
insurers not accessible via digital portals. Dental practices are a particularly strong
fit given the higher proportion of phone-only payors.

Secondary targets: multi-location DSOs (dental service organizations), large physician
groups, and outpatient specialty practices in physical therapy, chiropractic, and
dermatology.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The likely model is one or a combination of:
- **Per-verification pricing:** A per-call fee (industry range: $1-5 per verification
  for offshore human services; Health Harbor's AI cost structure should allow below-human
  price points)
- **Monthly subscription with volume tiers:** Platform fee based on practice size or
  verification volume
- **EHR-integrated SaaS:** Fixed monthly fee integrating with Dentrix, Eaglesoft, Epic, or
  eClinicalWorks

The value proposition: a practice spending $25-35/hour on staff time for 40 hours/week
incurs $1,000-1,400/week in labor cost alone. Even a $500-1,000/month subscription
represents compelling ROI. Revenue scales with clinic patient volume and payor mix
complexity, creating natural upsell paths.

---

## 8. Competitive Landscape

**Human BPO services** (Coronis Health, Infinx, IOA, Omega Healthcare): lower speed,
person-to-person quality variance, significant labor cost overhead.

**Digital eligibility platforms** (Waystar, Availity, Change Healthcare/Optum): API/portal-
based, cannot reach phone-only payors, no voice capability.

**Practice management system add-ons** (Epic Ava, Dentrix Ascend): narrow payor coverage,
tightly coupled to specific EHR stacks.

**Status quo:** In-house staff calling; offshore BPOs bundled within larger RCM outsourcing.

**Potential entrants to watch:** AI healthcare companies building voice agents (Nabla, Suki,
Abridge currently focus on clinical documentation but the space will grow crowded); larger
RCM players (Waystar, Optum) acquiring or building their own AI voice layer.

Health Harbor's durable advantage is being first to build a specialized model trained on
insurer phone trees and agent conversations -- a niche dataset that large horizontal voice
AI players will not prioritize.


---

## 9. Expansion Path

**Near-term:** Add prior authorization calls (the highest-pain payor interaction for
physicians); add claims status and denial follow-up calls; deepen dental focus alongside
medical.

**Platform:** Become the general-purpose AI voice layer for all payor interactions -- prior
auth, claims disputes, credentialing inquiries. Build a payor intelligence product from
proprietary data on hold times, denial rates, and benefit structures.

**Distribution:** Integrate into major dental and medical practice management systems as
a native module; partner with group purchasing organizations for dental chains and physician
networks for bulk distribution.

**Business model evolution:** Offer payor-side benefit intelligence as a subscription
product for insurance brokers and employers, layering SaaS revenue on top of services
revenue.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR or active clinic count disclosed. Traction
  relative to S23 batch timing is unknown.
- **Pricing structure:** No public pricing. Per-verification vs. subscription model choice
  determines revenue quality and scalability.
- **HIPAA compliance posture:** No public disclosure of SOC 2 or HIPAA BAA processes.
  Handling PHI in AI voice calls requires robust technical safeguards.
- **Error rate and dispute resolution:** What happens when the AI captures incorrect
  benefit data? Does Health Harbor offer guarantees? Error rates vs. human baselines
  are critical to evaluate.
- **Payor cooperation risk:** Some payors have begun flagging AI-generated calls.
  The regulatory and payor-relations risk is real and not publicly addressed.
- **LLM and voice stack:** Whether built on proprietary models or commodity APIs
  (OpenAI, ElevenLabs, Deepgram) is material to long-term technical defensibility.
- **Churn and retention:** Whether clinics that try the service continue or revert.
- **Founder team depth:** Alan Liu is the sole named founder. A four-person team at
  S23 stage is thin for a product requiring healthcare compliance, enterprise sales,
  and AI engineering simultaneously.

---

## 11. Founder Interview Questions

1. What is your current ARR and how many clinics are actively using Health Harbor
   today -- and what does weekly verification volume look like per clinic?
2. How does your AI handle the moment a live insurance agent asks an unexpected
   question or requests information not in the patient record -- what is the
   fallback, and how often does it occur?
3. Several payors have begun detecting and refusing AI-generated calls. How have you
   approached this technically and in carrier relationships, and what is your regulatory
   posture if payors escalate restrictions?
4. What is your HIPAA compliance architecture -- specifically how PHI is handled
   during call recording, transcription, and storage -- and do you have a signed
   BAA process with clinics?
5. Walk me through full unit economics: what does it cost per verification in
   AI/telephony infrastructure, at what price point are you selling, and what does
   the margin profile look like today versus at scale?
6. Who are your five longest-tenured customers, what is their monthly verification
   volume, and what does your retention curve look like at 3, 6, and 12 months?
7. Prior authorization is the highest-pain payor interaction for physicians -- is
   that on your roadmap, and what would it take to enter that adjacent workflow?
8. How are you thinking about EHR integration -- are you building native connectors
   to Dentrix, eClinicalWorks, or Epic, and what is the GTM motion for those channels?
9. Some incumbents (Waystar, Optum) have significant distribution moats and could
   acquire their way into this space -- what is your specific defensibility if one
   of them launches an AI voice product in the next 18 months?
10. Alan, your background is in AI at Meta and Nuro -- strong technical foundation,
    but healthcare billing is a specialized domain. How have you built institutional
    knowledge of the healthcare payor system, and who on the team owns
    clinical/billing expertise?
