# Investment Memo: Nexus (YC slug: gpt)
**YC Batch:** F25 | **Stage:** Seed | **Location:** Brussels, Belgium | **Team:** 2
**Funding:** $4.3M Seed led by General Catalyst (May 2026)

---

## 1. Industry Reality and Underlying Pain

Enterprise AI adoption has a well-documented implementation gap. Gartner, Forrester, and MIT research converge on the same finding: 70-80% of enterprise AI initiatives fail to move from pilot to production. The failure is not a model quality problem - LLMs have improved dramatically. The failure is an implementation problem. Deploying a production-ready AI agent inside a regulated enterprise requires: custom integrations to internal systems (SAP, Salesforce, ServiceNow); role-based access controls that satisfy IT security review; audit trails for compliance officers; data-residency configurations for legal; and change management to drive actual adoption. No business team can build this without senior engineers - who are expensive, fully allocated, and unwilling to build one custom agent per use case.

The industry's default answer has been the Forward Deployed Engineer model: consultants who write custom integration code on customer premises. Engagements ran 12 weeks per agent. Failure rates remained high. Most pilots never compounded into an operating system of agents.

---

## 2. Why This Problem Deserves a Company Now

The agentic AI wave is real but deployment-bottlenecked. Every large enterprise has a board mandate to ship AI initiatives, a CIO who needs to show results, and a business team that has identified workflows worth automating. The bottleneck is not ambition or budget - it is the engineering implementation layer between a use-case idea and a production agent.

Three forces create the timing: (1) LLM orchestration frameworks and agent infrastructure have matured to where a platform can absorb the engineering complexity; (2) enterprise security requirements (SOC 2, ISO 27001, ISO 42001, GDPR data residency) are now standardizable rather than bespoke; (3) the Forward Deployed Engineer model is visibly failing at scale, and large enterprises are actively looking for product-led alternatives.

---

## 3. What Customers Did Before

Pre-Nexus, enterprise teams had three paths: (a) build agents in-house - requires senior ML engineers, 12+ weeks of custom work per agent; (b) buy point solutions (Copilot, Dust, Workato, 11x) - narrow functionality without a unifying infrastructure layer, creating a patchwork of tools; or (c) hire AI consulting firms - high cost, slow delivery, high failure rate, resulting agents not maintainable without ongoing engagement.

As co-founder Assem Chammah described from his McKinsey experience: Forward Deployed Engineers writing custom integration code on a customer's laptop. PRD ping-pong between business and IT. 12 weeks of bespoke implementation per agent, then another 12 for the next one.

---

## 4. Product Mechanics

Nexus is described as a three-layer architecture:

**L1 - Your Stack:** Every AI model and every business system the customer already runs. Nothing to migrate or replace. Nexus connects to 4,000+ integrations today.

**L2 - Nexus (IT-configured infrastructure layer):** IT configures systems, models, and permissions once, turning them into reusable building blocks that business teams can assemble into agents without re-approval loops.

**L3 - Agents (business-owned):** Every agent is built, deployed, and governed by the team that uses it, on top of infrastructure IT controls. Nothing centralized, nothing bottlenecked.

**Cue (shipped May 2026):** The autonomous build loop. Cue scopes the use case with the user, asks clarifying questions, connects to internal data with appropriate permissions, builds the automation, tests it against realistic scenarios, and publishes it - all in one to two hours, end to end, autonomously. This replaces Forward Deployed Engineers with Forward Deployed Consultants who handle change management rather than implementation code.

Key metrics from the funding announcement: 174 agents shipped into production across 12 enterprise customers; $13M in verified customer revenue and cost savings; 0% churn; 100% success rate against scoped KPIs. Orange Group deployed an autonomous customer onboarding agent in four weeks: 50% conversion lift, $6M+ annual LTV from a single agent.

---

## 5. Key Wedge and Differentiation

The positioning is deliberately anti-point-solution: not another AI tool, but the layer above them all. The wedge is infrastructure, not application. By becoming the unified connectivity and governance layer between IT systems and business-built agents, Nexus aims to be the platform through which all enterprise AI gets deployed.

The competitive differentiation from adjacent platforms (Dust, Workato, 11x) is threefold: (1) the L2 infrastructure layer that IT configures once and business reuses repeatedly; (2) Cue's autonomous deployment capability, which eliminates the engineering bottleneck; (3) governance-first architecture (audit trails, RBAC, data residency) treated as foundation rather than afterthought.

---

## 6. Customer Profile

Current customer base: large enterprises including Orange Group (287M subscribers), Lambda.ai, Proximus Global, Waterland Private Equity, Telesign - $70B+ in combined market cap across 12 customers. The founder's McKinsey background and European base explain early traction in large European corporates.

The ideal buyer is a CIO or Head of Digital Transformation at a 1,000+ person regulated enterprise who has run AI pilots that stalled, has board-level pressure to show production AI outcomes, and is frustrated with the consulting-led implementation model.

