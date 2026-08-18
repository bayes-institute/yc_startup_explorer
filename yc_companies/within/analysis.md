# Within (formerly Klarity) — VC Investment Memo

**Batch:** S18 | **Status:** Active | **Team:** 128 | **Founded:** 2017 | **Location:** San Francisco, CA
**Website:** within.ai | **Founders:** Andrew Antos (CEO), Nischal Nadhamuni (CTO)
**Funding:** $18M raised (as Klarity, Jan 2022) | **Customers:** OpenAI, DoorDash, ServiceNow, Salesforce, JLL, McKesson

---

## 1. Industry Reality and Underlying Pain

Every large enterprise embarking on an AI transformation program faces the same fundamental obstacle: no one actually knows how work gets done. Org charts and documented processes describe how work is supposed to happen. The reality — the workarounds, exceptions, informal approval chains, and judgment calls that senior employees make by instinct — lives nowhere but in people's heads. When a company tries to deploy AI agents, they are building on a foundation of fiction.

This is not a minor inconvenience. Consulting engagements fail or drastically underperform because the baseline process map is wrong. RPA deployments break immediately when they hit exceptions nobody documented. AI copilot rollouts produce tools that nobody trusts because the AI has no context for how decisions are actually made. McKinsey and Accenture can charge $10–50M to attempt a process discovery engagement and still produce a static deliverable that is out of date the moment it is printed.

The underlying pain is structural: the data layer for AI transformation does not exist at most enterprises. Companies have application data (ERP, CRM, ticketing) but this captures what happened, not how it happened. The judgment, context, and process knowledge — the actual substrate for deploying agents — is unstructured, undocumented, and rapidly depreciating as workforce turnover accelerates.

---

## 2. Why This Problem Deserves a Company Now

Three forces converged simultaneously to make this the right moment for Within's wedge.

First, the enterprise AI deployment wave is real and urgent. CEOs are being asked by boards to show AI ROI in 12–18 month windows. The bottleneck is not model capability — it is context. Enterprises are desperate for anything that accelerates the path from "we have AI" to "AI is actually doing work." Within provides the missing data layer.

Second, process mining incumbents (Celonis, UiPath Process Mining) operate on application event logs and produce backward-looking process maps. They show what the system recorded. They cannot capture the decisions a human made that the system never logged. As agents need to emulate human judgment rather than just replicate recorded sequences, application-log-based process mining becomes insufficient. Within's screen-observation approach captures the actual work including the undocumented parts.

Third, the era of passive observation at enterprise scale is now technically feasible. Modern browser environments, lightweight desktop agents, and LLM-powered structuring mean that continuous, real-time work mapping done in a privacy-preserving way is no longer aspirational.

---

## 3. What Customers Did Before

Before Within, enterprises relied on several inadequate substitutes:

- **Management consulting process workshops:** Structured interviews and workshops producing PowerPoint process maps. Expensive ($5–20M+ engagements), slow (6–18 months), immediately stale, and heavily biased toward how employees say they work rather than how they actually work.
- **Application event log mining (Celonis, UiPath):** Captures only system-recorded events, missing the human decision layer entirely. Works well for structured transactional processes; fails for knowledge work.
- **RPA vendor process discovery:** Task mining tools observe worker screens but are narrowly focused on automating the specific sequence observed, not on building an enterprise-wide context graph or informing agent design.
- **Internal process documentation:** SOPs, runbooks, and wikis maintained by operations teams. Perpetually out of date, incomplete, and rarely consulted. Represent aspirational process, not operational reality.

None of these options produce a living, enterprise-wide understanding of how work actually happens that can serve as the foundation for AI agent deployment.

---

## 4. Product Mechanics

Within operates on a three-phase model:

**Discover:** Employees access a web application — no installation required — share their screen, and continue working normally. Within captures and anonymizes every task, work pattern, decision point, and handoff. The system observes the worker's actual behavior, not system logs. This allows capture of informal communications, workarounds, and the exact sequencing of human judgment. "Signals" are returned to employees to show them what Within has learned about their strengths.

**Structure:** A proprietary AI processing layer — the "Company Brain" — consolidates observations across all employees and functions into a structured Context Graph. This graph represents how decisions are made, how approvals flow, how controls are enforced, and when certain types of work actually occur. The DoorDash case study (3,800+ processes mapped in 14 weeks) and ServiceNow case study (4,000+ process variants in 9 days) provide concrete proof points of the scale this engine operates at.

