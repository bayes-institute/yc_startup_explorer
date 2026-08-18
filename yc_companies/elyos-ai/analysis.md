# Elyos AI — Investment Memo

**Batch:** S23 | **Stage:** Series A ($1.3M raised, Feb 2026) | **Location:** London, UK | **Team:** 20

---

## 1. Industry Reality and Underlying Pain

Trades and field service businesses — plumbing, HVAC, electrical, boiler servicing, pest control — are operationally intensive but structurally understaffed on the customer-facing side. The typical outfit employs a handful of office staff who answer phones, book jobs, confirm appointments, chase unpaid invoices, and handle inbound inquiries simultaneously. This creates a ceiling: every new contract, every new van on the road, means more customers calling, more scheduling complexity, and more administrative burden. Businesses cannot grow headcount proportionally to revenue because margins in trades are thin and qualified office staff are scarce.

The pain is structural, not just operational. Missed calls during out-of-hours periods mean lost jobs — a customer whose boiler breaks on a Friday evening will call the first business that answers. No-access rates (engineers arriving at a property where nobody is home) cost UK trades businesses thousands per week in wasted labour. Appointment reminders, job confirmations, and post-service follow-ups require repetitive human effort that adds no skill value.

---

## 2. Why This Problem Deserves a Company Now

Three enabling conditions have converged. First, large language model capability has crossed a threshold where phone calls can be handled autonomously. Second, field service management platforms (ServiceTitan, Simpro, JobLogic) have matured and proliferated, providing APIs through which an AI layer can read and write job data in real time. Third, the trades sector is suffering an acute labour shortage, particularly in the UK, making the cost of hiring a receptionist substantially higher and the business case for automation more compelling.
The pitch is not replace humans but grow without proportional hiring — which is a much easier internal sell for an owner-operator who wants to scale from 10 to 30 vans without tripling their office team.

---

## 3. What Customers Did Before

Before Elyos, trades businesses had four options: (1) hire more office staff and live with the cost and management overhead; (2) use a human answering service or call centre, which costs 300-600 GBP/month and produces scripted, low-quality interactions with no integration into the job booking system; (3) miss calls and lose jobs — the default for most small operators; or (4) use basic chatbot tools that require manual responses and have no voice capability. None of these solutions closed the loop: a call centre operator could take a message but could not book a job directly into Simpro or ServiceTitan. An engineer calling the office for scheduling help was still waiting for a human to check the calendar. The operational friction was real and chronic.

---

## 4. Product Mechanics

Elyos deploys a suite of six distinct AI agents, each designed for a specific operational workflow:

- **Out-of-hours AI Agent**: Handles inbound calls when the office is closed. Triages urgency, books emergency call-outs, and schedules routine jobs for the next available slot.
- **Daytime AI Agent**: A fully autonomous customer service representative handling inbound volume during business hours, freeing office staff for higher-complexity tasks.
- **AI Sales Executive**: Handles outbound sales conversations, qualifies leads, and converts enquiries into booked jobs.
- **Appointment Reminder AI Agent**: Proactively contacts customers ahead of scheduled visits to reduce no-access rates.
- **Scheduling AI Assistant**: Optimises job assignments and scheduling decisions by reading live calendar and job data from the FSM platform.
- **Field Engineer AI Assistant**: Handles communications between office and field engineers, reducing administrative back-and-forth.

The critical technical capability is real-time integration with FSM platforms. Elyos connects to Simpro, ServiceTitan, and JobLogic — the dominant platforms in the UK and US trades markets. This means an AI agent can check engineer availability, create a job record, and confirm a booking without human intervention. Without this integration, the agents would be glorified answering machines. With it, they close the operational loop.

---

## 5. Key Wedge and Differentiation

The wedge is vertical specificity. Most voice AI platforms (Bland AI, Synthflow, Retell AI) are horizontal — they provide infrastructure for building voice agents but require the customer to configure domain logic themselves. Elyos ships with trades-specific ontology baked in: it understands what a gas safety check is, why a combi boiler repair has different urgency than a leaking tap, how to read a ServiceTitan calendar, and how to phrase conversations that field service customers expect.

The second differentiator is the agent suite model. Rather than selling a single AI receptionist, Elyos sells a coordinated workforce — six agents that collectively cover the full customer journey from inbound call through booking, reminder, field execution, and follow-up. This creates stickiness because replacing one agent means replacing the whole system.

The third differentiator is founder quality. Adrian Johnston previously built Una Brands to $70M ARR and raised $100M — he understands scaling, unit economics, and capital allocation. Philippa Brown ran operations at OVO Energy (2B GBP revenue) and brings operational credibility when pitching to trades business owners. Panos Stravopodis led a 150-person engineering team at Bulb/Zoa. This is an unusually experienced team for a trades-vertical AI startup.
---

