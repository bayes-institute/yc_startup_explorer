# Planbase - VC Investment Memo

**Batch:** S24 | **Stage:** Early | **Team Size:** 6 | **Location:** San Francisco, CA
**Tagline:** AI workforce management for healthcare

---

## 1. Industry Reality and Underlying Pain

Healthcare workforce management is one of the most operationally complex workforce challenges in any industry. Healthcare organizations -- particularly distributed care networks, telehealth platforms, behavioral health practices, and specialty care groups -- must simultaneously manage provider credentialing (which licenses are current, which certifications are expiring), shift scheduling across multiple specialties and sites, real-time callout coverage, payroll compliance with multiple state labor laws, and provider engagement to maintain an active, available workforce. Each of these domains is complex independently; managing them in an integrated way across a large distributed care team is operationally crushing.

The specific pain is acute for the segment of healthcare that has grown most rapidly since COVID: distributed and digital care platforms. Companies like OpenLoop, Thirty Madison, Hims, Ro, and hundreds of smaller telehealth and virtual specialty care groups have scaled provider networks rapidly across multiple states, creating workforce management complexity that their back-office infrastructure was not built to handle. A telehealth company with 200 licensed providers across 48 states, serving patients across 12 specialties, must track thousands of individual license expiration dates, manage shift scheduling with real-time callout handling, and ensure that the scheduling system never puts an unlicensed provider in front of a patient in any given state -- a compliance failure with potentially catastrophic legal and regulatory consequences.

The scheduler who manages this manually -- cross-referencing spreadsheets, chasing providers for updated credentials, manually filling callouts by phone or text, and reconciling time-and-attendance for payroll -- is burning 15+ hours per week on work that should be automated. In small and mid-size healthcare organizations, this is often a single person (or a small team) whose entire role is this operational overhead.

---

## 2. Why This Problem Deserves a Company Now

Three structural trends have converged to create this opportunity:

**The telehealth and distributed care explosion:** COVID permanently shifted a large percentage of healthcare delivery to digital and hybrid models. The number of multi-state, distributed care companies grew by an order of magnitude between 2019 and 2024. These companies were not built on legacy systems -- they are open to modern, API-first software solutions and are experiencing workforce management pain acutely for the first time.

**AI agent maturity for operational workflows:** The specific tasks involved in healthcare workforce management -- sending follow-up messages to providers for missing credentials, filling open shifts based on availability and preference data, handling callout coverage with real-time outreach -- are exactly the class of task that AI agents (built on LLMs with tool use and communication capabilities) can now handle with high reliability.

**Labor market pressure:** Healthcare faces a structural staffing shortage. Agencies fill gaps at premium cost (often 2-3x the fully-loaded cost of direct employment). Companies that can maintain high utilization of their existing provider bench have a material cost advantage over those relying on agency staffing.

Planbase is applying AI agents to a workflow that is manually intensive, error-prone, and consequential -- the trifecta that historically creates strong willingness to pay for automation.

---

## 3. What Customers Did Before

Healthcare administrators managing distributed care teams have historically used:

**Spreadsheets and email:** The baseline for most small and mid-size practices. Scheduling on shared Google Sheets, credential tracking in Excel, callout management by phone/text. Error-prone, time-intensive, and fragile as the team scales.

**Generic HR and scheduling tools:** Platforms like BambooHR, Rippling, Gusto, or generic scheduling tools like When I Work or Homebase were built for hourly workers in retail and hospitality, not licensed healthcare providers across multiple states. They lack credential tracking, multi-state compliance logic, and healthcare-specific scheduling rules.

**Healthcare-specific legacy systems:** Kronos (now UKG), Workday, and McKesson offer workforce management modules for large health systems. These are enterprise-grade solutions priced for 500+ provider organizations, requiring 6-18 month implementation cycles. Inaccessible to distributed care startups and small practices.

**Credentialing-specific tools (Medallion, Modio Health, VerityStream):** Point solutions for the credentialing workflow -- tracking license status, managing renewals -- but lacking integration with scheduling, payroll, and provider engagement.

**Staffing agencies:** For callout coverage and shift gaps, many organizations pay agency rates to fill holes, accepting the 2-3x cost premium as an operational cost of running a care team.

No single tool handles the end-to-end lifecycle -- from provider onboarding and credentialing through scheduling, real-time callout management, engagement, and payroll -- in a healthcare-native, AI-powered way.

---

## 4. Product Mechanics

Planbase delivers an integrated AI-powered operations platform across six functional areas:

**Plan:** Capacity planning that analyzes patient demand patterns by specialty, location, and time period to determine how many providers of each type are needed. Surfaces coverage gaps proactively before they become patient access problems.