---

## 7. Business Model and Pricing

Public pricing is not disclosed. Based on the customer profile (large enterprises, 12-week scoping engagements, Forward Deployed Consultants), the likely model is an annual enterprise contract combining a platform fee (infrastructure access, integrations, governance) with a variable component tied to agent count, API consumption, or seats.

The restructuring from Forward Deployed Engineers to Forward Deployed Consultants is a significant unit economics bet: if Cue can autonomously deploy agents, implementation cost drops from weeks of engineer time to hours of consultant time, dramatically improving gross margin on each deployment.

The $4.3M seed (General Catalyst-led) suggests pre-revenue or very early revenue. The 12 enterprise customers likely represent pilot or early commercial contracts.

---

## 8. Competitive Landscape

- **Dust.tt:** Agent deployment for enterprises, strong in European market; lacks the autonomous build loop and depth of enterprise governance
- **Workato:** Enterprise automation with AI features; deep integrations but workflow-automation DNA rather than agent-native architecture
- **11x:** AI workers for sales workflows; narrow vertical vs. Nexus's horizontal infrastructure
- **Microsoft Copilot Studio:** Deep Microsoft ecosystem integration; limited to Microsoft stack
- **ServiceNow AI Agents:** Strong for IT workflows; vertical depth vs. horizontal breadth
- **Consulting-led deployments** (Accenture, Deloitte AI practices): High cost, high failure rate; the incumbent Nexus is displacing

The most credible competitive threat is Microsoft. If Copilot Studio expands its integration depth and business-user agent-building capabilities, it competes directly. However, Microsoft's model requires Microsoft stack adoption, and many enterprises run heterogeneous environments where a neutral infrastructure layer is more attractive.

---

## 9. Expansion Path

**Near-term:** Deepen integrations with enterprise systems of record (SAP, Salesforce, ServiceNow, Microsoft Dynamics) to move from connecting around to acting within core business systems.

**Medium-term:** Multi-agent orchestration - a single user request spawning a coordinated team of agents - is the next platform capability. If delivered, this moves Nexus from agent builder to agent orchestrator.

**Long-term:** The proprietary asset is the knowledge accumulated across deployed agents - what workflows were automated, which integrations were used, which agent architectures succeeded. This knowledge layer could become a pre-trained agent library that accelerates deployment for new customers.

Geographic expansion from Europe (Brussels base, Orange/Proximus customer) to US enterprise is the critical next go-to-market move.

---

## 10. What Is Missing from Public Data

- No ARR or revenue figures are public; 12 enterprise customers is a very small base for the $4.3M raise
- The 100% success rate and 0% churn claims are striking - at 12 customers, these are encouraging but not statistically robust; understanding what success is measured against matters enormously
- Cue was announced in May 2026 - no field data on how it performs at scale outside the initial demonstration environment
- The forward deployed consultant model is a significant operational bet - unclear what margins look like and whether Cue can actually absorb the implementation labor cost as claimed
- A 2-person founding team supporting 12 enterprise customers raises capacity questions - how does the team support 4,000 integrations and enterprise security requirements?
- No disclosed pricing benchmarks, deal sizes, or sales cycle lengths

---

## 11. Founder Interview Questions

1. You have 12 enterprise customers and $13M in documented customer impact - what does ARR look like, and what is the average contract value? Are these pilot contracts or multi-year commitments?

2. Cue is the central bet of the $4.3M raise - can you walk through a Cue deployment end to end? How does the autonomous scoping and build work in practice, and what does human oversight look like?

3. You replaced Forward Deployed Engineers with Forward Deployed Consultants - what does the actual labor cost look like per agent deployment now versus before Cue? What is your gross margin target?

4. You are a 2-person founding team supporting enterprise customers including Orange Group - what does the operational model actually look like? What is your hiring plan with the $4.3M?

5. The 0% churn and 100% success rate are impressive claims at 12 customers - how are you defining success and churn, and what does expansion revenue look like within existing accounts?

6. Microsoft Copilot Studio is the most obvious competitive threat for Microsoft-stack enterprises - how many of your 12 customers are also Microsoft shops, and how do you win in that environment?

7. Your early customers are predominantly European (Orange, Proximus) - what is your US go-to-market strategy, and do you have any US enterprise customers today?

8. You describe IT and business as two distinct buyers with different needs - who is your primary economic buyer today, and how does the enterprise procurement process work in practice for Nexus contracts?

9. The layer-above-them-all positioning could create channel conflict with systems integrators (Accenture, Deloitte) who currently do AI implementation work - are you building with them, replacing them, or ignoring them?

10. If a large platform (ServiceNow, Salesforce, or Microsoft) builds an equivalent autonomous agent deployment capability, what is Nexus's durable competitive moat?