**Improve:** Against stated business objectives, Within identifies which processes are best candidates for agent automation, builds those agents, and redesigns the surrounding roles, processes, and rituals. The system covers Finance (close, O2C, AP, approvals), IT, GTM, HR, Operations, and PE portfolio company operating partner use cases.

The privacy architecture is central to adoption: employee consent, anonymization, and worker-controlled data are explicit product commitments, differentiating Within from surveillance tools and earning trust across the stakeholder set — employees, legal, HR, and procurement.

---

## 5. Key Wedge and Differentiation

Within's sharpest wedge is the combination of real-world work observation (not log-based) with an enterprise-wide context graph purpose-built for AI agent deployment:

- **No integration requirement:** Observing screen activity means Within does not need API access to every enterprise application. This removes a major procurement obstacle and dramatically shortens deployment timelines.
- **Employee trust architecture:** The explicit consent model, "Signals" feedback to employees, and anonymization by design positions Within as worker-friendly rather than surveillance-based. Any competitor that feels like employee monitoring will face union and regulatory resistance.
- **Living context:** Unlike a consulting deliverable, the Context Graph updates continuously as employees work. Agents built on Within's output do not become obsolete as the organization evolves.
- **Customer list as credibility moat:** Being deployed at OpenAI, DoorDash, and ServiceNow simultaneously performs a powerful market signaling function. These are companies that other enterprises treat as benchmarks for how to do AI right.

The S18 vintage is notable — the founders have been working this problem since 2017, went through a pivot from contract AI reading (as Klarity) to the broader Company Brain concept, and have reached 128 employees. The institutional knowledge accumulated over nearly a decade of enterprise AI sales cycles is itself a significant competitive asset.

---

## 6. Customer Profile

Within targets large enterprises undergoing AI transformation programs:

**Primary buyers:** Chief AI Officers, Chief Transformation Officers, and CIOs at F500 companies managing multi-year digital transformation or AI deployment programs. Secondary buyers include PE operating partners managing transformation across portfolio companies.

**Function-specific buyers:** CFOs/VP Finance for Finance deployments (close, O2C, AP); CIOs for IT process automation; VP Operations.

**Firmographics:** Minimum relevant scale is likely 500+ employees in a specific function. The DoorDash and ServiceNow use cases suggest a sweet spot of 1,000–100,000 employees. Industry focus appears horizontal across financial services, tech, logistics, and healthcare.

**Organizational motivation:** Companies that have already committed to AI transformation but are struggling to identify where to deploy agents and how to ensure they work correctly. The "300 transformation requests, I can now prove which ones deliver the most value" quote from a customer captures the buyer psychology precisely.

---

## 7. Business Model and Pricing

Within does not publish pricing, consistent with an enterprise software model requiring direct sales. Based on team size (128) and customer base, several inferences are reasonable:

- **Deal structure:** Likely annual SaaS contracts with per-seat or per-function pricing. Enterprise process mining competitors like Celonis price at $250K–$2M+ per year for large deployments.
- **Land and expand:** Within serves Finance, IT, GTM, HR, and Operations as distinct modules — a natural expansion path within a single customer once trust is established.
- **Services attach:** The "Improve" phase (building agents, redesigning processes) likely carries a professional services or success fee component, similar to how RPA vendors price implementation.
- **PE operating partner channel:** Licensing to PE firms for use across portfolio companies could produce concentrated, high-ACV relationships.

The $18M raised in 2022 (as Klarity) has presumably been supplemented by revenue growth given the team now stands at 128. The absence of a more recent fundraising announcement could indicate strong revenue self-sufficiency or a private strategic round.

---

## 8. Competitive Landscape

**Process Mining (application log-based):**
- Celonis: Market leader, approximately $1B ARR, strong in ERP-heavy manufacturing and finance. Does not capture the human decision layer.
- UiPath Process Mining/Task Mining: Focused on RPA automation, not AI agent context.
- SAP Signavio, IBM Process Mining: Similar log-based limitations.

**Consulting-based process discovery:**
- McKinsey, Accenture, Deloitte: Still the default for large enterprises. Extremely expensive and slow. Within positions against them explicitly.

**AI transformation platforms:**
- ServiceNow (itself a Within customer), Salesforce, Workday: Application-layer automation, not work observation.

