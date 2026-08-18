# Workflow86 — VC Investment Memo

**Batch:** W22 | **Status:** Active | **Team:** 6 | **Founded:** 2021 | **Location:** San Francisco, CA
**Website:** workflow86.com | **Founder:** Aaron Tran (solo)
**Funding:** YC W22 | **Pricing:** Demo-based (enterprise)

---

## 1. Industry Reality and Underlying Pain

Business operations at mid-market and enterprise companies are riddled with processes that fall into a specific gap: too complex and variable for simple automation, but too repetitive and structured to justify ongoing human judgment at each step. Examples are everywhere — new customer onboarding that requires document review, conditional approvals, data entry into multiple systems, and human escalations for exceptions; compliance reporting workflows that pull data from five systems, apply business rules, route for review, and archive outputs; HR processes for new hire setup that span IT, payroll, facilities, and legal with dozens of handoffs.

Legacy RPA (UiPath, Automation Anywhere) was built for structured, deterministic tasks — clicking buttons in fixed sequences. When a workflow has conditional logic, requires judgment, involves unstructured inputs, or needs to pause and wait for a human decision before continuing, RPA breaks. Zapier and Make work for simple linear triggers and actions but cannot model the multi-day, multi-step, multi-person nature of real operational workflows. BPM software (Pega, Appian) handles complexity but requires specialized developer resources, takes months to implement, and produces rigid systems that require IT intervention to change.

The specific pain Workflow86 targets is the class of workflows that are long-running (hours to weeks), involve multiple agents (human and AI), require conditional branching, and must integrate with existing systems — the operational backbone of any company that processes deals, customers, or compliance requirements at volume.

---

## 2. Why This Problem Deserves a Company Now

The confluence of three factors makes 2021–2026 the right window for a company targeting complex workflow automation:

**LLMs made the "judgment" step automatable.** The critical limitation of prior automation tools was their inability to handle unstructured inputs and apply contextual judgment. An AI agent can now read an onboarding intake form, extract the relevant information, classify the situation, and route to the appropriate next step — tasks that previously required a human coordinator at every exception.

**Human-in-the-loop has become a product requirement, not a workaround.** Early autonomous AI was positioned as "fully automated, no humans needed." Enterprises rejected this because it eliminated the audit trail and accountability they require. The market has matured to accept that the right model is AI handling the routine steps with structured human intervention at decision points. Workflow86's explicit human-in-the-loop architecture is not a limitation — it is the correct enterprise architecture.

**No-code/low-code matured enough to support complexity.** The current generation of no-code tools — with visual canvases that support conditional splits, parallel branches, loops, human tasks, and code blocks — can represent the kind of operational complexity that previously required BPM specialists.

---

## 3. What Customers Did Before

Organizations managing complex, long-running workflows before Workflow86 had narrow options:

- **Manual coordination via email and spreadsheets:** The default at most mid-market companies. Incredibly fragile, produces no audit trail, impossible to scale, and depends entirely on individual employees knowing the process.
- **BPM platforms (Pega, Appian, Camunda):** Powerful and enterprise-grade but require months of implementation, specialized BPM developers, and produce systems that business users cannot modify without IT support.
- **RPA (UiPath, Automation Anywhere):** Handles the repeatable clicking steps but fails at anything requiring judgment, unstructured input handling, or graceful exception management.
- **Zapier / Make:** Fast and accessible but fundamentally designed for simple, short, linear workflows. Cannot model conditional splits, parallel processing, long waits, human task steps, or multi-agent orchestration.
- **Custom code:** Maximum flexibility but requires dedicated engineering resources and produces maintenance burden.

Workflow86's target customer has typically been managing these processes through a combination of email chains, spreadsheet trackers, and manually coordinated human steps — a model that is error-prone, opaque, and difficult to audit.

---

## 4. Product Mechanics

Workflow86 provides an end-to-end platform for building and running agentic workflows with the following core capabilities:

**Visual Canvas Builder:** Users build workflows on a drag-and-drop canvas that supports the full complexity of real operational processes — conditional splits, parallel branches, long waits between steps, convergence of parallel paths, and migration between workflow states. The visual interface makes the logic auditable by operations and compliance teams without requiring code literacy.

**Natural Language Workflow Builder Agent:** An AI agent that can configure tools, prompts, integrations, and even construct multi-agent workflows from a natural language description. This dramatically reduces time-to-first-workflow for new users.

