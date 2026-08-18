# Tivara — Investment Memo

**Batch:** S24 (Summer 2024) | **Stage:** Early | **Team:** 2 | **Location:** New York City, NY
**Founded:** 2024
**Founders:** Tej Seelamsetty (CEO), Aumesh Misra (CTO)
**YC Partner:** Gustaf Alstromer
**Website:** https://tivara.com

---

## 1. Industry Reality and Underlying Pain

Medical group practices in the United States operate in a perpetual state of administrative overload. A typical primary care or specialty practice spends 30 to 50% of its total operational cost on administrative staff — schedulers, front-desk coordinators, billing staff, and call center personnel whose primary job is managing patient communication. This administrative burden is not a sign of inefficiency; it is structurally required by the complexity of healthcare operations: insurance prior authorizations, scheduling rules, prescription refill protocols, after-hours triage routing, intake form collection, and appointment reminders all require coordinated human effort.

The phone is the central nervous system of patient communication. Patients call to book appointments, request medication refills, ask billing questions, get lab results, and seek after-hours guidance. Medical groups typically route these calls through in-house front desk staff during business hours and either answering services or voicemail after hours. Both approaches fail in predictable ways: in-hours staff are overwhelmed during peak call volume (Monday mornings, post-weekend), leading to long hold times and abandoned calls; after-hours answering services are expensive, inconsistent, and fail to take meaningful action on patient requests.

The consequences of poor patient communication management are severe: missed appointments that cannot be backfilled, delayed prescription refills that harm adherence, patient dissatisfaction that drives churn to competitor practices, and staff burnout from high-volume, repetitive call handling. For a medical group generating $5 to 20M in annual revenue, even a 5% improvement in appointment capture or a meaningful reduction in no-shows has six-figure economic impact.

---

## 2. Why This Problem Deserves a Company Now

Ambient AI voice capability has crossed the quality threshold required for medical-grade patient communication in 2024 to 2025. Three factors converge.

First, voice AI models now produce speech that is natural enough that patients in studies cannot reliably distinguish AI from human in routine scheduling and refill calls. The communication is no longer a grating experience that drives patients to hang up.

Second, HIPAA-compliant AI infrastructure — compliant data storage, encrypted audio pipelines, Business Associate Agreement-capable cloud services — is now available at a cost that enables a two-person startup to build a compliant product. This was not true even two years ago when the compliance overhead would have required a large engineering and legal team.

Third, EHR integration APIs (Epic, Athenahealth, eClinicalWorks) have matured to the point where a third-party system can read and write scheduling, refill, and patient record data with sufficient reliability for automation. Without this, an AI agent that takes a scheduling request but cannot actually book the appointment is not useful.

Tivara's S24 vintage is important context: this is a company formed specifically to exploit this moment of technical readiness. The founders come from adjacent domains (healthcare software at Stanford, growth at a YC healthcare company) that provide relevant credibility without the organizational inertia of an established healthcare vendor.

---

## 3. What Customers Did Before

Medical groups managing patient communication before Tivara used one or more of the following approaches.

**In-house front desk staff:** The standard model. Front desk staff handle calls during business hours, with call volume spilling into hold queues and abandoned calls. Peak times create predictable overflow that results in patient frustration and lost appointment revenue. Staffing cost is high, turnover is frequent, and training time is significant.

**Commercial answering services:** Third-party medical answering services handle after-hours calls for a per-minute or per-call fee. These services can take messages and route emergencies but typically cannot schedule appointments, request refills, or complete any transaction — they create a callback backlog that front desk staff must clear the next morning.

**Patient portal messaging (MyChart, etc.):** EHR-attached patient portals allow asynchronous messaging but require patient adoption (typically low in older demographics), staff monitoring, and add to the message inbox burden rather than reducing it.

**Automated phone trees (IVR systems):** Legacy interactive voice response systems that route calls but cannot resolve requests autonomously. Patients universally dislike IVR menus and frequently abandon calls.

**Virtual Medical Assistants (VMAs):** Offshore or outsourced virtual assistant services that handle administrative tasks. Better than answering services for transaction completion but expensive ($15 to 25/hour per VMA), require supervision, and have quality consistency issues.

---

## 4. Product Mechanics

Tivara's product is a suite of AI agents that handle inbound and outbound patient phone calls across four primary workflows.