**Emerging competitors:**
- Microsoft Viva Insights: Observes productivity signals at aggregate level; does not produce a process graph.
- Sana AI, Moveworks (acquired by ServiceNow): Focus on knowledge retrieval, not process observation.

Within's defensible position: no other company appears to combine (a) real-time screen observation, (b) enterprise-scale anonymization and consent architecture, (c) a purpose-built Context Graph for AI agent deployment, and (d) the actual building and deployment of agents on top of the discovered context.

---

## 9. Expansion Path

**Horizontal function expansion:** Each new function (Finance to IT to GTM to HR to Operations) within an existing customer is an expansion sale. A $500K Finance deployment can grow to $3–5M when expanded across functions.

**Geographic expansion:** European GDPR compliance requirements could be a differentiator for Within's consent-first architecture. APAC and European enterprise expansion are natural next moves.

**Agent marketplace:** As Within builds agents for customers, it accumulates a library of validated, enterprise-tested agent designs. A marketplace or licensed agent catalog would create a new revenue stream and reduce deployment cost.

**Data network effects:** The aggregate, anonymized process intelligence accumulated across all Within customers could become a proprietary benchmark — "Your AP process has X exceptions per 1,000 invoices compared to the Within benchmark of Y" is a compelling product surface that compounds in value as the network grows.

**M&A target:** Within's combination of enterprise relationships, process intelligence data, and agent deployment capabilities makes it a natural acquisition target for ServiceNow, SAP, or Oracle competing for the AI transformation layer. The current customer overlap (ServiceNow is both a customer and a potential acquirer) creates interesting strategic dynamics.

---

## 10. What Is Missing from Public Data

- **Revenue and growth rate:** No public ARR figure. With 128 employees and named F500 customers, revenue is likely in the $10–50M ARR range, but this is a rough estimate.
- **Churn and expansion data:** Customer retention and expansion metrics are critical given the high implementation cost. One churned F500 customer is a significant signal.
- **Agent deployment outcomes:** The "Improve" phase is the highest-value part of the narrative. Are customers actually deploying agents based on Within's output, and what is the ROI?
- **Competition from incumbents:** How aggressively is Celonis investing in human-decision-layer capture?
- **Employee reaction:** Has Within encountered meaningful employee or union resistance to the screen-observation model?
- **Post-pivot unit economics:** The cost of the processing pipeline required to convert raw screen observations into a structured Context Graph is not visible from public data.

---

## 11. Founder Interview Questions

1. Within maps 3,800+ processes for DoorDash in 14 weeks and 4,000+ variants for ServiceNow in 9 days — what does the actual pipeline look like that converts raw screen observations into a structured, actionable Context Graph, and what is the cost per process mapped?

2. The "Improve" phase is the most differentiated part of the thesis — how many agents has Within actually deployed into production at customer sites, and what measurable business outcomes have those agents produced?

3. Screen observation is inherently sensitive from an employee and legal standpoint — walk me through the toughest procurement or legal challenge you have faced and how you resolved it without compromising the core data model.

4. You have been working this problem since 2017 and pivoted from contract AI reading (Klarity) to Company Brain — what specifically did you learn from the Klarity product that convinced you the observation layer was the right foundation rather than document processing?

5. With 128 employees, what does revenue per employee look like, and what is the rough breakdown between revenue-generating headcount versus the processing infrastructure required to run the Context Graph at enterprise scale?

6. Celonis has been investing heavily in human-decision capture and task mining — how do you think about the risk that a well-resourced incumbent decides to directly compete with your observation model?

7. The PE operating partner use case is listed as a distinct vertical — how large is that motion today in terms of revenue, and does a PE firm that licenses Within create a structural expansion advantage across their portfolio companies?

8. When an enterprise customer completes the "Discover" and "Structure" phases and decides not to proceed to "Improve" — using Within as a process intelligence tool but hiring their own agent team — what happens to the relationship, and how do you prevent that cannibalization?

9. The named customer list includes OpenAI itself — is OpenAI a customer using Within for their own operational transformation, and what signal does that relationship give you about competitive or partnership dynamics with frontier model providers?

10. Given that the Context Graph is the core proprietary asset — what prevents a large enterprise customer from walking away after 18 months with a fully built-out internal map and replicating the ongoing maintenance themselves?