**Schedule:** AI-driven shift scheduling that learns each provider availability preferences, historical pick-up patterns, and fills open shifts automatically when they appear. The scheduling AI optimizes for provider satisfaction (respecting preferences) and operational efficiency (utilization).

**Track:** Real-time attendance monitoring that detects missed clock-ins immediately and sends automated outreach to the provider to reconcile. Handles callout management -- when a provider calls out, the system automatically identifies coverage candidates and initiates contact.

**Onboard:** Automated provider onboarding that walks new providers through document collection, credential verification, and platform setup -- chasing missing paperwork automatically and reducing the time from "provider signed contract" to "provider seeing patients."

**Engage:** AI-powered provider engagement -- identifying disengaged providers who have reduced their shift pick-up rates and initiating outreach to surface relevant open shifts, offer bonuses, and re-engage the provider bench.

**Comply:** Continuous compliance monitoring -- auditing licenses, certifications, and scheduling rules against state-specific requirements. Flags approaching expirations and automatically requests updated documentation. This is the highest-stakes function: a compliance failure creates regulatory, liability, and reputational risk.

The "Speak to Our AI" CTA and 24/7 AI support positioning suggests a conversational AI layer that allows administrators to query the system in natural language rather than navigating complex UI workflows.

---

## 5. Key Wedge and Differentiation

Planbase differentiation is the combination of healthcare-native domain design and AI-agent automation of communication workflows:

**Healthcare-native compliance logic:** Multi-state license tracking, credentialing rules, and scheduling compliance require healthcare-specific data models and logic that generic scheduling tools do not have. Building this correctly is a significant moat against horizontal HR tools.

**End-to-end integration:** Connecting credentialing -> scheduling -> payroll -> engagement in one system eliminates the coordination overhead between point solutions. The reduction in inter-system errors and administrative handoffs is a genuine productivity multiplier.

**AI-agent-driven operations:** Rather than giving the scheduler better tools, Planbase AI agents do the work -- chasing missing documents, filling open shifts, handling callouts, re-engaging providers. This is a qualitatively different value proposition from "better scheduling software."

**Strong founder-market fit:** Jack Light (PhD Economics, UChicago) built AI forecasting and optimization for 100,000 hourly workers at Elando; Joe Shearman co-founded Elando, scaling scheduling automation to 1,000+ businesses including Domino and Popeyes. They have done this before in a different vertical. Applying their playbook to the higher-stakes, higher-willingness-to-pay healthcare market is a clear thesis.

**Reported metrics:** 15+ hours/week saved per scheduler, 80% fewer missed clock-ins and compliance gaps, under 5 minute average callout response time. These operational metrics speak directly to the pain points of the target buyer.

---

## 6. Customer Profile

**Primary segment:** Healthcare organizations with distributed, multi-provider care teams:
- Virtual specialty care companies (mental health, weight management, sexual health, women health, men health, dermatology, primary care) -- listed explicitly on the Planbase website
- Telehealth platforms with nationwide provider networks
- Multi-site specialty practices (behavioral health groups, urgent care chains)

**Company size:** The sweet spot is likely 20-200 providers across 2-10 states -- large enough to feel the workforce management pain acutely, small enough to not have an enterprise EHR/HRIS system already embedded.

**Buyer persona:** VP of Operations or Practice Manager -- the person who owns both the operational efficiency mandate and the compliance risk. The reference customers mentioned on the site (OpenLoop, Thirty Madison, Mediclic, Cove) validate the distributed digital health target segment.

**Key buying trigger:** A compliance near-miss (provider almost seeing patients with expired license), a callout crisis (unable to fill an urgent shift), or a rapid scaling event (hired 20 new providers and cannot onboard them efficiently).

---

## 7. Business Model and Pricing

Planbase business model is SaaS-based, likely structured as:

**Per-provider monthly fee:** The natural pricing unit for a workforce management platform is the number of providers managed. Healthcare SaaS comps (Medallion for credentialing at $35-$80/provider/month) suggest pricing in the $20-$60/provider/month range for a comprehensive platform.

**Module-based pricing:** Selling the full platform versus individual modules (scheduling only, credentialing only) allows land-and-expand -- start with the highest-pain module and expand across the platform.

**Payroll processing fees:** If Planbase handles payroll processing directly (versus just payroll data export), they can earn interchange-like economics on payroll transaction volume.

**Professional services:** Implementation and configuration for larger organizations -- especially compliance rule setup for multi-state operations.

The $2.1M seed raise (SiliconANGLE, November 2025) provides 12-18 months of runway at a 6-person team, suggesting the company is capital-efficient and focused on proving the core product before a Series A.

---

## 8. Competitive Landscape

The healthcare workforce management space has layers of competition:

**Medallion / Modio Health:** Focused on credentialing -- track licenses and automate renewals. Strong in the credentialing-only workflow. Do not integrate scheduling, payroll, or engagement.