## 6. Customer Profile

Primary customer: UK or US trades or field service businesses with 5-50 engineers on the road, typically owner-operated or regional chains. Specific verticals include HVAC, plumbing, electrical, boiler servicing, pest control, and facilities management. These businesses are characterised by high inbound call volume, significant out-of-hours demand, recurring scheduling complexity, and thin office teams.

The reference customer in public materials describes running all six agents simultaneously and growing faster than ever — suggesting early adopters are seeing measurable commercial impact. Secondary customer profile may include larger commercial FM operators with hundreds of engineers, where the ROI case is even larger.

---

## 7. Business Model and Pricing

Elyos almost certainly operates on a SaaS subscription model, likely priced per agent module deployed or per seat/van. The $1.3M raise at 20 employees suggests modest but growing revenue. Field service software market benchmarks suggest $500-$2,000/month per location is plausible pricing, with per-call or per-booking usage fees possible on top.

The business has natural upsell mechanics: customers start with the out-of-hours agent (lowest friction, immediate ROI from captured missed calls), then add scheduling, reminders, and the sales executive as trust builds. This land-and-expand motion within a single customer can multiply ACV 3-5x over time.

---

## 8. Competitive Landscape

Direct competitors in trades-vertical voice AI include FieldPulse, Hatch (conversational AI for home services), and ServiceTitan native AI features (nascent and limited). Horizontal voice AI platforms like Bland AI, Synthflow, Retell AI, and Vapi compete at the infrastructure layer but require significant configuration to replicate Elyos out-of-box functionality. Podium and Broadly offer communication platforms for trades but are not genuinely autonomous.

The ServiceTitan threat deserves attention: as the dominant FSM platform, they could add AI communication features and disintermediate Elyos. However, ServiceTitan is notoriously slow to build genuine AI voice capability, and its core customer is the large enterprise fleet (100+ vans), while Elyos is focused on the mid-market.

The larger competitive moat is the integration network: deep, reliable Simpro/JobLogic integration is hard to build and represents switching costs for customers already live.

---

## 9. Expansion Path

The natural expansion sequence is: (1) saturate the UK trades market where the founding team has operational credibility and network; (2) expand into the US via ServiceTitan customer base (US market is 10x larger); (3) expand vertically into adjacent field service sectors — facilities management, pest control, commercial cleaning, landscaping; (4) potentially move into scheduling optimisation and route planning, extending beyond communication into the operational core of dispatch.

Longer term, Elyos could build the operating system for the trades business — the platform through which owners manage their AI workforce — which would be a far more defensible and valuable position than a communication layer.

---

## 10. What Is Missing from Public Data

- Actual ARR or revenue figures; the $1.3M raise at 20 employees suggests modest revenue, but metrics are not disclosed.
- Churn and net revenue retention data — critical for SaaS with SMB customers who have high failure rates.
- Exact pricing architecture and average contract value.
- Whether the business is primarily UK-focused or has meaningful US traction.
- Call resolution rates and customer satisfaction scores — the quality of AI conversations is the core product claim and needs quantification.
- Breakdown of value by agent type — which agents drive the most retention.
- Whether Simpro/ServiceTitan integrations are certified partnership-level or scrape-based.

---

## 11. Founder Interview Questions

1. What is your current ARR and how has it grown quarter-over-quarter since launch? What does net revenue retention look like given SMB churn risk?
2. Which of the six AI agents is driving the most bookings and retention — is there a clear hero product, and what does the expansion motion look like within a single account?
3. How do your AI agents handle edge cases in trades conversations — urgent emergency callouts, complex pricing negotiations, customer complaints — and what is the escalation path to a human?
4. What is the depth of your FSM integrations? Are Simpro and ServiceTitan certified partnerships, and do you write job records bidirectionally in real time?
5. ServiceTitan has 100,000+ customers and is expanding its product surface. How do you think about the risk of them building native AI communication features, and what is your defensibility plan?
6. Philippa Brown's background is operations at a large utility — how are you leveraging that credential to open enterprise FM accounts, and is there a meaningful opportunity above the SMB segment?
7. You raised what appears to be a small Series A. What is the funding plan from here, and what milestones are you targeting before a larger round?
8. The UK trades market has a specific cultural dynamic — owner-operators are often sceptical of software. What is your sales motion and how long is a typical sales cycle?
9. What percentage of inbound calls are being fully resolved by the AI agents without human handoff, and how does that resolution rate compare to six months ago?
10. Are there regulatory or data protection considerations (GDPR, call recording consent) that create compliance friction in the UK market, and how are you handling them?