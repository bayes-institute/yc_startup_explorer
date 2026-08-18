# Investment Memo: Rebolt
**AI-Powered Company OS | YC W25 | San Francisco**

---

## 1. Industry Reality and Underlying Pain

Enterprise software stacks have grown into sprawling collections of disconnected point solutions. A mid-size company today runs its data across Salesforce, HubSpot, Snowflake, Databricks, SharePoint, Slack, Linear, Asana, and a dozen more systems - none of which share a common operating model. The result is a persistent integration tax where highly paid employees spend a disproportionate fraction of their time chasing data across systems, copy-pasting between tools, and maintaining fragile spreadsheets that serve as unofficial glue layers.

The construction vertical illustrates the severity: daily logs in Procore, budgets in Sage, schedules in P6, change orders in Excel, and subcontractor docs in email threads. Getting a real picture of a job means hours of manual reconciliation. The same data gets entered five separate times across different systems. Change orders travel through email chains with no audit trail. This pattern - fragmented data, Excel as integration layer, process encoded in email - repeats across virtually every industry that has not yet undergone a purpose-built SaaS transformation.

The problem has resisted prior waves of automation because traditional workflow tools (Zapier, Make, legacy BPM platforms) are shallow: they connect triggers to actions without understanding the semantic business model underneath. They cannot encode governance, permissions, approval hierarchies, or domain-specific business rules. They move data; they cannot enforce how work actually gets done.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this moment distinct from the prior decade of integration tooling.

Large Language Models now enable a system to ingest plain-language descriptions of how a business runs - its objects, processes, rules, and permissions - and generate working software from that description. This was not feasible before 2023. The gap between business intent and technical implementation has collapsed.

The second force is the maturation of the modern data stack. Enterprise data is increasingly warehoused in Snowflake, Databricks, or cloud-native equivalents, which means a layer sitting above the systems can access structured, queryable data rather than scraping screens. Rebolt's integration catalog already includes Snowflake, Databricks, Postgres, MongoDB, and all major cloud platforms - the pipes exist.

Third, the LLM-native agent paradigm means that software generated from a business model does not just display data; it can take action. The AI Operative System framing positions Rebolt as capturing the governance and execution layer that sits above existing systems of record, which is the right architectural bet for the next decade of enterprise software.

---

## 3. What Customers Did Before

Before Rebolt, businesses in the target market managed cross-system operations through a combination of:

- **Master spreadsheets**: Owned by one or two people, trusted by nobody, broken every time a formula changed. TC Racing used hundreds of Excel files for race engineering calculations, setup comparators, fuel and pressure calculations, and mileage tracking. Access control was impossible - when engineers or freelancers left, they retained copies of proprietary methodologies.
- **Email chains as workflow**: Change order approvals buried in threads, subcontractor compliance docs attached to forwarded emails, no audit trail, no visibility into status without interrupting someone.
- **Point-to-point integrations**: Custom scripts or Zapier automations connecting specific pairs of systems - brittle, undocumented, requiring developer time to modify.
- **Manual reconciliation cycles**: Weekly or monthly exports from each system, combined in Excel, then distributed as reports. By the time a decision-maker sees the data, it is already stale.
- **No-code platforms (Retool, Airtable, Notion)**: Useful for simple internal tools but lacking the governance, audit trails, and autonomous execution required for core operations.

The TC Racing case study is instructive: a racing team led by a world-class athlete, with sophisticated engineers, was still running critical engineering operations on Excel files shared via email, with no access control and significant IP risk.

---

## 4. Product Mechanics

Rebolt's core architecture centers on a construct called the **Holocron** - a live operating model of the company. The Holocron connects the objects a business runs on (customers, orders, projects, assets, contracts, invoices, people) with the processes, rules, permissions, and expert know-how that govern how work gets done.

From this model, Rebolt generates and safely executes software that runs operations across existing systems. The workflow is:

