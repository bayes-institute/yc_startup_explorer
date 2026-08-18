# Investment Memo: Zaz OS

**Company:** Zaz OS
**Batch:** YC S21
**Location:** Sao Jose dos Campos, Brazil
**Team Size:** 9
**Website:** https://www.zazos.com/
**Tagline:** Lovable for internal products

---

## 1. Industry Reality and Underlying Pain

Brazilian mid-market companies managing 50 to 500 employees operate on fragmented stacks of point SaaS solutions. A typical operation pays separately for an ATS (Gupy or Abler), time-tracking (Pontomais or Tangerino), expense management (Vexpenses or Espresso), performance reviews (Qulture.Rocks or Feedz), an LMS (Twygo), and a helpdesk (Zendesk) — each with its own login, pricing, data silo, and migration cost. Zaz publishes a savings calculator showing a 100-person company paying roughly 5,860 BRL/month across seven disconnected systems versus 2,497 BRL/month on Zaz OS. The fragmentation forces HR and operations heads to reconcile data manually, prevents cross-functional automation, and accumulates technical debt as headcount grows. When standard modules do not fit a workflow, teams build shadow systems in spreadsheets or route approvals through email threads.

The pain is structural. The market has solved individual workflows dozens of times over, but no one has solved the integration layer for companies too large for spreadsheets and too small to justify Workday or SAP.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge: the Brazilian SaaS market is maturing rapidly with fast-growing mid-market companies that have outgrown spreadsheets but cannot afford enterprise complexity; the cost of generative AI has dropped far enough to make spec-driven app generation economically viable at SMB price points; and low-code tooling has matured to the point where a platform can offer genuine customization without requiring engineers on the customer side.

The positioning as a Lovable equivalent for internal tools is strategically precise. Lovable and Bolt proved that non-technical users will describe software in natural language and expect working output. Zaz transfers that expectation to the internal-tools context, where compliance requirements — permissioning, audit trails, approval chains — have historically made no-code approaches inadequate. AI-native development, spec-driven and with the platform owning maintenance, finally makes this promise credible at scale.

---

## 3. What Customers Did Before

Before Zaz OS, the primary alternatives were:

- **Point SaaS stacks**: Multiple vendors for each function (Gupy for ATS, Pontomais for time tracking, Feedz for performance, Vexpenses for expenses). Each requires a separate onboarding, contract, and integration effort.
- **Spreadsheets and email**: For processes not covered by SaaS tools, companies defaulted to Google Sheets for vacation tracking, commission calculations, and OKR management, and email threads for approvals.
- **Internal engineering investment**: Companies with engineering teams built custom internal tools for their most critical processes, but these became legacy maintenance burdens as the business evolved.
- **Enterprise HRIS platforms**: Totvs and similar legacy ERPs serve the larger end of the market but are expensive, rigid, and implementation-heavy, pricing out most companies under 500 employees.

---

## 4. Product Mechanics

Zaz OS is structured as an operating system metaphor with three layers:

**App Store (Ready-to-Use):** 24 pre-built modules across HR (admission, ATS, time tracking, benefits, separations, absence management), performance (evaluations, OKRs, PDIs, feedback, checkpoints, goals), finance (expenses, PJ payments, variable compensation), culture (praise, surveys, ombudsman, rewards, fitness challenges), and operations (helpdesk, equipment inventory). Each app ships with permissioning, approval workflows, and audit history built in.

**Studio (Extend and Build):** An AI-powered builder where users describe what they need in Portuguese and the platform generates a complete app — screens, business rules, approval flows, and permissions — within the OS environment. Zaz owns ongoing maintenance. Extensions can be built on top of existing apps without forking or replacing them.

**Agents and AI Layer:** Users can query data in natural language via an OS-embedded chat or through external AI tools (Claude, ChatGPT) via MCP integration. AI agents can execute actions — approvals, scheduling, data entry — within the permissioning constraints already defined in the OS.

**Infrastructure:** Single-tenant, dedicated infrastructure per customer with preview and production environments. Flat monthly pricing by headcount tier, not per active user.

---

## 5. Key Wedge and Differentiation

The core wedge is the combination of pre-built completeness and AI-driven extensibility under a single data model. Each pre-built app exposes the same data layer that AI-generated extensions consume, making integrations seamless rather than bolted-on. This differs architecturally from tools like Notion or Monday.com (flexible but requiring customers to build structure from scratch) and from legacy HRIS products (complete but inflexible).

The maintenance-as-a-service model is the deepest differentiation: when a customer generates a custom app with Zaz Studio, Zaz owns keeping it running as the underlying platform evolves. This inverts the typical tradeoff between customization and long-term supportability.

The Brazilian market positioning provides a geographic moat: apps are described and operated in Portuguese, pricing is in BRL, and the app catalog reflects Brazilian labor law specifics (CLT contracts, PJ payments, mandatory ferias calculations).

---

## 6. Customer Profile