**Rippling / Gusto / BambooHR:** General-purpose HR and payroll. Not healthcare-specific; lack credentialing, multi-state license tracking, and healthcare scheduling rules.

**When I Work / Homebase:** Hourly workforce scheduling tools built for retail/hospitality. Used by some healthcare orgs but lack clinical compliance features.

**UKG (Kronos) / Workday / Oracle HCM:** Enterprise-grade workforce management for large health systems. 12-18 month implementations, $100K+ deal sizes, wrong price point for distributed care startups.

**Symplr / TigerConnect:** Clinical communication and compliance tools for large health systems -- not designed for distributed care networks.

The competitive white space is the mid-market distributed care company -- too large for spreadsheets, too small or too new for enterprise implementations, and operating in a regulatory environment that generic tools do not support.

---

## 9. Expansion Path

**Near-term:** Penetrate the digital health and telehealth vertical deeply -- the founders demo customers (OpenLoop, Thirty Madison) validate this segment. Aim for 20-50 active customers with strong NPS before Series A.

**Medium-term:** Expand into adjacent healthcare workforce segments -- home health agencies, physical therapy groups, behavioral health group practices, and staffing agencies that manage per-diem clinical workers. Each of these segments has the same core pain (credentialing + scheduling + compliance) with slight variations in workflow.

**Long-term:** Build toward the staffing layer -- if Planbase owns the scheduling and provider relationship data for a network of care companies, they are positioned to become a marketplace for shifting providers between organizations or connecting care companies with per-diem providers.

**Data moat:** Aggregated scheduling patterns, provider availability data, and callout predictors across a large network of care organizations creates a dataset of workforce behavior that could power predictive staffing models unavailable to any single organization. This data asset becomes more defensible as the customer base grows.

---

## 10. What Is Missing from Public Data

- ARR and growth rate -- the company raised $2.1M as of November 2025; it is unclear what revenue they had at that point.
- Customer contract values -- understanding ACV and whether customers are on annual versus month-to-month contracts affects LTV and churn risk assessment.
- Payroll processing status -- does Planbase currently handle actual payroll disbursement, or does it export to ADP/Gusto/Rippling?
- Depth of AI agent capabilities -- is the "Speak to Our AI" function a conversational interface over a rules-based workflow system, or a genuine LLM-driven agent that can handle complex edge-case scenarios?
- Churn rate -- healthcare SaaS typically has sticky relationships once workflows are embedded; understanding early churn signals is important.
- State-specific compliance depth -- do they cover all 50 states for license tracking, and what is the accuracy rate on expiration alerts?
- Whether Elando (previous company) reached profitability or exited, and what the founders learned from that experience.

---

## 11. Founder Interview Questions

1. What is your current ARR, monthly growth rate, and gross margin -- and what is the ACV distribution among your customer base, including OpenLoop, Thirty Madison, Mediclic, and Cove?

2. You built Elando for 100,000 hourly workers in food service -- what are the most important ways that healthcare workforce management differs from what you built before, and where did your prior playbook fail to translate directly?

3. The compliance monitoring function (license expiration tracking, multi-state scheduling rules) is potentially the highest-value and highest-liability component of the platform -- what is your accuracy rate on compliance alerts, have you had any false negatives (missed expirations), and how are you thinking about liability if a compliance failure occurs on your watch?

4. Is your AI agent layer (the "Speak to Our AI" and 24/7 AI Support positioning) built on top of GPT-4/Claude API calls with tool use, or have you built more proprietary models? How confident are you in the agent ability to handle edge cases without human intervention?

5. Medallion and Modio Health have significant head starts in the credentialing workflow and established trust with large provider networks -- when you compete with them for credentialing-only deals, how do you win, and are those deals a stepping stone to the full platform or a separate motion?

6. Payroll is mentioned as a product -- are you actually processing payroll today (direct deposit, tax withholding, etc.), and if so, how are you managing the compliance overhead of being a payroll processor in multiple states?

7. Your provider engagement module (re-engaging disengaged providers) is a novel feature -- what does "engagement" look like in practice, what is your re-engagement conversion rate, and have customers been able to reduce their agency staffing spend as a result?

8. OpenLoop, Thirty Madison, Mediclic, and Cove are your marquee reference customers -- how did you win each of those accounts (inbound, outbound, YC network), and are they expanding (adding modules or additional provider seats) over time?

9. What does your expansion path into home health agencies or behavioral health groups look like, given that the credentialing and scheduling rules in those segments differ from the telehealth/virtual care companies you serve today?

10. If you had unlimited capital, what is the single hire or capability that would have the highest impact on growth over the next 12 months -- and what does that tell us about where the current bottleneck is in the business?