1. **Ingest**: Connect existing systems via Rebolt's integration library (40+ integrations spanning databases, ERPs, CRMs, communication tools, AI models, and cloud platforms).
2. **Model**: Users describe their business in plain language - objects, relationships, rules, approval hierarchies, permissions.
3. **Generate**: Rebolt generates governed applications - dashboards, workflow engines, portals, calculators - tailored to the described operating model.
4. **Execute**: Autonomous AI agents execute operations across connected systems, with full audit trails and role-based access controls.
5. **Evolve**: When processes change, users update the description; Rebolt regenerates without an IT project.

Key capabilities demonstrated in production include: waitlist management with referral mechanics and seat-release scheduling (Cala AI); race engineering workspaces with setup calculators, mileage tracking, and schedule management (TC Racing); and construction-specific operations including unified project dashboards, change order management, daily reporting, and subcontractor portals.

Access control is a first-class concern: applications are shared via secure links, engineers use apps without seeing underlying logic, freelancers get temporary access, and access can be revoked instantly.

---

## 5. Key Wedge and Differentiation

Rebolt's strongest differentiator is the **Holocron** abstraction - a semantic business model that sits between the company's intent and its software stack. This is architecturally superior to pure no-code tools because:

- It encodes governance, not just automation. The model knows who can approve what, what constitutes a valid state transition, and what rules apply in which context.
- It is generative rather than template-based. Because the software is generated from the model, it adapts to the specific company's processes rather than forcing companies to adapt to a template.
- It is system-agnostic. Rebolt does not replace existing systems; it orchestrates across them. This dramatically lowers the switching cost for buyers and the sales barrier for Rebolt.

The wedge is **replacing Excel as the integration layer**. Every enterprise has mission-critical processes glued together by spreadsheets. Rebolt converts those into governed, auditable, AI-executable operations. This is a specific, painful, universal problem that current solutions address poorly.

The construction vertical has been explicitly targeted, with a solution page describing workflows for Procore, Sage, P6, Viewpoint, SharePoint, and Box users. This vertical focus sharpens the go-to-market even as the underlying platform is horizontal.

---

## 6. Customer Profile

**Primary buyer**: Operations leads, department heads, and technical business stakeholders at mid-market to enterprise companies (likely $10M-$500M revenue) who own cross-functional processes and are frustrated by data fragmentation between their systems.

**Secondary buyer**: IT or RevOps leaders evaluating integration platforms or workflow automation tools.

**Demonstrated early customers**:
- **Cala AI**: AI-native company using Rebolt for launch waitlist management with referral mechanics - a sophisticated product-led use case.
- **TC Racing (Courtois Racing Team)**: Motorsport team using Rebolt to replace hundreds of Excel files with secure, governed engineering applications. Demonstrates fit for operations-heavy teams in specialized industries with IP protection needs.

**Ideal customer profile indicators**: Multiple disconnected systems, Excel-heavy operations, repeated manual data entry, IP sensitivity around operational know-how, frustration with rigidity of existing SaaS tools.

---

## 7. Business Model and Pricing

Pricing details are not publicly disclosed. Based on positioning and comparable platforms:

- Likely a **SaaS subscription model** with per-seat or usage-based components.
- The start-for-free call to action on the website suggests a freemium or self-serve entry point.
- Enterprise deals likely involve custom pricing around number of integrations, seats, and volume of operations executed.
- The construction and motorsport verticals suggest deal sizes in the $20K-$200K+ ARR range depending on company size.

The model benefits from strong **expansion economics**: each additional integration, business unit, or use case deepens Rebolt's position as the company's operating layer. Once the Holocron encodes how a company runs, the switching cost rises substantially.

---

## 8. Competitive Landscape

**No-code/low-code workflow tools** (Zapier, Make, n8n): Shallow integrations, event-trigger-action model without business-model awareness. Cannot enforce governance or generate complex applications.

