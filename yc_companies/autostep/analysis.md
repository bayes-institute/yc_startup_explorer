# Autostep — VC Analyst Investment Memo

**YC Batch:** P26 (Spring 2026) | **Location:** San Francisco, CA | **Category:** AI / Enterprise Productivity
**Team:** 1 founder (Aidan Pratt) | **Founded:** 2025 | **Website:** https://autostep.ai/
**Data Confidence:** Medium — YC profile is substantive and website confirms core claims, but no external funding data, revenue metrics, or customer case studies are publicly available. Solo-founder structure is a notable variable.

---

## Industry Reality and Underlying Pain

Knowledge work is expensive and opaque. A mid-sized company of 200 people burning $15M in annual payroll has almost no systematic view into which workflows are consuming the most labor, which are redundant, and which are genuinely automatable. Operations leaders have intuitions about where time goes, but those intuitions are formed from anecdote and reporting bias — the loudest departments surface problems, not the highest-cost ones. The canonical response has been to hire consultants for periodic process reviews or to rely on employees to self-identify inefficiencies, both of which are episodic, expensive, and politically fraught.

The automation wave introduced by LLMs in 2023-2025 made this opacity more consequential. AI tools proliferated but companies lacked a framework for prioritizing where to deploy them. The result is a familiar pattern: sophisticated AI tools applied to well-understood but low-value tasks, while the highest-cost repetitive workflows continue unchanged because nobody did the forensic work to identify them. Autostep positions itself as the P&L for knowledge work — the diagnostic layer that tells companies which processes deserve agents and which deserve restructuring.

The market structure compounds the problem. Most productivity tooling is sold by workflow category — HR tools for HR workflows, CRM for sales — so each vendor optimizes its own slice without producing a cross-functional view of where labor is actually going. This siloing means the CFO has no consolidated instrument for knowledge-work efficiency, while each department head manages their own partial picture.

## Why This Problem Deserves a Company Now

The timing argument for Autostep is strong. Agent-building capability has crossed a threshold where fixing a repetitive workflow no longer requires months of engineering — it might require days or hours. This changes the ROI calculus: if automation is cheap and fast, the rate-limiting step becomes identification, not implementation. A company that generates a ranked map of automatable workflows with associated cost estimates becomes an essential front-end for any serious AI deployment program.

The second timing factor is executive accountability. Boards and CEOs are under pressure to demonstrate that AI investment produces measurable returns. Autostep notes that even the smallest team it has worked with uncovered $100K+ in operational waste among 10 people, giving executives a concrete artifact to act on and report to the board. The product functions as both a governance tool and a CFO-facing dashboard, matching where enterprise AI conversations have moved in 2025-2026: from "can we use AI?" to "can we prove the ROI?"

## What Customers Did Before

Prior to tools like Autostep, process visibility was achieved through management consulting engagements and ERP or BPM tooling. Consulting engagements produce detailed process maps but are expensive, infrequent, and snapshot-in-time. ERP and BPM systems such as SAP, Pega, and Appian focus almost exclusively on structured processes in manufacturing and finance rather than the unstructured knowledge work that dominates white-collar organizations.

The practical workaround for most companies has been informal: ops teams create spreadsheets of time studies, managers run retrospectives asking employees to self-report time allocation, or finance teams extract data from tools like Harvest or Toggl. All of these approaches are either too manual to scale, too dependent on employee recall, or too coarse-grained to reveal specific repetitive tasks that are strong automation candidates. The cost of these workarounds is both the direct labor and the missed automation value during the period of analysis.

## Product Mechanics

Autostep maps how work actually happens across a company by observing activity rather than relying on self-reporting. The product connects to existing tools including productivity suites, communication platforms, and project management systems, using those data streams to identify task patterns, frequency, and time cost. This creates a living process map rather than a static one, capturing process drift and seasonal variation that point-in-time analyses miss.

From this map, the platform applies a ranking function that combines estimated time cost with automation readiness — a prioritization queue of workflows ordered by expected return on automation. The company describes the output as repetitive tasks and bottlenecks ranked by cost and impact, suggesting the algorithm incorporates both frequency and unit-time cost to yield an expected dollar value per improvement opportunity.

The execution layer involves three pathways: building AI agents inside existing tools, changing the process, or finding the right third-party software. This is notable because it avoids the trap of assuming every problem requires an agent. Some high-cost repetitive workflows are better solved by eliminating a process step entirely. The inclusion of all three pathways signals that the founders value diagnostic insight over any particular implementation approach.