**Custom AI Agents:** Users build and deploy individual AI agents that perform specific tasks (intake processing, research, drafting, classification). Multiple agents can be chained together — an Intake Agent feeds to a Research Agent, which feeds to a Human Review step, which feeds to a Drafting Agent, which feeds to Send + Update.

**Human-in-the-Loop Task Management:** Human review steps are first-class workflow nodes. The platform includes a task management interface where human reviewers see what is waiting for their input, can approve/reject/modify AI-generated outputs, and return control to the automated workflow. This is the bridge between AI automation and the organizational accountability structures that enterprises require.

**Online Forms with Advanced Logic:** Intake forms with conditional logic collect structured inputs that trigger and feed workflows. This eliminates the unstructured email/intake problem at the start of most business processes.

**Built-in Tables:** Replace the spreadsheet tracking layer that most teams use to manage in-flight processes. Tables store workflow state, running data, and outputs without requiring a separate database.

**Custom Code Blocks:** For full flexibility, users can execute custom code at any step — enabling integrations and logic that no-code blocks cannot handle.

**Integrations:** Webhooks, custom HTTP requests, and a library of pre-built connectors. The integration layer is intentionally flexible because the defining characteristic of enterprise operations is heterogeneous legacy systems.

---

## 5. Key Wedge and Differentiation

Workflow86's wedge is the specific combination of features that serve complex, long-running, multi-agent workflows:

**Long-running workflow native design:** Most automation tools are built around near-instantaneous triggers and actions. Workflow86 explicitly supports "long wait" steps — a workflow can pause for hours, days, or weeks while waiting for a human decision, an external event, or a time condition. This is architecturally essential for real operational workflows.

**Human + AI agent orchestration on the same canvas:** The unified canvas for AI agents and human task steps is a meaningful product decision. In most alternative tools, automation and human tasks live in separate systems that must be stitched together. Workflow86's unified model makes the handoff between AI and human a first-class workflow primitive.

**No-code accessibility with custom code escape valve:** The visual canvas serves operations and process managers; the custom code block serves technical implementers. Both can work on the same workflow, which enables the realistic team structure in most mid-market operations departments.

**Founder profile:** Aaron Tran is a self-taught coder who built the initial version alone — a profile that produces lean, pragmatic engineering and close proximity to customer problems. The Makerpad feature (focused on how a self-taught coder built a no-code tool to simplify business ops) suggests a builder who has lived the problem personally.

---

## 6. Customer Profile

**Primary buyer:** Operations leaders, process managers, and IT/operations teams at mid-market companies (50–2,000 employees) with complex, repetitive operational processes that are currently managed manually or with patchwork tooling.

**Function-specific use cases:**
- **Sales operations:** New deal onboarding, contract processing, kickoff preparation (the "Signed deal to Prep kickoff to Ops review to Create pack to Send kickoff" example from the product)
- **Customer success / onboarding:** New customer intake with multi-step coordination across teams
- **Finance/legal:** Compliance workflows requiring human review at specific decision points
- **HR:** New hire setup, offboarding workflows with cross-departmental coordination
- **IT:** Change management, incident response workflows

**Firmographic:** The "Start automating with a custom demo" pricing model suggests direct sales to buyers who need to understand the product before purchasing — a mid-market and enterprise motion rather than a pure self-serve SMB play.

---

## 7. Business Model and Pricing

Workflow86 does not publish pricing publicly — the call-to-action is "Start automating with a custom demo," indicating a sales-led motion with custom pricing. This is consistent with the complexity of the workflows the product supports and the organizational change management required to deploy it.

Comparable enterprise workflow automation platforms price at $500–$5,000/month for smaller teams and $50,000–$200,000/year for enterprise deployments with multiple workflow builders and high task volumes.

At a team of 6 (small relative to the product complexity they have built), Workflow86's cost structure is lean. This suggests either strong revenue per headcount, bootstrap-oriented culture, or both. The absence of recent fundraising news and the W22 vintage suggest the company may be operating on YC funding plus revenue rather than having raised a Series A — which could indicate either strong self-sufficiency or constrained growth.

---

## 8. Competitive Landscape

**Enterprise BPM:**
- **Pega, Appian, Camunda:** Powerful but expensive, slow to implement, require specialist developers. Target large enterprise; not accessible to mid-market operations teams.

**No-code workflow automation:**
- **Zapier / Make:** Large user bases but not designed for long-running, human-in-the-loop, multi-agent workflows.
- **n8n:** Open-source, developer-friendly. Growing in technical teams but lacks business-user accessibility.

