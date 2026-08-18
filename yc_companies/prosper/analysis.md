# Investment Memo: Prosper AI

**Batch:** S23 | **Stage:** Series A | **Location:** New York City, NY | **Team:** 9 | **Founded:** 2023

---

## 1. Industry Reality and Underlying Pain

Healthcare administration is one of the most labor-intensive and costly verticals in the US economy. The administrative burden accounts for an estimated $200-$450 billion in annual waste. A significant portion flows through phone calls: patients scheduling appointments, staff verifying insurance benefits, billing teams chasing claims status, and prior authorization requests that require hours of hold time with payors.

The structural problem is that healthcare operations depend on real-time bilateral voice communication with entities -- patients, insurance companies, government payors -- that do not offer reliable digital APIs. A patient who needs to reschedule an appointment typically calls. An insurance benefit verification requires a human to navigate an IVR, hold for 20 minutes, and transcribe data into an EHR field. Prior authorizations for expensive procedures can require 45-minute phone marathons. These workflows are performed by human medical receptionists, patient access coordinators, revenue cycle staff, and billing specialists who are expensive, difficult to hire, and prone to data entry errors.

---

## 2. Why This Problem Deserves a Company Now

Voice AI quality has crossed the clinical usability threshold. As of 2024-2026, AI voice agents can conduct multi-turn conversations indistinguishable from human agents in structured workflows. Latency has dropped below the threshold of noticeable artificiality.

EHR integration infrastructure matured. Prosper claims 80+ EHR integrations reflecting the maturation of the FHIR standard and HL7 interfaces. This was not commercially viable at scale three years earlier.

Funding validation from a16z. The June 2026 $30M Series A led by Andreessen Horowitz is the strongest possible third-party signal of product-market fit and commercial traction. a16z does not lead $30M rounds in healthcare AI without seeing meaningful revenue, strong NRR, and a plausible path to category leadership.

Labor market pressure: The medical receptionist and patient access coordinator workforce is chronically understaffed. Healthcare providers face a structural hiring gap that AI agents can fill.

---

## 3. What Customers Did Before

Before Prosper, healthcare providers addressed administrative call volume through in-house staffing of dedicated patient access teams and billing specialists (typically $35,000-$55,000 per FTE annually with high turnover), offshore BPO call centers in the Philippines or India (lower cost but compliance risk and accent barriers with elderly patients), legacy IVR systems that deflect simple inquiries but cannot conduct adaptive conversations, practice management software add-ons that send automated reminders but cannot handle inbound scheduling or outbound benefit verification, and manual EHR entry by staff conducting verification calls simultaneously.

None of these approaches fully automated the high-complexity phone workflow layer.

---

## 4. Product Mechanics

Prosper builds AI phone agents handling both inbound (patient-facing) and outbound (payor-facing) calls across four primary workflow categories:

Patient Access: Appointment scheduling and rescheduling (inbound from patients), patient reminders and no-show outreach (outbound to patients).

Revenue Cycle Management (RCM): Benefits verification (outbound to insurance companies), claims status checks (outbound to payors), patient balance reminders and payment facilitation (outbound to patients), prior authorization initiation and status tracking.

The agents integrate bidirectionally with 80+ EHR systems -- reading patient records to contextualize conversations and writing back structured data (scheduled appointment, verified benefits, authorization number) without human intervention. A no-code customization interface allows provider staff to modify agent scripts without engineering involvement. A 3-week go-live timeline is a significant competitive claim in a market where healthcare IT integrations typically take 3-6 months.

---

## 5. Key Wedge and Differentiation

Domain-specific workflow depth: General-purpose AI voice agents (Bland AI, Vapi, Retell) provide infrastructure but require customers to build healthcare-specific logic. Prosper has pre-built the scripts, exception handling, and EHR integrations for the specific workflows that drive the most administrative cost in healthcare.

EHR integration breadth: 80+ integrations is a substantial technical investment that creates a moat through switching cost. Each new integration adds to the library; each deployment reinforces its value.

Founder operator credibility: Xavier de Gracia managed 800+ customer service agents and 300 phone sales reps at scale, combined with Bain healthcare PE advisory. Josep Mingot led product at Coverwallet (scaled from 3 PMs to 40+ before Aon acquisition) and has AI research background.

Outcome metrics: Claims of 50% cost reduction and 3x productivity improvement suggest agents are completing end-to-end workflows, not just deflecting calls.

---

## 6. Customer Profile

Primary beachhead: Specialty care providers (orthopedics, dermatology, behavioral health, dental groups) with 5-50 providers per group, high administrative call volume, and reimbursement models that make RCM efficiency directly accretive to revenue. These groups have enough scale to justify the investment but not enough IT staff to slow implementation.