**Scheduling:** Tivara's AI handles appointment booking, rescheduling, and cancellation calls. The agent integrates with the practice's existing EHR/scheduling system, checks real-time availability, applies practice-specific scheduling rules, and books appointments directly — not just takes a message. Available 24/7, so a patient calling at 10 PM to book a Monday morning appointment completes the transaction immediately.

**Prescription Refills:** Handles patient calls requesting medication refills, verifying patient identity and prescription details, routing refill requests to the appropriate provider workflow in the EHR, and communicating expected timelines back to the patient.

**Intake:** Collects patient information before appointments — insurance details, chief complaint, health history updates — via phone before the appointment, reducing wait room time and improving provider preparation.

**After-Hours:** Manages calls received outside business hours with intelligence about urgency — routing genuine emergencies to on-call clinical staff while handling routine requests autonomously without waking anyone up.

All agents operate within HIPAA-compliant infrastructure, with encrypted audio pipelines and appropriate data handling. The YC launch announcement framed the product specifically as automating insurance approval workflows — suggesting prior authorization is also within scope.

---

## 5. Key Wedge and Differentiation

**24/7 availability with transaction completion:** Most competitors (answering services) take messages; Tivara's agents complete transactions. A patient who calls at 11 PM and actually gets their appointment booked is a categorically different experience than one who leaves a voicemail and hopes someone calls back.

**HIPAA-native architecture:** Healthcare AI is not a drop-in application of general-purpose voice AI. Tivara's S24 founding and HIPAA-compliant positioning suggests the founders prioritized compliance from day one — a significant build investment that creates a barrier for fast-follower general-purpose AI startups that would have to retrofit compliance.

**Founder pedigree in healthcare and growth:** Tej Seelamsetty led growth at Fair Square Medicare (YC W20), a healthcare-adjacent company serving Medicare beneficiaries — direct experience with the buying patterns and trust requirements of healthcare organizations. Aumesh Misra did medical imaging software research at Stanford before engineering at Compound (YC S19). The combination of healthcare sales experience and technical depth with healthcare-adjacent systems is a credible founding team.

**EHR integration as moat:** Once integrated with a practice's EHR, Tivara has access to scheduling rules, patient records, and provider workflows deeply customized to that practice. Integration creates switching cost and data access that is difficult for a generic voice AI competitor to replicate quickly.

---

## 6. Customer Profile

Tivara's target customer is an independent medical group practice: typically 3 to 20 providers in primary care, internal medicine, pediatrics, OB/GYN, or specialist categories (orthopedics, cardiology) that generate $2 to 30M in annual revenue and have a call volume that strains their front desk capacity.

The economic buyer is the practice administrator or CFO — the person responsible for operational cost and revenue capture who watches abandoned call rates on their phone system dashboard, hires and re-trains front desk staff constantly due to turnover, and loses weekend appointment opportunities because no one answers the phones.

Secondary buyer: hospital-affiliated medical groups and large multi-specialty practices (50+ providers) where scale creates even greater call management burdens. These buyers may require more complex integration and enterprise purchasing processes.

---

## 7. Business Model and Pricing

Tivara's pricing is not publicly disclosed, but the healthcare AI communications market has established pricing conventions. Monthly subscription per practice location is the most common model, typically ranging from $500 to 3,000/month per location depending on call volume caps and feature set. Per-workflow pricing creates natural land-and-expand motion — a practice starts with one use case (scheduling), proves ROI, and adds additional workflows (refills, intake, after-hours).

If prior authorization automation is included, the value proposition and pricing ceiling both increase significantly. Prior authorization is one of the most time-consuming and expensive administrative workflows in medical practices, with documented costs of $50 to 100+ per authorization request.

At a team size of 2, Tivara is in a very early revenue stage — likely a handful of design-partner or early-revenue customers. The S24 batch gives them approximately 12 to 18 months of post-YC runway to build initial traction before needing to fundraise.

---

## 8. Competitive Landscape

**Conversational AI in healthcare (Nuance/Microsoft DAX, Abridge, Suki):** These companies focus primarily on clinical documentation (ambient scribe) rather than patient-facing phone communication. Different workflow, different buyer (physicians vs. practice administrators), not direct competitors.

**Patient communication platforms (Relatient, Luma Health, Klara):** Text-based and portal-based patient engagement tools that handle appointment reminders, recalls, and two-way messaging. Direct adjacencies — they solve overlapping problems via asynchronous channels. They are potential competitive threats if they add voice AI capabilities.