Primary buyer: Head of HR or COO at a Brazilian company between 50 and 500 employees, typically in tech, professional services, or fast-growing consumer companies — organizations that have grown beyond spreadsheets but lack the engineering resources to build and maintain custom internal tools. Secondary buyer: the engineering leader who currently absorbs the maintenance burden of people-related tooling and wants to offload it.

Geographic focus is Brazil (marketing and product in Portuguese), with potential for LATAM expansion given similar market dynamics in Mexico, Colombia, and Argentina.

---

## 7. Business Model and Pricing

Flat monthly subscription by headcount tier with no per-user pricing:

- **Starter**: Up to 50 people, 3 active apps, 100 AI credits/month
- **Core**: Up to 120 people, 7 active apps, 5 builders, 400 AI credits/month — the most popular tier
- **Pro**: Up to 250 people, 15 apps, 10 builders, 1,200 AI credits/month, MCP access, full integration catalog
- **Max**: Up to 500 people, unlimited apps, 20 builders, 3,600 AI credits/month, custom domain and compute, advanced support

Exact pricing requires a demo or WhatsApp contact, but the savings calculator positions Zaz OS materially below the cost of equivalent point solutions. The AI credit model creates an expansion revenue lever as generative AI usage grows within the platform.

---

## 8. Competitive Landscape

**Direct competitors in Brazil:**
- **Factorial HR / Gupy HR**: HR-focused platforms covering similar workflows but with less AI-native extensibility and without the OS integration layer
- **Convenia**: Brazilian HR SaaS with CLT compliance focus, more rigid module structure
- **Solides / Totvs RH**: Legacy enterprise players, implementation-heavy and priced above the SMB market

**Indirect competitors globally:**
- **Notion / Monday.com**: Flexible but require customers to build structure from scratch; no pre-built Brazilian compliance logic
- **Rippling**: The closest US analog — OS-style people, IT, and finance integration — but not in Brazil and priced for the US market
- **Lovable / Bolt**: AI app builders, but general purpose and lacking business-process-specific infrastructure such as approvals, permissions, and audit trails

The most credible competitive threat is a well-funded global entrant such as Rippling expanding to LATAM, or a Brazilian incumbent investing heavily in AI extensibility.

---

## 9. Expansion Path

The natural expansion path follows the OS metaphor: own more of a company operational surface area over time. Near-term extensions likely include payroll and banking integration, IT asset management, and customer-facing operations. The MCP integration signals an intent to become the system of record that other AI tools query rather than a closed platform.

Geographic expansion to Spanish-speaking LATAM (Mexico, Colombia, Argentina) is logical but requires localization of labor law compliance logic for each market. Brazil-first builds the playbook and case studies needed for regional rollout.

---

## 10. What Is Missing from Public Data

- Exact pricing per tier requires WhatsApp contact, suggesting a sales-assist model even at SMB price points
- No ARR, customer count, or growth rate data is available publicly
- The number of companies that have used Studio to generate custom apps versus relying solely on pre-built apps is unknown
- Employee count has been stable at 9 since S21 (2021), suggesting either capital-efficient growth or slower-than-expected traction
- No information on funding raised beyond the YC check
- Churn metrics and retention by tier are unknown
- Competitive positioning versus Brazilian-specific players (Solides, Convenia, Factorial Brazil) is not clear from public materials

---

## 11. Founder Interview Questions

1. The company has been at 9 employees since the S21 batch in 2021 — what has the revenue trajectory looked like over the past four years, and what inflection event prompted the current AI-native pivot in positioning?

2. Your background as Head of HR at Quero Education gives you deep domain credibility. How much of the initial product roadmap came directly from that experience, and where have you been most surprised by how real customers use Zaz OS differently than you expected?

3. The savings calculator shows clear ROI versus a 7-tool stack — how long does a typical sales cycle run from first contact to paid contract, and what is the primary objection that kills deals?

4. When a customer uses Zaz Studio to generate a custom app, what does that process look like end-to-end — how much of the spec-to-production workflow is genuinely autonomous today versus requiring human review or iteration?

5. Zaz owns maintenance of customer-generated apps as part of the value proposition — how does that scale operationally as the number of custom apps grows, and what percentage of total engineering time goes toward maintaining customer-generated apps today?

6. With 24 pre-built apps across HR, performance, finance, and culture, the platform scope is broad. Which three apps drive the most new customer acquisition, and which drive the highest retention?

7. The MCP integration allowing external AI tools to act within Zaz OS is technically interesting — do customers actually use this today, and what use cases are driving adoption of the agent layer?

8. Rippling has announced intentions to expand internationally — how do you think about that threat, and what would be your strategic response if a well-funded US OS-style platform enters Brazil?

9. The flat-fee headcount tier model differs from per-user SaaS pricing — what have you learned about how customers respond to this model when negotiating renewals and expansions, and have you found cases where it works against you?

10. Given that the go-to-market is focused on Brazil, what is the concrete plan and timeline for LATAM expansion, and which market would you target first?