**Internal tool builders** (Retool, Appsmith, Tooljet): Require significant developer time, lack autonomous execution, and do not encode business rules at the model level.

**Business process management platforms** (ServiceNow, Pega, Appian): Powerful but extremely expensive, slow to deploy, and require specialist consultants. Designed for Fortune 500, not mid-market.

**AI agent platforms** (Stack AI, Relevance AI): Focus on task automation and LLM pipelines rather than full business-model encoding and governed software generation.

**Vertical ERPs and operations platforms**: Solve specific verticals but are rigid and require rip-and-replace.

Rebolt's positioning - sitting on top of existing systems with no replacement required - is differentiated from legacy BPM and directly competitive with the emerging class of AI-native operations platforms. The Holocron concept, if defensible and sticky, is the moat.

---

## 9. Expansion Path

**Near-term**: Deepen construction vertical penetration. The construction pain point is well-documented, the data fragmentation is severe, and the deal sizes are meaningful. Procore and Sage users represent a large, identifiable TAM.

**Medium-term**: Expand to adjacent verticals with similar characteristics - logistics, manufacturing, professional services, financial services. Each requires a variant of the Holocron configured for different object types (shipments, work orders, client engagements, loan files).

**Long-term**: Platform play - become the operating system layer that AI agents execute against within enterprises. As agentic AI matures, the Holocron becomes the governed context layer that prevents agents from taking unauthorized actions. This positions Rebolt as essential infrastructure rather than a workflow tool.

**Potential expansion levers**: Integration marketplace (third parties building connectors), vertical solution packages, consulting/implementation partnerships, and a developer platform for building Rebolt-powered applications.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR**: No public revenue data. Two disclosed customer logos (Cala AI, TC Racing) are early-stage - the quality and scale of the customer base is unclear.
- **Pricing structure**: No public pricing, making unit economics and deal size assumptions speculative.
- **Competitive win rates**: Unknown how Rebolt performs in deals against Retool, Zapier, or custom-built alternatives.
- **Holocron technical depth**: The core differentiator is not technically described in public materials. How robust is the business-model encoding? Can it handle complex multi-entity approval workflows at Fortune 500 scale?
- **Retention and expansion data**: No public churn or NRR figures.
- **Go-to-market motion**: Whether sales is founder-led, PLG, or channel-assisted is unclear.
- **Construction vertical traction**: The construction solution page appears detailed and ready, but no named construction customer is mentioned. Whether this represents real traction or aspirational positioning is unknown.

---

## 11. Founder Interview Questions

1. The Holocron is described as a live operating model of the company - what does that encoding look like technically, and how do you handle schema drift as customers change their systems and processes over time?

2. TC Racing and Cala AI are both small, technical-adjacent customers. What is your ICP in terms of company size and technical sophistication, and how does the product experience differ for a 200-person construction company versus a 10-person AI startup?

3. You came from Salesforce (Celia) and Stack AI (Javier) - in what ways did those experiences shape the product architecture, and what mistakes did you observe at those companies that you are specifically trying to avoid?

4. The construction solution page is detailed and specific. Is that from live customers, or is it aspirational positioning to attract that segment? What is the actual state of construction traction today?

5. How do you handle the governance problem when an AI agent makes an error or takes an unintended action in a production system? What does the rollback and audit trail look like in practice?

6. Your integration catalog spans 40+ tools. How are you maintaining reliability across all of them as those third-party APIs change, and what is the cost structure of that maintenance?

7. Who do you lose deals to most often, and what is the most common objection that causes a prospect to choose a competitor or build in-house instead?

8. What does the onboarding process look like from first sign-up to a customer having a live, governed operation running in production? What is the time-to-value in days?

9. How do you price today, and what is the unit economics model you are targeting at scale - per seat, per automation, per API call, or something else?

10. Given that the platform is horizontal but you are going vertical for GTM, how do you think about the tension between depth in specific verticals and the breadth needed to be the Company OS that applies everywhere?