## Key Wedge and Differentiation

The wedge is the diagnostic layer that other automation platforms skip entirely. Most agent platforms such as n8n, Make, and Zapier presuppose that you already know what to automate. Most process intelligence products such as Celonis and Signavio serve large enterprises with ERP log data at price points above $250K per year that exclude the mid-market. Autostep occupies the gap: lightweight enough to deploy quickly, but substantive enough to produce genuine prioritization rather than anecdote.

The durable moat, if Autostep executes, will be data and network effects from cross-company process benchmarks. A platform that has mapped processes across hundreds of similar companies will develop pattern libraries that make its prioritization significantly more accurate than a point solution. That knowledge compounds over time (inference). No public evidence confirms this benchmark capability today, but the architecture clearly points toward it.

## Customer Profile

The buyer is likely a COO, VP of Operations, or CTO at a growth-stage company of 50 to 500 employees that has started deploying AI tools but lacks a systematic prioritization framework. The economic buyer is whoever owns the operational P&L or the AI and automation budget. The evaluator will likely request a process audit on a specific department and assess whether the ranked output surfaces something genuinely surprising and cost-significant. When Autostep identifies a six-figure waste item that management did not know about, the sale closes fast.

## Business Model and Pricing

Autostep does not disclose pricing publicly. The most plausible model (inference) is a SaaS subscription priced by company size measured in employee count or by the number of tools connected. A secondary revenue stream could come from implementation or agent-building services for the fix-it pathway. Enterprise pricing at the higher end could include managed service or outcomes-based fee structures. The absence of pricing on the website is consistent with a high-touch enterprise motion where deals are customized per customer.

## Competitive Landscape

Process mining incumbents including Celonis, UiPath Process Mining, and IBM Process Mining address similar discovery needs but are built on SAP and ERP log data, target large enterprises, and carry implementation overhead measured in months. Lighter-weight analytics tools like ActivTrak or Teramind focus on productivity surveillance rather than workflow prioritization and carry cultural resistance within organizations. The most common actual alternative remains having a BizOps analyst manually audit workflows — the baseline Autostep must beat on speed, depth, and cost.

Emerging competitors include AI-native process tools like Skan.ai and newer workflow analytics startups, but none have established a consumer-grade, mid-market-friendly interface with the full diagnostic-plus-execution stack Autostep is building. Horizontal AI platforms such as Microsoft Copilot could add marginal process intelligence features, but purpose-built depth will be difficult to replicate quickly enough to preempt an established player in this niche.

## Expansion Path

The logical expansion path begins with diagnostic product penetration in the mid-market, then monetizes the execution layer more aggressively as implementation becomes productized. Once Autostep has mapped workflows across hundreds of companies in a vertical such as professional services or fintech, it can sell vertical-specific automation playbooks and agent templates as a higher-margin product. The ultimate evolution could be a marketplace where vetted automation partners connect with buyers surfaced by Autostep diagnostics, generating referral or success fees on each engagement.

## What Is Missing from Public Data

No customer names, revenue figures, or ARR data are publicly available. The mechanism by which Autostep observes workflows — what integrations exist, whether passive monitoring is involved, how employee consent and privacy are handled — is not described in public materials. No information about pricing, deal size, or sales cycle length is available. The team is currently one person and no information about hiring plans, co-founder search, or advisory structure is publicly available.

## Founder Interview Questions

1. Walk me through the exact data collection mechanism: what signals does Autostep ingest to map workflows, and what integrations are live today versus planned?
2. You describe three fix pathways. What percentage of customers today end up in each pathway, and which generates the most durable customer value?
3. What does the typical sales cycle look like: who initiates the conversation, what proof point closes the deal, and how long from first contact to signed contract?
4. Do you have paying customers today, and if so what are they paying and what outcome caused them to pay?
5. As a solo founder in a category that benefits from deep enterprise relationships, how are you thinking about the team you need to build over the next 12 months?
6. How do you handle the privacy and trust dimension when mapping employee workflows without their explicit knowledge or consent?
7. At what customer count does cross-company process benchmarking become a durable competitive advantage, and how do you get there first?
8. How do you distinguish between a workflow that is expensive because it is genuinely complex versus one that is expensive because it is poorly designed?
9. What is your distribution theory: direct to COOs, through AI implementation consultants, or embedded into existing tools?
10. Celonis failed to move down-market due to implementation complexity. What specifically about your architecture makes the mid-market motion sustainable at your price point?
