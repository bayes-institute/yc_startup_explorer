# Investment Memo: Dodo

**Batch:** S24 (Summer 2024)
**Category:** AI / Health Tech / Conversational AI / Veterinary and Dental
**Stage:** Seed / Series A
**Analyst Date:** 2026-08-10

---

## 1. Executive Summary

Dodo is an AI-powered communications platform -- effectively an AI receptionist and front-desk automation engine -- built specifically for veterinary and dental clinics. The multi-agent system handles inbound and outbound calls, texts, and web interactions across scheduling, prescription refills, patient intake, reminders, recalls, and emergency routing, integrating read/write into practice management systems (PMS) to take real action rather than just surface information. Founded by three Stanford engineers with deep healthcare software experience, Dodo self-describes as "the largest and most established voice AI for veterinary clinics" -- a claim supported by hundreds of clinic deployments, millions of annual interactions, and an enterprise rollout across CareVet's 200+ location network. This is a compelling vertical AI bet with demonstrated scale, a defensible data moat, and a clear expansion path from veterinary into adjacent clinic markets. The S24 cohort delivered a company that looks considerably more mature than typical batch-mates.

---

## 2. Problem and Market Opportunity

Veterinary and dental clinic front desks are among the most operationally strained environments in healthcare. The core problem is structural: clinics are high-volume, high-complexity communication environments where every call matters both clinically (a missed emergency after hours can cost a patient's life) and commercially (a missed recall call means lost revenue). The specific pain points are:

- **Missed Calls:** Clinics routinely miss 20 to 40% of inbound calls during peak hours; voicemail drop-off is universal.
- **After-Hours Coverage Gap:** Owners cannot economically staff 24/7 coverage; an unanswered emergency call is a liability.
- **Repetitive Workflows:** Appointment booking, prescription refill routing, new patient registration, and recall outreach are high-volume, low-judgment tasks that drain skilled staff.
- **Staffing Crisis:** Veterinary and dental support staff are chronically difficult to hire and retain; labor costs rise faster than revenue in most practices.

The total addressable market is substantial:
- **Veterinary:** Approximately 30,000 veterinary clinics in the US; global market is larger.
- **Dental:** Approximately 185,000 dental practices in the US.
- **Combined:** A front-desk automation platform capturing even $500 per month per location across the US veterinary and dental market alone represents a $1B+ annual opportunity.

Dodo's claim of millions of client interactions annually for hundreds of clinics implies meaningful early penetration of the vet market, with dental as an emerging second beachhead.

---

## 3. Product and Technology

Dodo's product architecture is a multi-agent system built for production-grade clinical environments.

**Inbound (Receptionist Functions)**
- 24/7 call answering with zero hold time
- New client registration and returning client identification
- Appointment booking by species, visit type, provider, and operatory availability
- Emergency detection, ER information, and on-call team alerting
- Prescription refill intake, record verification, and DVM routing
- Callback request management

**Outbound (Growth Engine Functions)**
- Proactive hygiene recall and overdue appointment outreach
- Appointment reminders and confirmation
- Same-day slot filling from waitlists when cancellations open
- Reactivation campaigns for lapsed patients

**Technical Infrastructure**
- **Dodo AI Engine:** Proprietary models for clinical understanding, intent detection, and natural conversation -- species-aware, procedure-aware, and urgency-aware.
- **PMS Integration Layer:** Authenticated read/write access to practice management systems -- schedules, records, medications, notes. Not just surface-level lookup: actual system action.
- **Conversation Engine:** Multi-channel orchestration across calls, texts, and web chat, guided by clinic SOPs.
- **Analytics and Monitoring:** Real-time dashboards, call scoring, continuous performance optimization.
- **Enterprise Controls:** Group-wide policy management, regional customization, per-location configuration, full audit trails.

**Compliance:** HIPAA, GDPR, end-to-end encryption, audit logs -- appropriate for healthcare data handling.

The PMS read/write integration is the critical differentiator. An AI that can only look up information is a call deflection tool; an AI that can actually book the appointment, add the prescription to the record, and update the waitlist is a staff replacement. Dodo appears to have achieved the latter.

---

## 4. Business Model

Dodo's business model is most likely a per-location SaaS subscription, potentially with usage-based components tied to call and interaction volume. At $500 to $2,000 per month per location (a reasonable range for front-desk automation in healthcare), the revenue math is significant at hundreds of clinics and growing. Enterprise customers like CareVet (200+ locations) would represent multi-year platform contracts with volume discounts. The "book a demo" acquisition motion for clinics and the enterprise sales motion for groups suggest a dual-track commercial approach.

---

## 5. Traction and Customer Validation

Dodo's traction signals are strong for a two-year-old company:

- **Hundreds of clinics worldwide** -- a rare self-description for a YC S24 company, typically 18 months post-batch.
- **Millions of client interactions annually** -- meaningful volume that generates training data and clinical AI improvements.
- **CareVet Enterprise Rollout:** 200+ clinic locations, described as a flagship case study. CareVet is one of the largest veterinary groups in the US.
- **Dual Market Validation:** Veterinary (primary, established) and dental (secondary, in growth) with distinct product pages and positioning -- suggesting live revenue in both verticals.
- **HIPAA and GDPR Compliance:** Achieved, a meaningful implementation milestone and signal of enterprise readiness.
- **1 Open Job Posting:** Indicates the company is growing and has resources to hire.
- **YC Partner:** Gustaf Alstromer (consumer and B2B growth expert) -- strong group partner for a product with consumer-facing interaction design.

---

## 6. Competitive Landscape

The AI front-desk automation space for healthcare clinics has attracted multiple players:

| Competitor | Vertical Focus | Position |
|---|---|---|
| Weave | Dental, optometry, medical | $100M+ raised; multi-feature platform |
| Podium | Local businesses including dental | $200M+ raised; messaging-focused |
| Relatient | Health systems, hospitals | Enterprise scheduling automation |
| Luma Health | Multi-specialty health | Patient engagement platform |
| PetDesk / VetHero | Veterinary | Reminder and communication tools |
| Covetrus | Veterinary | Practice management plus communication |

Dodo's key differentiators:

1. **PMS Integration Depth:** Actual read/write access vs. surface-level lookup. Most competitors send messages; Dodo books the appointment.
2. **Clinical AI Specialization:** Species-aware (vet), procedure-aware, urgency-triage-capable AI -- not a generic voice bot adapted for clinics.
3. **Multi-Agent Architecture:** Handles the full communication lifecycle (inbound plus outbound plus analytics) from a single platform.
4. **Veterinary Market Leadership:** Self-claimed and apparently substantiated -- hundreds of deployments create a training data flywheel that is a compounding moat.

---

## 7. Team Assessment

**Dominik Moehrle (Co-Founder)**
- Data Science, Stanford
- Founded beam.ai (prior AI venture)
- Built and scaled four products in the healthcare space -- this is not a first attempt
- Teaches at equala.org -- suggests a learning-minded, mission-oriented founder

**Julius Hillebrand (Co-Founder)**
- Stanford Engineering plus Oxford PPE (Politics, Philosophy, Economics) -- an unusual and complementary combination
- Bootstrapped an investment tool to $2M+ AUM -- demonstrated commercial instinct
- Led one of Oxford's largest university organizations (1,000+ members) -- operational and people leadership
- Former child actor -- a memorable biographical note suggesting range

**Tim Reinhart (Co-Founder)**
- CS, Stanford plus Robotics, ETH Zurich
- Built autonomous drone systems at a leading robotics lab -- real-time AI systems experience directly applicable to production-grade voice agent reliability
- Mobile computer vision applications -- relevant for multi-modal AI processing

Three Stanford engineers, one with ETH Zurich robotics depth, collectively bring AI research, healthcare product, and enterprise operations experience. The combination of Dominik's four prior healthcare products and Tim's robotics and real-time systems background is particularly well-suited to the technical challenges of clinical AI deployment.

---

## 8. Go-to-Market Strategy

Dodo's go-to-market operates on two tracks:

**SMB and Individual Clinic (Bottoms-Up)**
- Demo-request funnel via veterinary-specific and dental-specific landing pages
- Onboarding cohort model -- structured group onboarding to scale implementation efficiently
- Start-after-hours-only option reduces initial adoption friction (no disruption to existing workflows)
- Supported go-live with continuous optimization

**Enterprise and Group Practices (Top-Down)**
- Dedicated implementation teams for multi-location deployments
- Group-wide policy configuration and regional customization capabilities
- CareVet (200+ locations) as the flagship reference for enterprise procurement conversations
- Pipeline potential: large veterinary consolidators (Mars Petcare, VCA, National Veterinary Associates) and dental service organizations represent massive contract opportunities

**Vertical Expansion**
- Veterinary established; dental in active expansion
- The multi-agent platform and PMS integration architecture can extend to additional specialty clinic types without fundamental re-architecture

---

## 9. Key Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| PMS integration complexity across dozens of systems | High | Deep integration is the moat; hard to replicate quickly |
| AI error rate in clinical contexts (wrong booking, missed emergency) | High | Human override capabilities; call scoring and monitoring; audit trails |
| Well-funded competitors (Weave, Podium) building voice AI | High | Clinical AI specialization and PMS depth are not achievable with a feature add; Dodo has a two-year head start |
| Regulatory risk around AI in healthcare communications | Medium | HIPAA and GDPR compliance already achieved; consented interactions; human escalation |
| Dependency on a few large enterprise contracts | Medium | Hundreds of individual clinics provide diversification |
| Dental expansion requires different PMS integrations and clinical context | Medium | Dental-specific PMS partnerships and clinical training already underway |

---

## 10. Investment Thesis

Dodo is executing on the right thesis -- vertical AI for healthcare clinic communications -- with the right team, at the right time, and with measurable evidence of real-world success. The veterinary market has specific characteristics that make it an excellent AI beachhead: high call volume, consistent workflows, significant labor scarcity, and growing corporate consolidation (which creates enterprise contract opportunities). The PMS read/write integration is a genuine technical moat -- it turns Dodo from a voice bot into an autonomous staff member, and building that integration layer across dozens of PMS systems represents significant sunk cost that competitors must match.

At a team of six, millions of interactions annually, and enterprise validation at a major veterinary group, Dodo is ahead of where a typical S24 company would be at this stage. The investment thesis is a bet on continued vertical expansion (dental, then adjacent specialty clinics), compounding clinical AI quality from interaction data, and enterprise consolidator adoption as the veterinary and dental industries continue to professionalize.

---

## 11. Recommendation

**High Conviction -- Lead or Participate in Series A**

Dodo has demonstrated the product works, the market wants it, and the team can execute at enterprise scale. The combination of hundreds of SMB customers, a major enterprise rollout, and a clear second-market expansion into dental makes this a credible Series A candidate. Key diligence priorities: ARR and growth rate (expecting $3M to $10M ARR range given traction signals), gross margin on a per-location basis, CareVet contract structure and renewal terms, and technical assessment of PMS integration breadth and reliability. A reference call with CareVet operations leadership is essential.

---

## 10 Questions for the Founders

1. What is your current ARR, and how does it break down between veterinary (established) and dental (expansion)? What is your month-over-month growth rate over the past six months?
2. The CareVet rollout across 200+ locations is a significant enterprise deal. What is the ACV of that contract, and what do renewal terms look like? What drove them to choose Dodo over alternatives?
3. How many PMS systems are you integrated with for veterinary, and how many for dental? Which integrations represent the largest remaining unlock for your TAM?
4. What is your average clinic-level payback period and net revenue retention? Are clinics expanding (more call volume, outbound campaigns) over time?
5. You describe handling millions of interactions annually -- what does your gross margin look like per interaction, and how does AI inference cost scale with volume? What do unit economics look like at steady state per clinic?
6. How do you measure and guarantee AI accuracy for clinically sensitive interactions? What happens when Dodo misroutes an emergency call or books an incompatible appointment? What is your error rate and how do you handle error recovery?
7. Beyond veterinary and dental, what is your prioritized expansion roadmap for additional clinic verticals? What makes those verticals structurally similar to your current markets?
8. Dominik has built four healthcare products before Dodo. What specifically did you learn from those experiences that informed Dodo's architecture and go-to-market?
9. The dental market is structurally different from veterinary (different PMS systems, different patient communication patterns, dental service organizations vs. independent practices). What has surprised you about the dental market since you entered it?
10. How do you think about the long-term competitive moat -- is it primarily the training data from millions of clinical interactions, the PMS integration depth, the brand within the veterinary community, or something else?