Secondary target: Multi-site primary care networks and hospital-affiliated ambulatory care networks that have standardized on major EHRs (Epic, Athenahealth, eClinicalWorks).

Enterprise path: Large health systems (100+ provider groups) where the administrative cost opportunity is largest but the sales cycle and IT procurement is most complex.

Decision maker: VP of Operations, VP of Revenue Cycle, or Chief Administrative Officer measuring success in cost per call handled, first-call resolution rate, and claims denial rate.

---

## 7. Business Model and Pricing

Not fully disclosed publicly. The $30M Series A and thousands of daily calls suggest a business at meaningful scale.

Likely structure: Usage-based pricing at a per-call or per-minute rate that aligns cost directly with volume and makes ROI calculation straightforward for the buyer. Most AI voice agent companies price this way at early stage. A platform subscription plus usage overage model (monthly base fee per location or per provider) creates a revenue floor while maintaining upside from high-volume customers.

With dozens of providers handling thousands of daily calls, and assuming 500-2,000 calls per provider per month at $0.05-$0.20 per call, run-rate ARR could be in the $1M-$5M range pre-Series A, with a growth trajectory justifying the $30M round.

---

## 8. Competitive Landscape

Direct competitors include Notable Health (AI-powered patient intake and administrative automation, focused on health system enterprise segment), Hyro (AI voice and chat for healthcare focused on patient access and scheduling), Bland AI / Vapi / Retell AI (general-purpose AI voice infrastructure that lacks EHR integrations and workflow depth), and Relatient / Kyruus (patient scheduling and access platforms with scheduling automation features).

Key differentiation vs. Hyro and Notable: Prosper coverage of both patient-facing AND payor-facing calls (benefits verification, claims status, prior auth) positions it as a revenue cycle automation tool, not just a patient engagement tool. This dual-sided positioning addresses a larger share of the administrative cost base.

---

## 9. Expansion Path

Near-term (12-24 months): Deepen penetration in specialty care, expand EHR integration library, add outbound payor call coverage for more payor types. Build case studies across orthopedics, behavioral health, and dental.

Medium-term: Expand into the payor side -- building agents that handle inbound provider inquiries at insurance companies in addition to outbound calls from providers. This platform for both sides of the phone call position would be unique.

Long-term: The AI-first operating system for healthcare vision implies moving beyond phone calls to encompass the broader administrative workflow layer -- eligibility in real time, automated prior auth submission, claims scrubbing and denial management. Each expansion increases ACV and stickiness.

Geographic expansion: Healthcare administrative labor arbitrage is global; Prosper agents could displace offshore operations in markets where English-language healthcare administration exists (UK, Australia, Canada).

---

## 10. What Is Missing from Public Data

Revenue and NRR: The most critical missing metric. A 50% cost reduction claim and $30M a16z round suggest strong unit economics, but NRR from the first customer cohort would confirm whether customers are expanding or churning after initial deployment.

Payor acceptance rate: Whether payors (insurance companies) are accepting calls from AI agents or flagging them as automated. This is a legitimate regulatory and operational risk.

Clinical accuracy and liability: Whether any adverse events (missed appointment, incorrect benefit verification) have triggered liability questions, and how Prosper handles errors.

Team composition: With 9 employees post-$30M Series A announcement, the company is about to scale rapidly. Hiring plan and org design will determine execution velocity.

Prior authorization success rate: What percentage of prior auth calls result in successful authorization vs. human escalation?

---

## 11. Founder Interview Questions

1. What percentage of your calls today are handled end-to-end by the AI agent without human escalation, and how does that differ by workflow type (scheduling vs. benefits verification vs. prior auth)?
2. How are major payors (United, Aetna, Cigna) responding to receiving calls from AI agents -- are they detecting and blocking them, and how are you addressing that?
3. What is your NRR from your first 12 months of customers, and what is the primary driver of expansion -- more call types, more locations, or more call volume at the same locations?
4. With a $30M Series A and a 9-person team, what does your hiring plan look like over the next 12 months, and which roles are most critical?
5. What is your 3-week go-live claim based on -- what work happens in those 3 weeks on the customer side vs. your side, and where do deployments actually slip?
6. How do you handle EHR write-back errors -- if the agent incorrectly schedules an appointment or records a wrong benefit detail, what is the correction workflow and who is liable?
7. Prior authorization is notoriously complex with different requirements per payor, per procedure, per provider type. What percentage of your prior auth workflows can you fully automate today vs. require human hand-off?
8. What is your strategy for expanding from the specialty care beachhead into large health systems with complex IT governance and Epic as the standard EHR?
9. How do you think about the regulatory risk if CMS or state regulators require disclosure that a patient is speaking with an AI rather than a human?
10. What is the specific unit economic model -- do you price per call, per minute, per provider, or on an outcomes basis, and what does payback period look like for a typical customer?