**AI phone scheduling (Hyro AI, Syllable, Notable Health):** Direct competitors building AI voice systems for healthcare patient communication. Hyro and Syllable are both well-funded and have enterprise healthcare relationships. This is the most important competitive set to diligence. Tivara must differentiate on onboarding speed, depth of EHR integration, and workflow breadth.

**Medical answering services (MAP Communications, Answering365):** The legacy incumbent Tivara displaces. They compete on price and familiarity. Tivara's advantage is transaction completion and 24/7 intelligent response rather than message-taking.

**General-purpose voice AI platforms (Bland AI, Vapi, Retell AI):** General-purpose platforms that developers can configure for healthcare. The risk is a competitor practice administrator configuring one of these platforms and undercutting Tivara on price. Tivara's moat is HIPAA compliance, pre-built EHR integrations, and healthcare-specific training.

---

## 9. Expansion Path

**Workflow breadth:** Natural extensions beyond the current four workflows include: insurance verification, patient satisfaction follow-up calls, recall campaigns (patients due for annual physicals or screenings), and billing inquiries. Each new workflow increases ACV per customer and switching cost.

**Prior authorization automation:** The YC launch announcement specifically mentioned prior authorization — a workflow with extraordinary administrative burden and well-documented economic impact.

**Multi-location practices and health systems:** Moving from single-location practices to multi-location medical groups dramatically increases ACV per contract. A 50-location practice paying $1,500/month per location is a $900K ARR customer.

**Specialty-specific depth:** Primary care is the broadest market, but specialty practices (orthopedics, cardiology, dermatology) have distinct scheduling rules and refill protocols. Building specialty-specific configurations creates more defensible product-market fit.

**EHR partnership channels:** Partnering with major EHR vendors (Epic, Athenahealth, eClinicalWorks) as an integrated marketplace partner creates distribution leverage — appearing in the Epic App Orchard reaches thousands of practices at low customer acquisition cost.

---

## 10. What Is Missing from Public Data

- **EHR integration depth and breadth:** Which EHR systems does Tivara integrate with today, and at what depth (read-only vs. read-write, scheduling API vs. clinical data)? An AI scheduling agent that cannot actually write appointments to the EHR is not a useful product.
- **Customer count and early ARR:** With a team of 2 in S24, Tivara is extremely early. How many live customer practices are there, and what is the early revenue signal?
- **Clinical workflow accuracy:** The core risk in healthcare AI is errors — a refill request routed to the wrong provider, a scheduling rule violated, a triage decision that sends a patient to urgent care when they needed the ER.
- **Prior authorization scope:** The launch announcement mentioned PA automation, but the website does not highlight it prominently. Is PA automation live, in development, or on the roadmap?
- **HIPAA audit status:** Has Tivara undergone a third-party HIPAA security audit? This is a requirement for most medical group customers before signing a contract.
- **Competitive win/loss rate:** Which competitors Tivara is evaluated against in sales processes and where it wins or loses is essential for assessing the competitive dynamic.

---

## 11. Founder Interview Questions

1. Tej, you led growth at Fair Square Medicare — can you describe specifically how that experience shaped your understanding of how healthcare organizations buy software and what objections you encountered that now inform Tivara's sales process?

2. Which EHR systems does Tivara integrate with today, and what level of API access do those integrations give you — specifically, can Tivara write appointments directly into Epic or Athenahealth, or does it create a task for a human to complete?

3. What is your current count of live customer practices, and can you share any early data on call abandonment rate improvement or appointment capture lift that you have measured in production?

4. Prior authorization was featured in your YC launch but not prominently on the website — is PA automation live, and if so, what does that workflow actually look like end-to-end in practice?

5. How does Tivara handle edge cases where the AI cannot resolve a patient request — what is the escalation flow, and what percentage of calls today require a human handoff versus AI resolution?

6. Walk me through your HIPAA compliance architecture — specifically, where is call audio stored, who has access to it, and have you had any practice prospect ask for a third-party security audit?

7. You have two founders and are at a very early stage — what have you learned about the medical group buying process that has surprised you, and how long does a typical sales cycle take from first contact to go-live?

8. Hyro AI and Syllable are well-funded direct competitors — when you have lost a deal, what was the reason, and when you have won, what was the deciding factor?

9. Your FAQ mentions that Tivara escalates calls the AI cannot handle — what is your observed error rate in patient-facing interactions, and has any error in production caused a patient safety issue or customer complaint?

10. If you raise a Seed round, what are the three specific technical and commercial milestones you are targeting before raising a Series A — and what is the single most dangerous assumption currently embedded in your model?