**AI-native workflow platforms:**
- **Relevance AI:** Building AI agent teams for business automation with similar "multi-agent workflow" positioning.
- **Wordware / Sauna:** Natural language workflow builder with adjacent positioning.

**Vertical-specific workflow tools:**
- **Ramp, Brex** (for finance workflows), **Rippling** (for HR workflows): Vertical-specific but own the workflow within their application context.

Workflow86's distinctive position is the horizontal operational workflow use case — any complex, long-running, multi-agent workflow across any department — with a platform complex enough to handle real operational requirements but accessible enough for non-developer operations teams.

---

## 9. Expansion Path

**Vertical depth:** Moving from horizontal ("automate any complex workflow") to vertical specialization would allow Workflow86 to build deeply validated workflow templates, integrations with vertical-specific systems, and compliance documentation for specific industries. Legal operations, financial services compliance, and healthcare operations are high-value verticals with complex workflow needs.

**Workflow marketplace:** Pre-built workflow templates for common operations scenarios (new customer onboarding, contract lifecycle management, employee offboarding) would accelerate time-to-value for new customers and create a distribution channel through community sharing.

**Expanded AI agent capabilities:** As foundation models improve, the AI agent layer within workflows can take on more sophisticated tasks — autonomous research, document extraction, predictive routing — increasing the percentage of workflow steps that require no human intervention.

**Enterprise compliance and audit features:** Large enterprises deploying operational workflows require detailed audit trails, role-based access, and compliance documentation. Building out the compliance and governance layer opens the upmarket segment.

**Partnership channel:** Systems integrators who implement BPM solutions for mid-market companies could be a significant distribution channel for Workflow86 as an alternative to traditional BPM platforms.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No public ARR or customer figures. At 6 employees and W22 vintage, the company is either capital-efficient with moderate revenue, or growth has been slower than expected.
- **Growth rate:** Has the company grown since W22, or has it been relatively flat? The absence of a fundraising announcement post-YC could indicate revenue self-sufficiency or fundraising difficulty.
- **Churn and expansion:** Complex workflow platforms often see high implementation costs and therefore lower churn — but also longer sales cycles. What does the retention picture look like?
- **Team composition:** At 6 people, is Aaron still solo on the founding side, or has he added co-founders or key executives?
- **Competitive differentiation in practice:** The positioning relative to Zapier, Make, and newer AI workflow competitors is clear in theory. How does it play out in head-to-head competitive situations?

---

## 11. Founder Interview Questions

1. You are a self-taught coder who built this platform — at what point did you realize the product complexity required for enterprise workflows exceeded what you could build solo, and how have you structured the team to handle that complexity at 6 people?

2. The pricing page redirects to a "custom demo" flow — what does a typical deal look like in terms of ACV, sales cycle length, and the persona who controls the buying decision?

3. Long-running workflows (hours to weeks with human tasks in the middle) are architecturally harder to build reliably than event-based triggers — walk me through what happens when a workflow pauses for 10 days waiting for human review and then needs to resume with the correct state intact.

4. You describe an AI "Workflow Builder Agent" that can configure tools, prompts, and integrations from a natural language description — how complete is that capability today, and what percentage of your customers' workflows are created via the AI builder versus the visual canvas?

5. Human-in-the-loop task management is a central product feature — what does the actual human review experience look like for a reviewer who is not the person who built the workflow, and how do you handle the situation where the designated reviewer is unavailable?

6. Relevance AI, Wordware/Sauna, and others are targeting adjacent workflow automation use cases — how do you articulate the specific problem that Workflow86 solves better than any of these alternatives in a 30-second pitch to an operations director?

7. It has been over four years since founding (2021) without a publicly announced Series A — what does the current revenue trajectory look like, and is the plan to raise institutional capital or grow to profitability on current revenue?

8. The "complex, long-running" positioning requires significant customer education about what your product is for versus Zapier/Make — what is your most efficient customer acquisition channel, and where does your best-fit customer typically come from?

9. As AI agents become more capable, the boundary between "tasks that require human review" and "tasks AI can handle autonomously" will shift rapidly — how does your product architecture accommodate that shift without requiring customers to rebuild their workflows?

10. What is the largest workflow you have deployed in production in terms of steps, human task nodes, and transaction volume, and what did building that workflow reveal about the limits of your current platform?
